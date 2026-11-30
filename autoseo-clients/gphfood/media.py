"""Prepare GPH Food site images from the Drive photo bank (gphfood-fb-pull-20261130). Faces blurred where people appear.
usage: python3 media.py <bank media dir>"""
import sys, os, glob, shutil
from PIL import Image, ImageFilter
M = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'img')
VID = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'media')
def src(p): return Image.open(glob.glob(os.path.join(M, p + '*.jpg'))[0]).convert('RGB')
def blur(im, boxes, r=22):
    from PIL import ImageDraw
    bl = im.filter(ImageFilter.GaussianBlur(r)); mask = Image.new('L', im.size, 0); d = ImageDraw.Draw(mask)
    for b in boxes: d.rounded_rectangle(b, radius=60, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(30)); return Image.composite(bl, im, mask)
def crop_ratio(im, rw, rh, fx=.5, fy=.5):
    W, H = im.size; t = rw / rh
    if W / H > t: w = int(H * t); x = int((W - w) * fx); return im.crop((x, 0, x + w, H))
    h = int(W / t); y = int((H - h) * fy); return im.crop((0, y, W, y + h))
def save(im, name, widths, q=78):
    for w in widths:
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=q, method=6)
    print(name, im.size, widths)
# hero: real in-shop claypot (p21 == hero-real-claypot)
h = src('hero-real-claypot'); save(crop_ratio(h, 4, 5, fy=.55), 'hero-claypot', [640, 1080])
save(crop_ratio(src('p30'), 4, 5), 'claypot-broth', [480, 800])
save(crop_ratio(src('p06'), 4, 5, fy=.7), 'claypot-table', [480, 800])
save(crop_ratio(src('p04'), 4, 5, fx=.35), 'empty-pots', [480, 800]); save(src('p04'), 'empty-pots-wide', [960])
save(crop_ratio(src('p27'), 4, 5, fy=.6), 'braised-sauce-jars', [480, 800])
save(crop_ratio(src('p15'), 4, 5, fy=.4), 'herbal-packs', [480, 800])
save(src('p28'), 'takehome-poster', [480, 960], q=80)
save(src('p08'), 'brand-claypot', [960])
save(src('p29'), 'were-back', [480, 800])
lg = src('logo-lnp'); save(lg.crop((40, 150, 1214, 1110)), 'logo', [240, 480], q=88)
# interior (p03): faces blurred, people band softened
p3 = blur(src('p03'), [(0, 760, 1560, 1120), (1130, 1150, 1260, 1260)], 24)
save(p3, 'dining-room', [960, 1440]); save(p3.crop((1250, 0, 2048, 1536)), 'mural-wall', [480, 800])
p5 = blur(src('p05'), [(0, 1230, 1536, 1760)], 26); save(p5.crop((0, 0, 1536, 1920)), 'shopfront', [480, 900])
# OG 1200x630 JPG from the real claypot
og = crop_ratio(h, 1200, 630, fy=.55).resize((1200, 630), Image.LANCZOS); og.save(os.path.join(OUT, 'og-gphfood-1200x630.jpg'), 'JPEG', quality=80, optimize=True, progressive=True)
# article images (Bridge image gate: each article has its own file img/articles/<slug>.webp + its own share image <slug>.jpg).
# Photos get a 3:2 crop (cards elsewhere use 4:5); posters are shown whole on the soy-brown band so no text is cut.
ART = os.path.join(OUT, 'articles'); os.makedirs(ART, exist_ok=True)
def fit(im, rw, rh, W):
    H = round(W * rh / rw); bg = Image.new('RGB', (W, H), (59, 36, 22)); r = im.copy(); r.thumbnail((W, H), Image.LANCZOS)
    bg.paste(r, ((W - r.width) // 2, (H - r.height) // 2)); return bg
for slug, p, poster, fy in [('we-are-back-pulai-mutiara', 'p29', True, .5), ('pontian-style-claypot-bak-kut-teh', 'p30', False, .5),
                            ('cook-bak-kut-teh-at-home-herbal-pack', 'p15', False, .4), ('lnp-braised-sauce-ideas', 'p27', False, .6),
                            ('pontian-take-home-dishes', 'p28', True, .5)]:
    im = src(p)
    hero = fit(im, 3, 2, 1200) if poster else crop_ratio(im, 3, 2, fy=fy).resize((1200, 800), Image.LANCZOS)
    hero.save(os.path.join(ART, slug + '.webp'), 'WEBP', quality=78, method=6)
    hero.resize((600, 400), Image.LANCZOS).save(os.path.join(ART, slug + '-card.webp'), 'WEBP', quality=78, method=6)  # light card thumb for hubs and related lists
    og = fit(im, 1200, 630, 1200) if poster else crop_ratio(im, 1200, 630, fy=fy).resize((1200, 630), Image.LANCZOS)
    og.save(os.path.join(ART, slug + '.jpg'), 'JPEG', quality=80, optimize=True, progressive=True)
    assert os.path.getsize(os.path.join(ART, slug + '.jpg')) < 300_000
# icons
for s in (32, 192, 512): lg.resize((s, s), Image.LANCZOS).save(os.path.join(OUT, f'icon-{s}.png'), optimize=True)
# reels (2 of 4; the Li Shizhen reel (medical claims) and the clean-bowls TikTok repost stay in the bank unused).
# Two-pass H.264 at a fixed bitrate, max 480 wide, true aspect ratio kept, faststart: each file stays under 1 MB because the
# Bridge can only verify files up to 1 MB (-v2 names: the first >1 MB uploads on 30 Nov failed verification and stay on the server).
import subprocess
for rid, name, vb, ab in [('1475436944553009', 'reel-takehome-range-v2', '380k', '48k'), ('29368394419446163', 'reel-braised-sauce-v2', '150k', '40k')]:
    src_mp4 = os.path.join(M, f'reel_{rid}.mp4'); out = os.path.join(VID, name + '.mp4'); vf = "scale='min(480,iw)':-2"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src_mp4, '-vf', vf, '-c:v', 'libx264', '-preset', 'slow', '-b:v', vb, '-pass', '1', '-an', '-f', 'null', '/dev/null'], check=True, cwd='/tmp')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src_mp4, '-vf', vf, '-c:v', 'libx264', '-preset', 'slow', '-b:v', vb, '-pass', '2', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', ab, out], check=True, cwd='/tmp')
    assert os.path.getsize(out) < 1_000_000, (name, os.path.getsize(out))
    p = Image.open(os.path.join(M, f'reel_{rid}_poster.jpg')).convert('RGB'); p.thumbnail((540, 960)); p.save(os.path.join(VID, name + '.jpg'), 'JPEG', quality=78, optimize=True)
    print(name, p.size, os.path.getsize(out))
