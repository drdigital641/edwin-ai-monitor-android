#!/usr/bin/env python3
"""Article quality gate for the night article runner (Page One / AutoSEO), v1.0.0, 28 Nov 2026.

Call BEFORE writing the article page and hub to the Bridge:
    from gate import check_article
    fails, warns = check_article(new_html, prev_html=prev_article_html, hub_html=new_hub_html,
                                 live_domain="example.com", url_style="slash"|"noslash",
                                 site_phones=["6591234567"], sibling_titles=[...])
If fails is non-empty: do NOT publish. Rebuild the failing fields from the new article and re-run.
If it fails twice: skip the site for tonight, log it, and send one needs_you blocked line.
CLI: python3 gate.py new.html [prev.html] [hub.html] --domain example.com --style slash
Stdlib only.
"""
import json, re, sys
from html.parser import HTMLParser

STOP = set("a an and are as at be by can do does for from how in is it its of on or the to what when which who why with you your vs singapore malaysia".split())

class _P(HTMLParser):
    def __init__(self):
        super().__init__(); self.t = {"title": "", "h1": "", "meta": {}, "ld": [], "links": [], "canon": "",
                                     "text": [], "faq_vis": [], "imgs": []}
        self._in = None; self._skip = 0; self._buf = ""
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ("script", "style"):
            self._skip += 1
            if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
                self._in = "ld"; self._buf = ""
            return
        if tag in ("title", "h1"): self._in = tag; self._buf = ""
        if tag in ("summary", "h3", "dt") and self._in is None: self._in = "q:" + tag; self._buf = ""
        if tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k: self.t["meta"][k] = a.get("content") or ""
        if tag == "link" and (a.get("rel") or "").lower() == "canonical": self.t["canon"] = a.get("href") or ""
        if tag == "a" and a.get("href"): self.t["links"].append(a["href"])
        if tag == "img": self.t["imgs"].append((a.get("src") or "", a.get("alt") or ""))
    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._skip = max(0, self._skip - 1)
            if self._in == "ld": self.t["ld"].append(self._buf); self._in = None
            return
        if self._in in ("title", "h1") and tag == self._in:
            self.t[tag] = self.t[tag] or " ".join(self._buf.split()); self._in = None
        elif self._in and self._in.startswith("q:") and tag == self._in[2:]:
            q = " ".join(self._buf.split())
            if q.endswith("?"): self.t["faq_vis"].append(q)
            self._in = None
    def handle_data(self, d):
        if self._in: self._buf += d
        if not self._skip: self.t["text"].append(d)

def parse(html):
    p = _P(); p.feed(html or ""); return p.t

def _norm(s): return re.sub(r"[^a-z0-9一-鿿]+", " ", (s or "").lower()).strip()
def _words(s): return {w for w in _norm(s).split() if w not in STOP and len(w) > 2}
def _overlap(a, b):
    A, B = _words(a), _words(b)
    return len(A & B) / max(1, min(len(A), len(B))) if A and B else 0.0

def _walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from _walk(v)
    elif isinstance(o, list):
        for v in o: yield from _walk(v)

