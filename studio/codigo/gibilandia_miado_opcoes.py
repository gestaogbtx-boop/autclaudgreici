import numpy as np, wave, sys
def miado(base=800, pico=500, d=0.6, m=0.07, F=(500,1300,800), F2=(2400,1800,1300), seed=1):
    sr=24000; t=np.linspace(0,d,int(sr*d),endpoint=False); u=t/d
    f0=base+pico*np.sin(np.pi*np.clip(u*1.2,0,1))**1.2-150*u
    def interp(a,b,c): return np.where(u<0.3,a+(b-a)*u/0.3,b+(c-b)*(u-0.3)/0.7)
    F1=interp(*map(float,F)); FF2=interp(*map(float,F2))
    nas=np.clip(1-t/m,0,1)  # "m" nasal no começo: formante baixo e abafado
    F1=F1*(1-nas)+260*nas; FF2=FF2*(1-nas)+1000*nas
    fase=2*np.pi*np.cumsum(f0)/sr; y=np.zeros_like(t)
    for k in range(1,16):
        fk=k*f0
        a=np.exp(-((fk-F1)/300)**2)+0.8*np.exp(-((fk-FF2)/400)**2)+0.25*np.exp(-((fk-3200)/500)**2)
        y+=a*np.sin(k*fase+0.3*k)
    y*=np.minimum(1,t/0.03)*np.minimum(1,(d-t)/0.18)*(1-0.5*nas)
    return (y/np.abs(y).max()*0.6).astype(np.float32),sr
cfg=eval(sys.argv[2])
y,sr=miado(**cfg)
w=wave.open(sys.argv[1],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
