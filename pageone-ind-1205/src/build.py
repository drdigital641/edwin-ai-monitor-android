import os, sys, engine, c_property, c_detail, c_reno, c_fin
from PIL import Image, ImageDraw, ImageFont
OUT=os.path.join(os.path.dirname(__file__),'..','out'); SH=os.path.join(os.path.dirname(__file__),'..','shots')
ALL=c_property.PAGES+c_detail.PAGES+c_reno.PAGES+c_fin.PAGES
from stars import STAR
for p in ALL: p['star']=STAR.get(p['path'])
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def og(p,dst):
    W,H=1200,630; im=Image.new('RGB',(W,H),'#060b18'); d=ImageDraw.Draw(im)
    for x in range(W):  # accent bar
        t=x/W; c=(int(255),int(61+(176-61)*t),int(87-(87-32)*t)); d.line([(x,H-10),(x,H)],fill=c)
    shot=Image.open(os.path.join(SH,os.path.basename(p['img']['src']))).convert('RGB').resize((390,520))
    m=Image.new('L',shot.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,389,519],28,fill=255)
    d.rounded_rectangle([W-470,45,W-470+410,45+540],34,fill='#1b2440')
    im.paste(shot,(W-460,55),m)
    f=ImageFont.truetype(FB,58); y=110; words=p['h1'].split(); line=''
    lines=[]
    for w in words:
        if d.textlength((line+' '+w).strip(),font=f)>620: lines.append(line); line=w
        else: line=(line+' '+w).strip()
    lines.append(line)
    if len(lines)>4: f=ImageFont.truetype(FB,48)
    for l in lines: d.text((60,y),l,font=f,fill='white'); y+=f.size+12
    d.text((60,H-120),'Page One Singapore',font=ImageFont.truetype(FB,30),fill='#ffb020')
    d.text((60,H-78),'From S$100/month · WhatsApp Edwin',font=ImageFont.truetype(FR,24),fill='#c9d1e6')
    im.save(dst,'JPEG',quality=84,optimize=True,progressive=True)
for p in ALL:
    d=os.path.join(OUT,p['path'].strip('/')); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(engine.page(p))
    os.makedirs(os.path.join(OUT,'images/industries'),exist_ok=True)
    og(p,os.path.join(OUT,p['og'].lstrip('/')))
import shutil
for p in ALL:
    s=os.path.basename(p['img']['src']); shutil.copy(os.path.join(SH,s),os.path.join(OUT,'images/industries',s))
print(len(ALL),'pages')
