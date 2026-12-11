#!/usr/bin/env python3
"""Photo gate v1.0.0 (11 Dec 2026, Edwin fixed rule "full-size photos", after Tong Yong shipped blurry 400x300 screenshot crops).
Every hero and content PHOTO on a page must come from a full-size original (e.g. Apify/Facebook image URLs up to 2048 px),
never a screenshot or a small copy. Gate: the largest file a photo can load (src or the biggest srcset candidate) must be
at least MIN_LONG_SIDE px on its long side.
    python3 photo_gate.py page.html --root ./site            # build check: resolve src against the local site folder
    python3 photo_gate.py page.html --url https://host/path/  # live check: fetch each image (GET, first 64 KB only)
    from photo_gate import check_photos; fails, warns = check_photos(html, url='', root='', fetch=False)
Exempt (not photos): svg/gif/ico, files or alt/class naming logo/icon/favicon/badge/avatar/flag/payment/sprite/qr/map/og/
share/brand, images inside <header>/<nav>/<footer>, <img> with width or height attr <= 200, og:image/twitter:image (rule 12).
Exit 1 on any FAIL. Stdlib only."""
import re, sys, os, struct, urllib.request, urllib.parse

MIN_LONG_SIDE = 1200
EXEMPT_NAME = re.compile(r'(logo|icon|favicon|badge|avatar|flag|payment|sprite|qr|map-|/og[-_.]|og-image|share|brand|emoji|placeholder|pixel)', re.I)
EXEMPT_EXT = re.compile(r'\.(svg|gif|ico)(\?|#|$)', re.I)
UA = 'Mozilla/5.0 (compatible; PageOnePhotoGate/1.0)'

def size_from_bytes(b):
    """(w, h) from PNG / JPEG / WebP / AVIF header bytes, or None."""
    if b[:8] == b'\x89PNG\r\n\x1a\n' and len(b) >= 24:
        return struct.unpack('>II', b[16:24])
    if b[:2] == b'\xff\xd8':
        i = 2
        while i + 9 < len(b):
            if b[i] != 0xFF: i += 1; continue
            m = b[i + 1]
            if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7: i += 2; continue
            ln = struct.unpack('>H', b[i + 2:i + 4])[0]
            if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack('>HH', b[i + 5:i + 9]); return w, h
            i += 2 + ln
        return None
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
        c = b[12:16]
        if c == b'VP8X': return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
        if c == b'VP8L':
            v = int.from_bytes(b[21:25], 'little'); return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
        if c == b'VP8 ':
            w, h = struct.unpack('<HH', b[26:30]); return w & 0x3FFF, h & 0x3FFF
    if b[4:8] == b'ftyp' and b'ispe' in b:
        j = b.index(b'ispe'); return struct.unpack('>II', b[j + 8:j + 16])
    return None

def read_head(src, base_url='', root=''):
    if root and not re.match(r'^https?://', src):
        p = urllib.parse.urlparse(src).path
        if not p.startswith('/'):
            bdir = os.path.dirname(urllib.parse.urlparse(base_url).path or '/') if base_url else ''
            p = os.path.join(bdir, p)
        f = os.path.join(root, p.lstrip('/'))
        return open(f, 'rb').read(65536) if os.path.isfile(f) else None
    full = urllib.parse.urljoin(base_url, src) if base_url else src
    if not re.match(r'^https?://', full): return None
    req = urllib.request.Request(full, headers={'User-Agent': UA, 'Range': 'bytes=0-65535'})
    with urllib.request.urlopen(req, timeout=20) as r: return r.read(65536)

def candidates(tag):
    out = []
    m = re.search(r'\s(?:data-)?src=["\']([^"\']+)["\']', tag)
    if m: out.append(m.group(1))
    for ss in re.findall(r'\s(?:data-)?srcset=["\']([^"\']+)["\']', tag):
        out += [c.strip().split()[0] for c in ss.split(',') if c.strip()]
    return [c for c in out if not c.startswith('data:')]

def check_photos(html, url='', root='', fetch=False):
    f, w = [], []
    h = re.sub(r'(?is)<(header|nav|footer|noscript|template)\b.*?</\1>', ' ', html)
    h = re.sub(r'(?is)<!--.*?-->', ' ', h)
    # <picture>: treat its <source srcset> + <img> as one photo
    groups = []
    for pm in re.finditer(r'(?is)<picture\b.*?</picture>', h):
        tags = re.findall(r'(?is)<(?:source|img)\b[^>]*>', pm.group(0))
        groups.append((next((t for t in tags if t.lower().startswith('<img')), tags[0] if tags else ''), [c for t in tags for c in candidates(t)]))
    rest = re.sub(r'(?is)<picture\b.*?</picture>', ' ', h)
    groups += [(t, candidates(t)) for t in re.findall(r'(?is)<img\b[^>]*>', rest)]
    seen = set()
    for tag, cands in groups:
        if not cands or not tag: continue
        alt = ' '.join(re.findall(r'\s(?:alt|class|id)=["\']([^"\']*)["\']', tag))
        if EXEMPT_NAME.search(cands[0] + ' ' + alt) or all(EXEMPT_EXT.search(c) for c in cands): continue
        dims = [int(x) for x in re.findall(r'\s(?:width|height)=["\']?(\d+)', tag)]
        if dims and min(dims) <= 200: continue
        key = tuple(cands)
        if key in seen: continue
        seen.add(key)
        if not (root or fetch):
            w.append('photo sizes not checked (give --root or --url)'); break
        best, bestsrc = 0, cands[0]
        for c in dict.fromkeys(cands):
            if EXEMPT_EXT.search(c): continue
            try: b = read_head(c, url, root)
            except Exception as e: w.append(f'cannot read {c[:80]}: {str(e)[:40]}'); continue
            s = size_from_bytes(b) if b else None
            if s and max(s) > best: best, bestsrc = max(s), c
            if s is None and b is not None: w.append(f'unknown image format {c[:80]}')
        if best and best < MIN_LONG_SIDE:
            f.append(f'SMALL PHOTO: {bestsrc[:100]} is {best}px on its long side (< {MIN_LONG_SIDE}); use the full-size original, export ~800 + ~1600 px')
    return f, list(dict.fromkeys(w))

if __name__ == '__main__':
    a = sys.argv[1:]; url = root = ''
    if '--url' in a: i = a.index('--url'); url = a[i + 1]; del a[i:i + 2]
    if '--root' in a: i = a.index('--root'); root = a[i + 1]; del a[i:i + 2]
    fails, warns = check_photos(open(a[0], encoding='utf-8', errors='replace').read(), url, root, fetch=bool(url and not root))
    for x in fails: print('FAIL', x)
    for x in warns: print('WARN', x)
    sys.exit(1 if fails else 0)
