from PIL import Image, ImageOps
import glob, os, json
OUT='/home/user/edwin-ai-monitor-android/site-uploads/tnnauto/job-photos-20261230/images/articles'
os.makedirs(OUT,exist_ok=True)
def src(n):
    return glob.glob(f'/tmp/tnn/in*/*-10009229{n}.jpg')[0]
JOBS={
 'subaru-forester-tr580-cvt-coolant-in-gearbox-oil-johor-bahru':['11','08','09','10','12','14'],
 'bmw-x1-tf72-6-speed-automatic-gearbox-overhaul-johor-bahru':['20','15','16','19','22','24','25'],
 'mercedes-722-6-automatic-transmission-rebuild-johor-bahru':['30','28','29','31','34','35'],
 'toyota-agh30-k114-cvt-transmission-repair-johor-bahru':['40','39','41','42','43'],
}
meta={}
for slug,ns in JOBS.items():
    meta[slug]=[]
    for i,n in enumerate(ns):
        im=ImageOps.exif_transpose(Image.open(src(n))).convert('RGB')
        if n in ('39','40','41','42','43'):  # crop phone watermark at bottom
            w,h=im.size; im=im.crop((0,0,w,int(h*0.9)))
        name=f'{slug}.jpg' if i==0 else f'{slug}-{i}.jpg'
        im.save(f'{OUT}/{name}',quality=82,optimize=True,progressive=True)
        meta[slug].append((name,)+im.size)
        if i==0:
            w,h=im.size; t=1200/630
            if w/h>t: nw=int(h*t); c=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
            else: nh=int(w/t); top=max(0,int((h-nh)*0.4)); c=im.crop((0,top,w,top+nh))
            c.resize((1200,630),Image.LANCZOS).save(f'{OUT}/{slug}-og.jpg',quality=82,optimize=True)
# CVT video poster + og
slug='cvt-pulley-leaking-johor-bahru'
im=Image.open('/tmp/tnn/vid/s1.jpg').convert('RGB'); im.save(f'{OUT}/{slug}.jpg',quality=85); meta[slug]=[(f'{slug}.jpg',)+im.size]
im13=Image.open('/tmp/tnn/vid/s13.jpg').convert('RGB'); im13.save(f'{OUT}/{slug}-1.jpg',quality=85); meta[slug].append((f'{slug}-1.jpg',)+im13.size)
w,h=im.size; bg=im.resize((1200,int(1200*h/w))).crop((0,400,1200,1030))
from PIL import ImageFilter
bg=bg.filter(ImageFilter.GaussianBlur(18)); fg=im.resize((int(630*w/h),630)); bg.paste(fg,((1200-fg.size[0])//2,0)); bg.save(f'{OUT}/{slug}-og.jpg',quality=82)
json.dump(meta,open('/tmp/tnn/gen/imgmeta.json','w'),indent=1)
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(f'{OUT}/{f}')//1024,'KB')
