"""One steady score under the whole film, always under the voice: mix.py film.json voice.wav pieces-folder score.json out.wav

film.json is the timeline at its final speed, voice.wav the sound of the recording, and score.json says which piece plays
from which chapter. UNDER is how far below the voice the music stands, in dB. The film has 28; 17 was too loud."""
import json, os, subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter1d, minimum_filter1d
from scipy.signal import butter, sosfiltfilt

R = 48000
db = lambda v: 10 ** (v / 20)
def load(f,ch=2): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac",str(ch),"-ar",str(R),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).astype(np.float64)
def kw(x): # rough K weighting: no deep bass, a little more presence
    return sosfiltfilt(butter(1,90,"hp",fs=R,output="sos"),x,axis=0)+.26*sosfiltfilt(butter(1,2000,"hp",fs=R,output="sos"),x,axis=0)
def rms(x,win): # moving power
    p=(kw(x)**2).sum(1); n=int(win*R/480); q=np.add.reduceat(p,np.arange(0,len(p),480))/480; return np.convolve(np.pad(q,(n//2,n-1-n//2),"edge"),np.ones(n)/n,"valid")
def beats(x): # tempo near 80 and where the first beat falls
    m=x.mean(1); e=np.sqrt(np.add.reduceat(m**2,np.arange(0,len(m),240))/240); o=np.maximum(0,np.diff(np.log(e+1e-4),prepend=0)); o[:20]=0; o-=o.mean(); best=(-9,0,0); t=np.arange(len(o))/200
    for bpm in np.arange(76,84.01,.02):
        c=(o*np.exp(-2j*np.pi*t*bpm/60)).sum()
        if abs(c)>best[0]: best=(abs(c),bpm,(np.angle(c)/(-2*np.pi)%1)*60/bpm)
    return best[1],best[2],best[0]/np.abs(o).sum()
def smooth(x,sec,hz=100):
    n=max(1,int(sec*hz)); k=np.hanning(n+2)[1:-1]; k/=k.sum(); return np.convolve(np.pad(x,(n//2,n-1-n//2),"edge"),k,"valid")
def level(x,to): # the whole piece at one loudness: slow, so that nothing is heard moving
    g=to-10*np.log10(np.maximum(rms(x,9),1e-7)); g=smooth(np.clip(g,-30,30),8); return x*db(np.interp(np.arange(len(x))/R,np.arange(len(g))/100,g))[:,None]
def soften(x): # no ticks: sharp attacks are held to a little over the notes around them, and the very top is turned down
    low=sosfiltfilt(butter(2,1800,"lp",fs=R,output="sos"),x,axis=0); hi=x-low; h=48
    e=np.sqrt(np.add.reduceat((hi**2).sum(1),np.arange(0,len(x),h))/h); body=np.sqrt(smooth(np.minimum(e,np.percentile(e,97))**2,1.5,1000))+1e-5
    g=np.minimum(1,1.7*body/np.maximum(maximum_filter1d(e,9),1e-9)); g=smooth(minimum_filter1d(g,15),.012,1000); hi*=np.interp(np.arange(len(x)),np.arange(len(g))*h,g)[:,None]
    y=low+hi; top=sosfiltfilt(butter(1,5000,"hp",fs=R,output="sos"),y,axis=0); return y-.65*top
def turn(k): return np.sin(np.clip(k,0,1)*np.pi/2) # both sides of a join add up to the same loudness
def main():
    film,voice_file,pieces_in,score,f=sys.argv[1:6]
    t=json.load(open(film)); fps=t["fps"]; D=sum(s["frames"] for s in t["scenes"])/fps; N=int(round(D*R)); T=np.arange(N)/R
    opens=[]; at=0
    for s in t["scenes"]:
        for l in s["layers"]:
            c=l["content"]
            if c["kind"]=="show" and c["show"]["part"]["part"]=="chapter" and c["from"]==0: opens.append((at+l["start"])/fps)
        at+=s["frames"]
    print("chapters open at",[round(o,1) for o in opens])
    # the voice as it stands in the film, for the ducking and the levels
    v=load(voice_file,1)[:,0]; voice=np.zeros(N); at=0
    for s in t["scenes"]:
        a=int(s["voice"].get("from",0)/fps*R); n=int(s["frames"]/fps*R); i=int(at/fps*R); x=v[a:a+n]; n=min(len(x),N-i); voice[i:i+n]=x[:n]; at+=s["frames"]
    h=480; e=np.sqrt(np.add.reduceat(voice**2,np.arange(0,N,h))/h); talk=(e>.012).astype(float)
    VOICE=10*np.log10((kw(np.repeat(voice[:,None],2,1))**2).sum(1)[np.repeat(talk>0,h)[:N]].mean()); LOW=float(os.environ.get("UNDER","28"))
    # From which chapter each piece plays. Chapter 1 is the start of the film.
    rows=json.load(open(score)); at_=[0 if r["chapter"]<=1 else opens[r["chapter"]-2] for r in rows]
    plan=[(a,b,r["piece"]) for a,b,r in zip(at_,at_[1:]+[D],rows)]
    pieces={}
    for n in sorted({r["piece"] for r in rows}):
        x=load(f"{pieces_in}/{n}.wav"); bpm,ph,_=beats(x); print(n,"tempo",round(bpm,2))
        x=x[int(ph*R):]; x=sosfiltfilt(butter(2,55,"hp",fs=R,output="sos"),x,axis=0)
        x=x-.35*sosfiltfilt(butter(1,[900,3400],"bp",fs=R,output="sos"),x,axis=0) # room for speech
        pieces[n]=(level(soften(x),VOICE-LOW),60/bpm)
    bed=np.zeros((N+R*20,2)); J=6. # seconds a join takes
    for k,(a,b,n) in enumerate(plan):
        x,beat=pieces[n]; bar=beat*4; use=8*bar if n in [q[2] for q in plan[:k]] else 0 # comes back at another place the second time
        a0=max(0,a-J/2) if k else 0.
        if k: a0=was[0]+round((a0-was[0])/was[1])*was[1] # the new piece comes in on a bar of the one before
        was=(a0,bar); b0=b+J/2 if k<len(plan)-1 else D; need=b0-a0; body=[]; got=0; src=use; end=len(x)/R-7
        # Longer than the piece: back to an earlier bar, joined over two bars.
        lap=2*bar; out=np.zeros((int((need+20)*R),2)); pos=0.
        while pos<need:
            span=min(end-src,need-pos+lap); span=max(bar*4,np.ceil(span/bar)*bar); seg=x[int(src*R):int((src+span)*R)].copy(); n_=len(seg); m=int(lap*R)
            if pos>0: seg[:m]*=turn(np.arange(m)/m)[:,None]
            if pos+span<need: seg[-m:]*=turn(1-np.arange(m)/m)[:,None]
            i=int(pos*R); q=min(n_,len(out)-i); out[i:i+q]+=seg[:q]; pos+=n_/R-lap; src=8*bar
        out=out[:int(need*R)]; m=int(J*R)
        if k: out[:m]*=turn(np.arange(m)/m)[:,None]
        if k<len(plan)-1: out[-m:]*=turn(1-np.arange(m)/m)[:,None]
        i=int(a0*R); bed[i:i+len(out)]+=out
    bed=level(bed[:N],VOICE-LOW)
    # Ducking: a little louder while nobody speaks, slow both ways so it is never heard pumping.
    from_=np.zeros_like(talk); hold=0
    for i in range(len(talk)): hold=70 if talk[i] else max(0,hold-1); from_[i]=hold>0
    look=np.concatenate([from_[25:],np.repeat(from_[-1],25)]); sp=smooth(np.maximum(look,from_),1.0); g=(1-sp)*1.0
    tt=np.arange(len(g))/100
    for o in opens: g+=.8*np.exp(-((tt-o-1.2)/2.2)**2) # each new part opens with a little more music
    g+=2.*np.clip((tt-(D-9))/6,0,1); gain=np.interp(T,tt,g); bed*=db(gain)[:,None]
    bed[:int(1.2*R)]*=turn(np.arange(int(1.2*R))/(1.2*R))[:,None]; m=int(3.2*R); bed[-m:]*=(np.cos(np.linspace(0,np.pi/2,m))**1.5)[:,None]
    bed=np.clip(bed,-.9,.9)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(R),"-ac","2","-i","-","-c:a","pcm_s16le",f],input=bed.astype(np.float32).tobytes(),check=True)
    r=10*np.log10(rms(bed,3)+1e-12)
    print("voice",round(VOICE,1),"dB, speaking",round(talk.mean()*100),"% of the time, music every 15 s:",r[::1500].round(0).astype(int).tolist())
if __name__=="__main__": main()