def check_article(new_html, prev_html=None, hub_html=None, live_domain="", url_style="slash",
                  site_phones=(), sibling_titles=(), min_words=450):
    f, w = [], []
    n = parse(new_html); p = parse(prev_html) if prev_html else None
    h1 = n["h1"]; title = n["title"]; desc = n["meta"].get("description", "")
    if not h1: f.append("no <h1>")
    if _overlap(h1, title) < 0.5: f.append(f"<title> not about the <h1>: {title!r} vs {h1!r}")
    if not desc or len(desc) < 70: f.append("meta description missing or too short")
    elif not re.search(r"[.!?)]$", desc.strip()) and len(desc) > 150: w.append("meta description may be cut mid-sentence")
    for k in ("og:title", "twitter:title"):
        if n["meta"].get(k) and _overlap(n["meta"][k], h1) < 0.5: f.append(f"{k} not about this article")
    for k in ("og:description", "twitter:description"):
        if p and n["meta"].get(k) and n["meta"][k] == p["meta"].get(k): f.append(f"{k} copied from previous article")
    if p and desc and desc == p["meta"].get("description"): f.append("meta description copied from previous article")
    # canonical / url style
    c = n["canon"]
    if live_domain and live_domain not in c: f.append(f"canonical not on live domain: {c}")
    if "/preview/" in c: f.append("canonical points at preview path")
    if url_style == "slash" and c and not c.endswith("/") and not c.endswith(".html"): f.append("canonical should end with /")
    if url_style == "noslash" and c.endswith("/"): f.append("canonical must have NO trailing slash")
    # JSON-LD
    art = None; faq = None; crumbs = None; webpage = None
    for raw in n["ld"]:
        try: data = json.loads(raw)
        except Exception as e: f.append(f"JSON-LD does not parse: {e}"); continue
        for o in _walk(data):
            t = o.get("@type"); t = t if isinstance(t, list) else [t]
            if "Article" in t or "BlogPosting" in t or "NewsArticle" in t: art = o
            if "FAQPage" in t: faq = o
            if "BreadcrumbList" in t: crumbs = o
            if "WebPage" in t: webpage = o
            if "CollectionPage" in t: f.append("article page carries a CollectionPage (hub) JSON-LD")
    if not art: f.append("no Article/BlogPosting JSON-LD")
    else:
        if _overlap(art.get("headline", ""), h1) < 0.6: f.append(f"JSON-LD headline != <h1>: {art.get('headline')!r}")
        if p and art.get("headline") and _norm(art.get("headline")) == _norm(p["h1"]): f.append("JSON-LD headline is the PREVIOUS article's title")
        if desc and art.get("description") and _overlap(art["description"], desc) < 0.5: f.append("JSON-LD description != meta description")
        kw = art.get("keywords"); kw = ", ".join(kw) if isinstance(kw, list) else (kw or "")
        if kw and _overlap(kw, h1 + " " + desc) < 0.2: f.append(f"keywords not about this article: {kw[:80]!r}")
        img = art.get("image"); img = img.get("url") if isinstance(img, dict) else (img[0] if isinstance(img, list) and img else img)
        if p and img and img == (p["meta"].get("og:image") or ""): f.append("JSON-LD image is the previous article's hero")
        u = art.get("url") or (art.get("mainEntityOfPage") or {}).get("@id") if isinstance(art.get("mainEntityOfPage"), dict) else art.get("url")
        if u and c and u.rstrip("/") != c.rstrip("/"): f.append("JSON-LD url != canonical")
        if u and c and u != c and url_style != "any": w.append("JSON-LD url slash style differs from canonical")
    if webpage and webpage.get("name") and _overlap(webpage["name"], h1) < 0.6: f.append(f"WebPage name not this article: {webpage['name']!r}")
    if crumbs:
        items = crumbs.get("itemListElement") or []
        if items:
            last = items[-1]; nm = last.get("name") or (last.get("item") or {}).get("name", "") if isinstance(last.get("item"), dict) else last.get("name", "")
            if _overlap(nm, h1) < 0.5: f.append(f"breadcrumb last item not this article: {nm!r}")
    if faq:
        qs = [q.get("name", "") for q in faq.get("mainEntity", []) if isinstance(q, dict)]
        vis = [_norm(q) for q in n["faq_vis"]]
        missing = [q for q in qs if _norm(q) not in vis]
        if missing: f.append(f"FAQPage questions not visible on the page: {missing[:2]}")
        if p and qs and qs == [q.get('name','') for x in [None] for q in []]: pass
        off = [q for q in qs if _overlap(q, h1 + " " + desc) < 0.15]
        if qs and len(off) > len(qs) / 2: f.append(f"FAQ looks off-topic for this article: {off[:2]}")
        if p and p["faq_vis"] and n["faq_vis"] and [_norm(x) for x in n["faq_vis"]] == [_norm(x) for x in p["faq_vis"]]:
            f.append("FAQ copied from previous article")
    # body
    body = " ".join(" ".join(n["text"]).split())
    wc = len(body.split()) if not re.search(r"[一-鿿]", body) else len(re.findall(r"[一-鿿]", body)) // 2
    if wc < min_words: w.append(f"thin: ~{wc} words")
    if p:
        pb = " ".join(" ".join(p["text"]).split())
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", pb) if len(s.split()) >= 12]
        copied = [s for s in sents if s in body and s not in (p["h1"],)]
        # boilerplate (footer/CTA band) is shared; flag only when many long sentences repeat
        if len(copied) > 12: f.append(f"{len(copied)} long sentences copied from the previous article (body clone?)")
        if p["h1"] and _norm(p["h1"]) in _norm(body.replace(h1, "")) and len(p["h1"]) > 25:
            w.append("previous article title appears in this body (check: related link is fine, pasted section is not)")
    # links + CTA
    internal = [l for l in n["links"] if l.startswith("/") or (live_domain and live_domain in l)]
    if len(set(internal)) < 3: f.append("fewer than 3 internal links (service pages + hub)")
    if site_phones:
        nums = set(re.sub(r"\D", "", m) for m in re.findall(r"(?:wa\.me/|tel:)\+?([\d\s-]{8,})", " ".join(n["links"])))
        bad = [x for x in nums if not any(x.endswith(sp[-8:]) for sp in site_phones)]
        if bad: f.append(f"contact number not the site's own: {bad}")
        if not nums: w.append("no WhatsApp/tel CTA link found")
    if re.search(r"\b\d(\.\d)?\s*(stars?|★)|\(\d+\s+reviews?\)|rated\s+\d", body, re.I): f.append("overall rating / review count in page (not allowed)")
    # images
    for src, alt in n["imgs"][:3]:
        if src and not alt: w.append(f"image without alt: {src}")
    # hub
    if hub_html:
        hub = hub_html
        slug = c.rstrip("/").rsplit("/", 1)[-1] if c else ""
        if slug and slug not in hub: f.append("hub has no card linking this article")
        else:
            i = hub.find(slug); chunk = hub[max(0, i - 600): i + 1200]
            if _overlap(chunk, h1) < 0.6: f.append("hub card text near this link is not this article's title")
        if re.search(r"coming soon|articles will appear|no articles yet", hub, re.I): f.append("hub still shows a 'coming soon' placeholder")
    for t in sibling_titles:
        if _overlap(t, h1) >= 0.8: w.append(f"near-duplicate topic of existing article: {t!r}")
    return f, w

if __name__ == "__main__":
    a = sys.argv[1:]; dom = ""; style = "slash"
    if "--domain" in a: i = a.index("--domain"); dom = a[i + 1]; del a[i:i + 2]
    if "--style" in a: i = a.index("--style"); style = a[i + 1]; del a[i:i + 2]
    rd = lambda x: open(x, encoding="utf-8", errors="replace").read() if x else None
    fails, warns = check_article(rd(a[0]), rd(a[1]) if len(a) > 1 else None, rd(a[2]) if len(a) > 2 else None, dom, style)
    for x in fails: print("FAIL", x)
    for x in warns: print("WARN", x)
    sys.exit(1 if fails else 0)
