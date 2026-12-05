# Gera music.wav e sfx.wav (faixas separadas) para o episódio. Uso: python3 audio.py <duracao_s> <pasta>
import numpy as np, wave, sys
SR=44100; D=float(sys.argv[1]); out=sys.argv[2]; N=int(D*SR); rng=np.random.default_rng(4)
def save(n,x): x=np.clip(x,-1,1); w=wave.open(f'{out}/{n}','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes())
def put(buf,t,x):
    i=int(t*SR)
    if i>=len(buf) or i<0: return
    x=x[:len(buf)-i]; buf[i:i+len(x)]+=x
def env(n,a=0.005,d=0.2): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def tone(f,dur,d=0.2,kind='tri'):
    n=int(dur*SR); t=np.arange(n)/SR; ph=2*np.pi*f*t
    w=np.sin(ph) if kind=='sin' else 2/np.pi*np.arcsin(np.sin(ph))
    return w*env(n,d=d)
def lp(x,k):
    y=np.zeros_like(x); a=0
    c=np.cumsum(x); y[k:]=(c[k:]-c[:-k])/k; y[:k]=c[:k]/np.arange(1,k+1); return y
note=lambda m:440*2**((m-69)/12)
# ---- música: loop leve de ukulele/baixo, 104 bpm ----
music=np.zeros(N); beat=60/104; chords=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]
PAUSE=(44.4,45.9); OUT=60.05
b=0
while b*beat<D:
    t=b*beat; ch=chords[(b//4)%4]; mute=PAUSE[0]<=t<PAUSE[1]
    if not mute:
        if b%2==0: put(music,t,0.55*tone(note(ch[0]-24),0.5,d=0.25,kind='sin'))
        for k,off in enumerate([0,0.5]):
            for j,m in enumerate(ch): put(music,t+off*beat+j*0.012,0.16*tone(note(m+12 if off else m),0.35,d=0.12))
        n=int(0.05*SR); put(music,t+beat/2,0.08*rng.standard_normal(n)*env(n,d=0.015))
        if b%4==0: put(music,t,0.5*np.sin(2*np.pi*np.cumsum(np.linspace(110,45,int(.18*SR)))/SR)*env(int(.18*SR),d=0.07))
        if b%4==2: n=int(0.12*SR); put(music,t,0.14*lp(rng.standard_normal(n),3)*env(n,d=0.04))
    b+=1
if PAUSE: put(music,PAUSE[0],0.25*tone(55,1.5,d=1.0,kind='sin'))
music*=np.minimum(1,np.arange(N)/SR/0.3)*np.minimum(1,(D-np.arange(N)/SR)/1.0)
# ---- efeitos ----
sfx=np.zeros(N)
def pop(t,f=520):
    n=int(.09*SR); fr=np.linspace(f,f*1.9,n); put(sfx,t,0.6*np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,d=0.03))
def whoosh(t,dur=0.4):
    n=int(dur*SR); x=rng.standard_normal(n); k=np.sin(np.linspace(0,np.pi,n))**2; put(sfx,t,0.35*lp(x,12)*k*3)
def thud(t):
    n=int(.3*SR); put(sfx,t,0.9*np.sin(2*np.pi*np.cumsum(np.linspace(140,50,n))/SR)*env(n,d=0.08)); m=int(.05*SR); put(sfx,t,0.3*rng.standard_normal(m)*env(m,d=0.01))
def ding(t,f=1760):
    put(sfx,t,0.4*tone(f,1.0,d=0.35,kind='sin')+0.2*tone(f*1.5,1.0,d=0.25,kind='sin'))
def buzz(t):
    n=int(.28*SR); tt=np.arange(n)/SR; put(sfx,t,0.35*np.sign(np.sin(2*np.pi*120*tt))*lp(np.ones(n),1)*env(n,a=0.01,d=0.15))
def scribble(t,dur=0.5):
    n=int(dur*SR); x=rng.standard_normal(n)-lp(rng.standard_normal(n),40); m=0.5+0.5*np.sin(2*np.pi*14*np.arange(n)/SR); put(sfx,t,0.12*lp(x,4)*m*np.sin(np.linspace(0,np.pi,n)))
def sting(t):
    for j,m in enumerate([62,58,55]): put(sfx,t+j*0.13,0.4*tone(note(m),0.7,d=0.3))
for t in [2.3,3.55,4.85,5.55,13.4,15.5,19.1,20.5,20.8,26.1,26.9,27.2,27.5,27.8,32.3,33.6,35.2,35.42,35.64,35.86,36.08,38.7,41.1,45.9,47.6,48.3,49.0,50.3,50.9,52.2,53.0,57.9,58.1,60.15,60.35,62.65,63.5,64.4]:
    pop(t, 420+ (hash(round(t*10))%5)*70)
for t in [3.4,11.5,13.2,17.4,18.95,45.75,55.0,57.7,60.0]: whoosh(t)
for t in [11.0,37.3,43.4]: thud(t)
buzz(10.7); ding(17.46,1320); scribble(21.9,1.4); scribble(39.7,0.5); whoosh(29.3,1.3); pop(24.1,300); pop(24.55,300); pop(25.0,300)
sting(44.5); thud(44.5)
for k in range(5): ding(60.8+k*0.12,2093)
for i,tk in enumerate(np.arange(7.4,8.9,0.16)): pop(tk,300+i*40)
save('music.wav',music*0.8); save('sfx.wav',sfx*0.8)
