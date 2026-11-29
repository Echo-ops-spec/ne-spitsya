"""Usage: python3 make_video.py scripts/NNN.json OUTDIR
Script JSON:
{"id":"004","title":"...","description":"...","lines":[{"text":"...","ls":1.25,"pause":1.0,"breath":false},...],
 "groups":[{"lines":[0,1],"scene":"HOME"},{"lines":[2],"scene":"WAR"},{"lines":[3,4],"scene":null},...],
 "flash_after_line":3}   # optional: white flash + flashback to WAR right after this line (null to skip)
"""
import numpy as np, json, os, sys, subprocess, wave
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import voice, scenes, street
W,H,FPS=1080,1920,30
NARROW="/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Regular.ttf"
def main(script_path,out):
    S=json.load(open(script_path)); os.makedirs(out,exist_ok=True)
    T=voice.make(S["lines"],out); L=T["timing"]; VEND=T["dur"]; DUR=VEND+3.0; NF=int(DUR*FPS)
    fa=S.get("flash_after_line"); FLASH=L[fa]["end"]+0.05 if fa is not None else 1e9
    G=[]
    for k,g in enumerate(S["groups"]):
        st=0.0 if k==0 else L[g["lines"][0]]["start"]-0.5; G.append((g["lines"],st,g.get("scene")))
    FN=ImageFont.truetype(NARROW,80)
    WT=[]
    for ln in L:
        ws=ln["text"].split(); lens=np.array([len(w)+1 for w in ws],float); c=np.cumsum(lens)/lens.sum()
        WT.append(list(zip(ws,ln["start"]+(ln["end"]-ln["start"])*np.concatenate([[0],c[:-1]]))))
    def frame(i):
        t=i/FPS; im=Image.new("RGB",(W,H),(0,0,0)); d=ImageDraw.Draw(im)
        gi=max(k for k,g in enumerate(G) if g[1]<=t); lines,g0,kind=G[gi]
        fb=FLASH<=t<FLASH+0.7
        if fb: kind="WAR"
        if t<VEND:
            if kind:
                b=scenes.grade(scenes.SCENES[kind](t)); a=1 if fb else min(1,(t-g0)/0.4)
                if a<1: b=Image.blend(Image.new("RGB",b.size),b,a)
                sx=int(5*np.sin(t*2.1)); sy=int(3*np.sin(t*1.7+1))
                if fb: r=np.random.default_rng(i); sx+=int(r.integers(-14,14)); sy+=int(r.integers(-10,10))
                im.paste(b,(sx,1060+sy))
            x0,y=130,330; sp=d.textlength(" ",font=FN)*1.9; x=x0
            for li in lines:
                if S["lines"][li].get("gap") and x!=x0: x=x0; y+=100
                if S["lines"][li].get("gap"): y+=40
                for w,ws in WT[li]:
                    if t<ws: break
                    wl=d.textlength(w,font=FN)
                    if x+wl>W-120: x=x0; y+=100
                    al=min(1,(t-ws)/0.12)*(0.6 if (S["lines"][li].get("silent") or S["lines"][li].get("inner")) else 1); d.text((x,y),w,font=FN,fill=tuple(int(235*al) for _ in range(3))); x+=wl+sp
            if FLASH<=t<FLASH+0.12: im=Image.blend(im,Image.new("RGB",(W,H),(255,250,240)),0.85)
        else:
            a=min(1,(t-VEND)/0.8); f=ImageFont.truetype(NARROW,46); s="не спится"
            d.text(((W-d.textlength(s,font=f))/2,1700),s,font=f,fill=tuple(int(150*a) for _ in range(3)))
        a=np.asarray(im).astype(np.int16)+street.GRAIN[i%3]//2
        return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    vid=os.path.join(out,"video.mp4")
    pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","26","-preset","medium","-pix_fmt","yuv420p",vid],stdin=subprocess.PIPE)
    for i in range(NF): pr.stdin.write(frame(i).tobytes())
    pr.stdin.close(); assert pr.wait()==0
    # ----- music -----
    sr=44100; n=int(sr*DUR); o=np.zeros(n); t=np.arange(n)/sr; rng=np.random.default_rng(int(S["id"]) if S["id"].isdigit() else 2)
    note=lambda m:440*2**((m-69)/12)
    for m,v in ((38,0.10),(45,0.06),(50,0.05),(53,0.035)):
        o+=v*np.sin(2*np.pi*note(m)*t+0.3*np.sin(2*np.pi*0.1*t))*(0.6+0.4*np.sin(2*np.pi*0.05*t))
    def piano(at,m,vol,dec=1.2):
        s0=int(at*sr); Ln=min(int(4*sr),n-s0)
        if Ln<=0: return
        tt=np.arange(Ln)/sr; f=note(m); env=np.exp(-tt*dec)*np.minimum(1,tt/0.008)
        o[s0:s0+Ln]+=vol*env*(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*2))
    mel=rng.choice([57,60,62,64,65],size=int(DUR/2.3)+1)
    for k,m in enumerate(mel): piano(0.4+k*2.3,int(m),0.06)
    def boom(at,vol,dur=2.5):
        s0=int(at*sr); Ln=min(int(dur*sr),n-s0)
        if Ln<=0: return
        tt=np.arange(Ln)/sr; x=np.cumsum(rng.normal(0,1,Ln)); x-=np.convolve(x,np.ones(800)/800,"same"); x/=np.abs(x).max()
        o[s0:s0+Ln]+=vol*x*np.exp(-tt*2.2)*np.minimum(1,tt/0.02)
    for k,(lines,st,kind) in enumerate(G):
        en=G[k+1][1] if k+1<len(G) else VEND
        if kind=="WAR":
            for t0,_,s_ in scenes.FL:
                if st<=t0<en: boom(t0+0.25,0.25*s_)
    if FLASH<1e8:
        boom(FLASH,0.9,3.0); s0=int(FLASH*sr); Ln=int(2.2*sr); tt=np.arange(Ln)/sr
        o[s0:s0+Ln]+=0.05*np.sin(2*np.pi*4200*tt)*np.exp(-tt*1.5)
    rain=np.cumsum(rng.normal(0,1,n)); rain-=np.convolve(rain,np.ones(60)/60,"same"); o+=rain/np.abs(rain).max()*0.025
    o[:int(0.3*sr)]*=np.linspace(0,1,int(0.3*sr)); o[-int(2*sr):]*=np.linspace(1,0,int(2*sr)); o=o/np.abs(o).max()*0.7
    mw=os.path.join(out,"music.wav"); w=wave.open(mw,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
    final=os.path.join(out,f"ne_spitsya_{S['id']}.mp4")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",vid,"-i",os.path.join(out,"voice.wav"),"-i",mw,"-filter_complex",
        "[1]aresample=44100,apad,asplit=2[vs][vm];[2]aresample=44100,volume=0.6[m];[m][vs]sidechaincompress=threshold=0.05:ratio=3:release=400[md];[md][vm]amix=inputs=2:duration=first:weights=1 1.3,alimiter=limit=0.95[a]",
        "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",final],check=True)
    print(final, round(DUR,1))
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
