import numpy as np, json, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
rng=np.random.default_rng(21)
LINES=[]; VEND=1e9
FPS=30; DUR=60.0; NF=int(DUR*FPS)
W,H=1080,1920; S=1.12; BW,BH=int(W*S),int(H*S)
SERIF="/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"; ITAL="/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
def F(p,s): return ImageFont.truetype(p,s)
# ---------- static base (bigger, for slow push-in) ----------
y=np.linspace(0,1,BH)[:,None,None]
top=np.array([7,9,15]); bot=np.array([30,34,48])
base=Image.fromarray(((top+(bot-top)*y**1.5)*np.ones((BH,BW,3))).astype(np.uint8)).convert("RGBA")
d=ImageDraw.Draw(base,"RGBA"); HOR=int(BH*0.66)
windows=[]
x=-20
while x<BW:
    bw=int(rng.integers(160,300)); bh=int(rng.integers(260,620))
    d.rectangle([x,HOR-bh,x+bw,BH],fill=(11,12,18))
    for wy in range(HOR-bh+24,HOR-14,40):
        for wx in range(x+16,x+bw-20,34):
            if rng.random()<0.07: windows.append((wx,wy,rng.uniform(1,22)))
    x+=bw+int(rng.integers(0,30))
d.rectangle([0,HOR,BW,BH],fill=(9,10,14))
LX=int(BW*0.36); LY=HOR-520
for px in (-40,int(BW*0.62),BW+60):
    d.line([px,HOR+30,px,HOR-760],fill=(6,7,10),width=12); d.line([px-80,HOR-710,px+80,HOR-710],fill=(6,7,10),width=9)
for a,b in ((-40,int(BW*0.62)),(int(BW*0.62),BW+60)):
    for off in (-65,0,65):
        xs=np.linspace(a+off,b+off,60); ys=HOR-710+150*np.sin(np.linspace(0,np.pi,60)); d.line(list(zip(xs,ys)),fill=(6,7,10),width=3)
GLOW=Image.new("RGBA",(BW,BH),(0,0,0,0)); gd=ImageDraw.Draw(GLOW)
gd.ellipse([LX-260,LY-200,LX+260,LY+320],fill=(230,170,90,95))
gd.ellipse([LX-140,HOR+10,LX+200,HOR+380],fill=(230,170,90,45))   # wet-ground reflection
GLOW=GLOW.filter(ImageFilter.GaussianBlur(85))
FG=Image.new("RGBA",(BW,BH),(0,0,0,0)); fd=ImageDraw.Draw(FG)
fd.line([LX,HOR+40,LX,LY],fill=(5,6,9),width=14); fd.line([LX,LY+2,LX+70,LY+2],fill=(5,6,9),width=9)
fx=LX+150; fy=HOR+30
fd.ellipse([fx-14,fy-150,fx+14,fy-120],fill=(4,5,8)); fd.rounded_rectangle([fx-22,fy-122,fx+22,fy-30],12,fill=(4,5,8))
fd.rectangle([fx-15,fy-34,fx-5,fy+20],fill=(4,5,8)); fd.rectangle([fx+5,fy-34,fx+15,fy+20],fill=(4,5,8))
GRAIN=[np.random.default_rng(k).normal(0,5,(H,W))[...,None].astype(np.int16) for k in range(3)]
def wrap(t,f,maxw,dr):
    words=t.split(); lines=[""]
    for w_ in words:
        s=(lines[-1]+" "+w_).strip()
        if dr.textlength(s,font=f)<=maxw: lines[-1]=s
        else: lines.append(w_)
    return lines
def frame(i):
    t=i/FPS
    im=base.copy(); d=ImageDraw.Draw(im,"RGBA")
    for wx,wy,off in windows:
        if t<off: d.rectangle([wx,wy,wx+14,wy+19],fill=(214,170,96,190))
    flick=1.0 if not (7.0<t<7.25 or 14.6<t<14.7) else 0.35
    g=GLOW.copy(); g.putalpha(g.getchannel("A").point(lambda v:int(v*flick)))
    im=Image.alpha_composite(im,g); im=Image.alpha_composite(im,FG)
    d=ImageDraw.Draw(im,"RGBA"); d.ellipse([LX+58,LY-6,LX+82,LY+14],fill=(255,214,150,int(255*flick)))
    # slow push-in toward the lamp
    z=1.0+0.07*(t/DUR); cw,ch=BW/z/ S*1.0, BH/z/S*1.0
    cw,ch=W*S/z,H*S/z; cx,cy=BW/2-(BW/2-LX)*0.15*(t/DUR),BH/2
    im=im.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,H),Image.BICUBIC)
    d=ImageDraw.Draw(im,"RGBA")
    r=np.random.default_rng(i)
    for _ in range(260):
        rx=r.uniform(0,W); ry=r.uniform(0,H); L=r.uniform(26,50)
        d.line([rx,ry,rx-7,ry+L],fill=(175,185,205,int(r.integers(22,60))),width=2)
    # subtitles
    f=F(ITAL,62)
    for k,ln in enumerate(LINES):
        nxt=LINES[k+1]["start"] if k+1<len(LINES) else VEND+0.3
        a0=ln["start"]-0.15; a1=min(nxt-0.1,ln["end"]+1.4)
        if a0<=t<=a1:
            al=min(1,(t-a0)/0.35,(a1-t)/0.35)
            ls=wrap(ln["text"],f,880,d)
            for j,s in enumerate(ls):
                tw=d.textlength(s,font=f); yy=560+j*86-len(ls)*43
                d.text(((W-tw)/2+2,yy+3),s,font=f,fill=(0,0,0,int(160*al)))
                d.text(((W-tw)/2,yy),s,font=f,fill=(236,232,224,int(255*al)))
    if t>VEND+0.2:
        al=min(1,(t-VEND-0.2)/0.8)
        ov=Image.new("RGBA",(W,H),(8,9,13,int(170*al))); im=Image.alpha_composite(im,ov); d=ImageDraw.Draw(im,"RGBA")
        f1=F(SERIF,120); s="не спится"; d.text(((W-d.textlength(s,font=f1))/2,760),s,font=f1,fill=(236,232,224,int(255*al)))
        if t>VEND+1.4:
            a2=min(1,(t-VEND-1.4)/0.6); f2=F(ITAL,58); s="а тебе?"
            d.text(((W-d.textlength(s,font=f2))/2,930),s,font=f2,fill=(200,170,120,int(255*a2)))
    # film grain
    a=np.asarray(im.convert("RGB")).astype(np.int16)+GRAIN[i%3]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
