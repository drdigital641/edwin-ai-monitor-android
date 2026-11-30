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
# icons
for s in (32, 192, 512): lg.resize((s, s), Image.LANCZOS).save(os.path.join(OUT, f'icon-{s}.png'), optimize=True)
# reels (2 of 4; the Li Shizhen reel (medical claims) and the clean-bowls TikTok repost stay in the bank unused)
for rid, name in [('1475436944553009', 'reel-takehome-range'), ('29368394419446163', 'reel-braised-sauce')]  # clean-bowls reel = third-party TikTok repost with guests' faces: not used:
    # re-encode (H.264 crf 30, max 540 wide, true aspect ratio kept, faststart) so each clip stays under ~1.6 MB for the Bridge
    import subprocess
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(M, f'reel_{rid}.mp4'), '-vf', "scale='min(540,iw)':-2", '-c:v', 'libx264', '-preset', 'slow', '-crf', '30', '-profile:v', 'main', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '64k', os.path.join(VID, name + '.mp4')], check=True)
    p = Image.open(os.path.join(M, f'reel_{rid}_poster.jpg')).convert('RGB'); p.thumbnail((540, 960)); p.save(os.path.join(VID, name + '.jpg'), 'JPEG', quality=78, optimize=True)
    print(name, p.size)
