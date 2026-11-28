"""Scene bands 1080x608: HOME (rainy street), WAR (night field, barbed wire, distant flashes), ROOM (man by window)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import street
BWd,BHd=1080,608
rng=np.random.default_rng(8)
# ---------- WAR field ----------
HZ=360
def war_layers():
    y=np.linspace(0,1,BHd)[:,None,None]
    sky=(np.array([9,9,11])+np.array([22,15,10])*np.clip((y*BHd-120)/(HZ-120),0,1)**2)*np.ones((BHd,BWd,3))
    bg=Image.fromarray(sky.astype(np.uint8)).convert("RGBA")
    fg=Image.new("RGBA",(BWd,BHd),(0,0,0,0)); d=ImageDraw.Draw(fg)
    d.rectangle([0,HZ,BWd,BHd],fill=(13,12,11,255))
    x=0
    while x<BWd:
        w_=int(rng.integers(20,70)); h_=int(rng.integers(6,40)); d.rectangle([x,HZ-h_,x+w_,HZ],fill=(8,8,8,255)); x+=w_
    posts=[(60,600,90,300),(430,600,450,350),(800,600,825,320),(1060,600,1085,300)]
    for x0,y0,x1,y1 in posts: d.line([x0,y0,x1,y1],fill=(4,4,4,255),width=12)
    for k in range(len(posts)-1):
        for h_off in (0,55,110):
            a_=posts[k]; b_=posts[k+1]
            xs=np.linspace(a_[2],b_[2],40); ys=np.linspace(a_[3]+h_off,b_[3]+h_off,40)+18*np.sin(np.linspace(0,np.pi,40))
            d.line(list(zip(xs,ys)),fill=(5,5,5,255),width=3)
            for xx,yy in list(zip(xs,ys))[::4]: d.line([xx-6,yy-6,xx+6,yy+6],fill=(5,5,5,255),width=2); d.line([xx-6,yy+6,xx+6,yy-6],fill=(5,5,5,255),width=2)
    fogn=np.random.default_rng(5).random((BHd//16,BWd//16))
    fog=Image.fromarray((fogn*255).astype(np.uint8)).resize((BWd*2,BHd),Image.BICUBIC).filter(ImageFilter.GaussianBlur(20))
    return bg,fg,fog
WBG,WFG,WFOG=war_layers()
FL=[(rng.uniform(0,40),rng.uniform(80,1000),rng.uniform(0.5,1.0)) for _ in range(45)]
def war(t):
    g=Image.new("RGBA",(BWd,BHd),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for t0,x,s_ in FL:
        dt=t-t0
        if 0<=dt<1.2:
            a_=int(210*s_*np.exp(-dt*3.5)); r=int(120+200*s_)
            gd.ellipse([x-r,HZ-r*0.5,x+r,HZ+r*0.2],fill=(255,150,60,a_))
    im=Image.alpha_composite(WBG,g.filter(ImageFilter.GaussianBlur(40)))
    im=Image.alpha_composite(im,WFG)
    off=int(t*25)%BWd; fog=WFOG.crop((off,0,off+BWd,BHd))
    fl=Image.new("RGBA",(BWd,BHd),(70,65,62,0)); fl.putalpha(fog.point(lambda v:int(v*0.12)))
    return Image.alpha_composite(im,fl).convert("RGB")
# ---------- ROOM window ----------
def room(t):
    im=Image.new("RGB",(BWd,BHd),(14,15,18)); d=ImageDraw.Draw(im,"RGBA")
    wx0,wy0,wx1,wy1=560,70,930,540
    sky=Image.new("RGB",(wx1-wx0,wy1-wy0),(32,38,52)); sd=ImageDraw.Draw(sky)
    r=np.random.default_rng(3)
    for _ in range(40): x=r.uniform(0,370); y=r.uniform(250,470); sd.ellipse([x-3,y-3,x+3,y+3],fill=(220,170,100))
    sky=sky.filter(ImageFilter.GaussianBlur(4)); im.paste(sky,(wx0,wy0))
    rr=np.random.default_rng(int(t*30))
    for _ in range(25):
        x=rr.uniform(wx0,wx1); y=rr.uniform(wy0,wy1); d.line([x,y,x+1,y+rr.uniform(10,30)],fill=(180,190,210,60),width=2)
    d.rectangle([wx0,wy0,wx1,wy1],outline=(8,8,10),width=16); d.line([(wx0+wx1)/2,wy0,(wx0+wx1)/2,wy1],fill=(8,8,10),width=12); d.line([wx0,(wy0+wy1)/2,wx1,(wy0+wy1)/2],fill=(8,8,10),width=12)
    glow=Image.new("RGBA",(BWd,BHd),(0,0,0,0)); ImageDraw.Draw(glow).polygon([(wx0,wy0),(wx1,wy0),(wx1-120,BHd),(wx0-260,BHd)],fill=(60,70,95,40))
    im=Image.alpha_composite(im.convert("RGBA"),glow.filter(ImageFilter.GaussianBlur(30))); d=ImageDraw.Draw(im,"RGBA")
    # silhouette sitting, head slightly bowed (breathing motion)
    b=3*np.sin(t*1.3); cx=330
    d.ellipse([cx-62,250+b,cx+58,380+b],fill=(3,3,4)); d.rounded_rectangle([cx-190,370+b,cx+170,BHd+40],80,fill=(3,3,4))
    return im.convert("RGB")
def home(t):
    return street.frame(int(t*30)%street.NF).crop((0,520,1080,1128))
def grade(im): return ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.4)).enhance(0.9).filter(ImageFilter.GaussianBlur(1.0))
SCENES={'HOME':home,'WAR':war,'ROOM':room}
