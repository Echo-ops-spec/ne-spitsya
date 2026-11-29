"""Ruslan (Piper) voice with natural pauses and soft breaths. Writes voice.wav + timing.json into OUT dir."""
import numpy as np, wave, subprocess, sys, json, os, urllib.request
from scipy.signal import butter, sosfilt
SR=22050
HERE=os.path.dirname(os.path.abspath(__file__)); MODEL=os.path.join(HERE,"ru_RU-ruslan-medium.onnx")
def ensure_model():
    base="https://huggingface.co/rhasspy/piper-voices/resolve/main/ru/ru_RU/ruslan/medium/"
    for f in ("ru_RU-ruslan-medium.onnx","ru_RU-ruslan-medium.onnx.json"):
        p=os.path.join(HERE,f)
        if not os.path.exists(p): urllib.request.urlretrieve(base+f,p)
def synth(text,ls,tries=5):
    # Piper sometimes ends a phrase abruptly (last syllable clipped). Render a few takes, keep the one whose end decays most.
    best=None
    for _ in range(tries):
        a=synth1(text,ls); nz=np.where(np.abs(a)>0.004)[0]; e=nz[-1]
        score=np.abs(a[max(e-int(SR*0.05),0):e]).max()/np.abs(a).max()
        if best is None or score<best[0]: best=(score,a)
        if score<0.06: break
    return best[1]
def synth1(text,ls):
    p=subprocess.run([sys.executable,"-m","piper","-m",MODEL,"--length-scale",str(ls),"--noise-scale","0.8","--noise-w","0.95","--output-raw"],input=text.encode(),capture_output=True)
    a=np.frombuffer(p.stdout,np.int16).astype(np.float32)/32768
    nz=np.where(np.abs(a)>0.004)[0]  # low threshold so soft last syllables are kept
    return np.concatenate([a[max(nz[0]-300,0):nz[-1]+1],np.zeros(int(SR*0.18),np.float32)])
def breath(rng):
    d=rng.uniform(0.5,0.7); n=int(SR*d)
    x=np.cumsum(rng.normal(0,1,n)); x-=np.convolve(x,np.ones(400)/400,"same"); y=np.zeros(n)
    for fc,bw,g in ((500,300,1.0),(1500,500,0.6),(2600,700,0.35)):
        y+=g*sosfilt(butter(2,[fc-bw/2,fc+bw/2],btype="band",fs=SR,output="sos"),x)
    t=np.linspace(0,1,n); env=np.where(t<0.75,(t/0.75)**2,np.cos((t-0.75)/0.25*np.pi/2)**2)
    env*=1+0.15*np.sin(2*np.pi*rng.uniform(3,6)*t); y*=env; return y/np.abs(y).max()*0.018
def make(lines,out):
    ensure_model(); rng=np.random.default_rng(11)
    parts=[np.zeros(int(SR*0.35))]; pos=len(parts[0]); timing=[]
    for ln in lines:
        if ln.get("breath"):
            for p in (np.zeros(int(SR*0.15)),breath(rng),np.zeros(int(SR*0.08))): parts.append(p); pos+=len(p)
        if ln.get("silent") and not ln.get("inner"):  # text-only line (inner thought): no voice, just time on screen
            n=int(SR*ln["silent"]); timing.append({"text":ln["text"],"start":pos/SR,"end":(pos+n)/SR})
            parts.append(np.zeros(n)); pos+=n; z=np.zeros(int(SR*ln.get("pause",0.6))); parts.append(z); pos+=len(z); continue
        seg=synth(ln["text"],ln.get("ls",1.25))
        if ln.get("pitch"):  # <1 = lower + slower (older man)
            k=ln["pitch"]; seg=np.interp(np.arange(0,len(seg)-1,k),np.arange(len(seg)),seg).astype(np.float32)
        f=int(SR*0.04); seg[-f:]*=np.linspace(1,0,f); seg*=rng.uniform(0.9,1.0)  # fade only the silent tail
        if ln.get("inner"):  # inner voice: quieter, softer, darker
            seg=sosfilt(butter(2,3000,btype="low",fs=SR,output="sos"),seg).astype(np.float32)*0.42
        timing.append({"text":ln["text"],"start":pos/SR,"end":(pos+len(seg))/SR})
        parts.append(seg); pos+=len(seg); z=np.zeros(int(SR*ln.get("pause",1.0))); parts.append(z); pos+=len(z)
    y=np.concatenate(parts); y/=np.abs(y).max()*1.1
    raw=os.path.join(out,"voice_raw.wav"); w=wave.open(raw,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af","asetrate=22050*0.97,aresample=44100,atempo=1.0309,highpass=f=80,lowpass=f=6800,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=250,aecho=0.85:0.4:30|70:0.10|0.05","-ar","44100",os.path.join(out,"voice.wav")],check=True)
    T={"timing":timing,"dur":len(y)/SR}; json.dump(T,open(os.path.join(out,"timing.json"),"w"),ensure_ascii=False,indent=1); return T
