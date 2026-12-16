#!/usr/bin/env python3
"""Import Claude's banked article drafts from the Bridge master BANK-QUEUE.json into the
runner's local bank. Drop-in step for the nightly runner (Grok), run it BEFORE site picking
and BEFORE the bank counts are reported.

    python3 import_bank_queue.py --bank /workspace/claude-runner/bank \
        --profiles /workspace/claude-runner/jobs/profiles [--dry-run]

Reads the runner key from env BRIDGE_RUNNER_KEY (never printed). Uses only the runner API
already allowed for the grokbot-runner key: bridgeMasterRead. Writes nothing to Bluehost.
Costs: 1 read per night when nothing is new (queue sha cached), ~3-5 reads per new draft.

Rules it follows (BANK-QUEUE.json, master 1.32.x):
- Runner site id is matched by DOMAIN, not by master folder name (bbaeurocar = bba-eurocar,
  tlnmotorworld = tln-motor-world, cska = cska-auto ...). Mapping is read from the runner's
  own profile files; MAP_OVERRIDE below wins; unknown domains are logged and skipped.
- Items with "status": "published", or listed in master BANK-PUBLISHED.json (drafts a Claude
  thread already published by hand), are never imported.
- Existing bank/<site-id>/<slug>/ is skipped. A slug listed in a published log is skipped.
- If item.en_md_sha12 is set, the first 12 hex of sha256(en.md) must match, else skip.
- Files are copied unchanged. Nothing is published here.
Exit code 0 even when some items are skipped; 2 only if the queue itself cannot be read.
"""
import argparse, hashlib, json, os, re, sys, urllib.request

API = os.environ.get("BRIDGE_API", "https://blue-bridge-pilot.base44.app/functions")
MAP_OVERRIDE = {
    # domain -> runner site id, only where profile scanning cannot find it
}


def call(fn, body):
    key = os.environ.get("BRIDGE_RUNNER_KEY")
    if not key:
        sys.exit("BRIDGE_RUNNER_KEY not set")
    req = urllib.request.Request(f"{API}/{fn}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "X-Bridge-Key": key})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())


def master_read(path):
    d = call("bridgeMasterRead", {"path": path})
    if not d.get("ok"):
        raise RuntimeError(f"master_read {path}: {d.get('error')}")
    return d["content"], d.get("base_sha256")


def domain_map(profiles_dir):
    """domain -> site id, by scanning each profile folder's text files for the bare domain."""
    counts = {}
    if not profiles_dir or not os.path.isdir(profiles_dir):
        return {}
    for site_id in sorted(os.listdir(profiles_dir)):
        p = os.path.join(profiles_dir, site_id)
        files = [p] if os.path.isfile(p) else [os.path.join(dp, f) for dp, _, fs in os.walk(p) for f in fs]
        sid = site_id.rsplit(".", 1)[0] if os.path.isfile(p) else site_id
        for f in files:
            if not f.endswith((".json", ".md", ".txt", ".yaml", ".yml", ".py")):
                continue
            try:
                txt = open(f, encoding="utf-8", errors="ignore").read(200000)
            except OSError:
                continue
            for dom in re.findall(r"https?://(?:www\.)?([a-z0-9.-]+\.[a-z]{2,})", txt):
                k = (dom.lower(), sid)
                counts[k] = counts.get(k, 0) + 1
    # each domain goes to the profile that mentions it most (cross-links elsewhere lose)
    best = {}
    for (dom, sid), n in counts.items():
        if n > best.get(dom, ("", 0))[1]:
            best[dom] = (sid, n)
    return {d: v[0] for d, v in best.items()}


def published_slugs(bank_dir):
    s = set()
    for name in ("published.json", "published.log", "../published.json", "../state/published.json"):
        f = os.path.normpath(os.path.join(bank_dir, name))
        if os.path.isfile(f):
            s |= set(open(f, encoding="utf-8", errors="ignore").read().split())
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bank", required=True)
    ap.add_argument("--profiles", default="")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--state", default=None, help="file to cache the last queue sha")
    a = ap.parse_args()
    state = a.state or os.path.join(a.bank, ".bank-queue-sha")
    try:
        raw, sha = master_read("BANK-QUEUE.json")
    except Exception as e:  # noqa
        print(f"BANK-QUEUE: cannot read ({e})")
        return 2
    if sha and os.path.isfile(state) and open(state).read().strip() == sha and not a.dry_run:
        print("BANK-QUEUE: unchanged since last import, nothing to do")
        return 0
    q = json.loads(raw)
    dmap = domain_map(a.profiles)
    dmap.update(MAP_OVERRIDE)
    pub = published_slugs(a.bank)
    try:
        bp = json.loads(master_read("BANK-PUBLISHED.json")[0])
        pub |= {x["slug"] for x in bp.get("items", [])}
    except Exception as e:  # noqa  (file optional)
        print(f"BANK-PUBLISHED.json not read ({e}); continuing")
    stats = {"imported": 0, "exists": 0, "published": 0, "no_site": 0, "sha_mismatch": 0, "error": 0}
    for it in q.get("items", []):
        dom, slug = it["domain"].lower(), it["slug"]
        if it.get("status") == "published" or slug in pub:
            stats["published"] += 1
            continue
        sid = dmap.get(dom) or dmap.get("www." + dom)
        if not sid:
            stats["no_site"] += 1
            print(f"skip no runner site for {dom} ({it['folder']}/{slug})")
            continue
        dest = os.path.join(a.bank, sid, slug)
        if os.path.isdir(dest):
            stats["exists"] += 1
            continue
        try:
            files = {f: master_read(it["path"] + f)[0] for f in it["files"]}
        except Exception as e:  # noqa
            stats["error"] += 1
            print(f"error {sid}/{slug}: {e}")
            continue
        want = it.get("en_md_sha12")
        if want and hashlib.sha256(files["en.md"].encode()).hexdigest()[:12] != want:
            stats["sha_mismatch"] += 1
            print(f"skip sha mismatch {sid}/{slug}")
            continue
        if a.dry_run:
            print(f"would import {sid}/{slug}")
        else:
            os.makedirs(dest, exist_ok=True)
            for f, c in files.items():
                with open(os.path.join(dest, f), "w", encoding="utf-8") as fh:
                    fh.write(c)
            print(f"imported {sid}/{slug}")
        stats["imported"] += 1
    if not a.dry_run and sha and stats["error"] == 0 and stats["no_site"] == 0 and stats["sha_mismatch"] == 0:
        open(state, "w").write(sha)
    print("BANK-QUEUE import:", json.dumps(stats))
    return 0


if __name__ == "__main__":
    sys.exit(main())
