"""Make web images from the Facebook pull (4 Dec 2026). Run: python3 media.py"""
import os
from PIL import Image, ImageOps
SRC = '/mnt/project-files/bba-eurocar/fb-pull-20261204/'
HERE = os.path.dirname(os.path.abspath(__file__))
MAP = {'shopfront': '480690441_641170488674063_7314830006042536672_n.jpg', 'ecu-board': '819785094_1114768531314254_5495791513626699945_n.jpg',
       'mini-dash': '819869962_1114765641314543_2233173481016870951_n.jpg', 'valve-body': '821523342_1114762594648181_4628255963871594163_n.jpg',
       'kia-bcm': '822787975_1114768514647589_2412714683063411295_n.jpg'}
GSRC = '/mnt/project-files/bba-eurocar/google-photos-20261204/'
GMAP = {'signboard': 'g-exterior.jpg', 'electronics-bench': 'g-workshop.jpg', 'injectors': 'g-video.jpg', 'oil-shelf': 'g-all.jpg', 'oil-rack': 'g-inside.jpg', 'honda-jazz': 'g-owner.jpg'}
LOGO = '289407080_124449273608773_4858774432984651977_n.jpg'
out = os.path.join(HERE, 'img')
for pid, f in list(MAP.items()) + [(k, None) for k in GMAP]:
    im = ImageOps.exif_transpose(Image.open(SRC + f if f else GSRC + GMAP[pid])).convert('RGB')
    for w in (480, 960):
        x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        x.save(f'{out}/p/{pid}-{w}.webp', quality=80, method=6)
lg = Image.open(SRC + LOGO).convert('RGB')
for s in (96, 512):
    lg.resize((s, s), Image.LANCZOS).save(f'{out}/logo-{s}.' + ('webp' if s == 96 else 'png'), **({'quality': 85} if s == 96 else {}))
lg.resize((180, 180), Image.LANCZOS).save(f'{out}/apple-touch-icon.png')
lg.resize((32, 32), Image.LANCZOS).save(f'{out}/favicon-32.png')
# share image 1200x630: real Google listing photo of the workshop front + logo
sf = Image.open(GSRC + GMAP['signboard']).convert('RGB')
og = ImageOps.fit(sf, (1200, 630), Image.LANCZOS, centering=(0.5, 0.3))
badge = lg.resize((230, 230), Image.LANCZOS)
og.paste(badge, (40, 360))
og.save(f'{out}/og.jpg', quality=85, optimize=True, progressive=False)
print('ok', sorted(os.listdir(out + '/p')))
