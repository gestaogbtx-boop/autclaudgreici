# Gera music.wav, sfx.wav e crowd.wav (faixas separadas) para o episódio. Uso: python3 audio.py <duracao_s> <pasta>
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
# ---- música: bandinha de talk show (swing, baixo andando, órgão, vassourinha), 126 bpm ----
music=np.zeros(N); beat=60/126; PAUSE=(44.4,45.9)
hp=lambda x,k: x-lp(x,k)
def organ(ms,dur,g=0.1):
    n=int(dur*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms:
        f=note(m); x+=np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*2*f*t)+0.25*np.sin(2*np.pi*3*f*t)
    return g*x*np.minimum(1,t/0.01)*np.minimum(1,(dur-t)/0.03)*(1+0.15*np.sin(2*np.pi*6*t))
def brass(ms,dur,g=0.12):
    n=int(dur*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms: x+=2*((note(m)*t)%1)-1
    return g*lp(x,10)*np.minimum(1,t/0.02)*np.exp(-t/(dur*0.6))
# blues de 12 compassos em Fá: I I I I IV IV I I V IV I V
prog=[5,5,5,5,10,10,5,5,0,10,5,0]; walk=[0,4,7,9]; walk2=[10,9,7,4]
b=0
while b*beat<D:
    t=b*beat; bar=(b//4)%12; root=41+prog[bar]%12; mute=PAUSE[0]<=t<PAUSE[1]; k=b%4
    if not mute:
        w=(walk if (b//4)%2==0 else walk2)[k]
        put(music,t,0.5*tone(note(root+w),beat*0.95,d=0.22,kind='sin')); put(music,t,0.12*tone(note(root+w+12),beat*0.5,d=0.08))
        sw=t+beat*0.66                                    # colcheia suingada
        n=int(0.09*SR); put(music,t,0.05*hp(rng.standard_normal(n),6)*env(n,d=0.03))
        if k in (1,3):
            put(music,sw,0.04*hp(rng.standard_normal(n),6)*env(n,d=0.025))
            m=int(0.16*SR); put(music,t,0.10*lp(rng.standard_normal(m),4)*env(m,a=0.02,d=0.06))   # vassourinha no 2 e 4
        if k==0: m=int(.16*SR); put(music,t,0.35*np.sin(2*np.pi*np.cumsum(np.linspace(100,45,m))/SR)*env(m,d=0.06))
        ch=[root+12+4,root+12+10,root+24+2]               # 3ª, 7ª, 9ª
        if k==1: put(music,sw,organ(ch,beat*0.3))
        if k==3 and bar%2==1: put(music,t,organ(ch,beat*0.25)); put(music,sw,organ([c+1 for c in ch],beat*0.2,0.07))
    b+=1
put(music,0.0,brass([65,69,72,77],0.9,0.16)); put(music,0.02,0.5*np.sin(2*np.pi*np.cumsum(np.linspace(120,45,int(.2*SR)))/SR)*env(int(.2*SR),d=0.08))
put(music,PAUSE[0],0.25*tone(55,1.5,d=1.0,kind='sin'))
put(music,D-0.75,brass([65,69,72,75,79],0.7,0.16))
music*=np.minimum(1,(D-np.arange(N)/SR)/0.4)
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

# ---- plateia (sintetizada): palmas, "uuuh", risos ----
crowd=np.zeros(N)
def formant(x,peaks):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); H=sum(g*np.exp(-((f-fc)/bw)**2) for fc,g,bw in peaks); return np.fft.irfft(X*H,len(x))
def saw(f0): return 2*((np.cumsum(f0)/SR)%1)-1
def palmas(t,dur,dens=45,g=1.0):
    n=int(dur*SR); x=np.zeros(n+2000); e=np.sin(np.linspace(0,np.pi,n))**0.5
    for _ in range(int(dens*dur)):
        i=rng.integers(0,n); m=int(rng.uniform(0.006,0.014)*SR); x[i:i+m]+=rng.standard_normal(m)*env(m,a=0.0005,d=0.004)*rng.uniform(0.4,1)*e[i]
    put(crowd,t,g*0.5*formant(x,[(1400,1,700),(2600,0.6,900)]))
def uuh(t,dur,g=1.0,sobe=0.22,base=(120,150,180,220,260,310),nv=14):
    n=int(dur*SR); x=np.zeros(n); u=np.arange(n)/n
    for _ in range(nv):
        f=rng.choice(base)*rng.uniform(0.96,1.04); o=rng.uniform(0,0.15); uu=np.clip((u-o)/(1-o),0,1)
        f0=f*(1+sobe*np.sin(np.pi*uu)**1.5)*(1+0.01*np.sin(2*np.pi*rng.uniform(4,6)*np.arange(n)/SR))
        x+=saw(f0)*np.sin(np.pi*uu)**0.6*rng.uniform(0.5,1)
    x+=0.3*rng.standard_normal(n)*np.sin(np.pi*u)
    put(crowd,t,g*0.05*formant(x,[(320,1,130),(760,0.6,160),(2400,0.12,300)]))
def risos(t,dur,g=1.0,nv=11):
    n=int(dur*SR); x=np.zeros(n); tt=np.arange(n)/SR
    for _ in range(nv):
        f=rng.choice([130,160,200,240,290,340]); rate=rng.uniform(4.5,6.5); st=rng.uniform(0,dur*0.35); ln=rng.uniform(dur*0.4,dur*0.65)
        ph=((tt-st)*rate)%1; pulso=np.exp(-ph/0.3)*((tt>st)&(tt<st+ln)); cai=np.clip(1-(tt-st)/ln,0,1)
        f0=f*(1.0+0.35*cai)*(1+0.12*np.exp(-ph/0.2))
        x+=(saw(f0)+0.4*rng.standard_normal(n))*pulso*cai**0.5*rng.uniform(0.5,1)
    put(crowd,t,g*0.3*formant(x,[(760,1,190),(1250,0.7,220),(2700,0.2,350)]))
def rimshot(t):
    for dt,f in [(0,180),(0.16,140)]:
        m=int(.12*SR); put(sfx,t+dt,0.5*np.sin(2*np.pi*f*np.arange(m)/SR)*env(m,d=0.04)+0.2*rng.standard_normal(m)*env(m,d=0.02))
    m=int(.5*SR); put(sfx,t+0.36,0.25*hp(rng.standard_normal(m),5)*env(m,d=0.15))
palmas(0.0,2.6,dens=60); uuh(0.1,1.2,0.8,sobe=0.5,base=(300,360,420,480),nv=8)      # abertura: palmas + "uhuu"
risos(13.0,1.1,0.7)                                   # "você não precisa de tudo isso"
uuh(16.9,1.3,0.9,sobe=-0.18)                          # "Tony Stark morre" -> "aaah" caindo
rimshot(18.55)                                        # "guarda essa informação"
uuh(33.05,1.2,1.0)                                    # "apresenta o vilão"
palmas(38.45,1.3,dens=30,g=0.7)                       # "Novos Vingadores"
palmas(43.95,1.6,dens=45,g=0.8); uuh(43.95,1.0,0.6,sobe=0.5,base=(300,360,420,480),nv=8)   # "eles voltaram"
uuh(44.6,1.5,1.2,sobe=0.35)                           # "agora, polêmica"
uuh(49.9,1.0,0.9)                                     # "o mesmo ator que fazia o Tony Stark"
uuh(54.9,1.0,1.0)                                     # "virou vilão"
risos(59.75,1.0,0.7)                                  # "né, galera?"
palmas(64.6,0.9,dens=70); palmas(62.0,2.6,dens=18,g=0.5)
# sala: reverberação curta
ir=rng.standard_normal(int(0.22*SR))*np.exp(-np.arange(int(0.22*SR))/SR/0.06); ir[0]=4
L=len(crowd)+len(ir); crowd=np.fft.irfft(np.fft.rfft(crowd,L)*np.fft.rfft(ir,L),L)[:N]; crowd/=max(1e-9,np.abs(crowd).max())
save('crowd.wav',crowd*0.8)
music/=np.abs(music).max(); sfx/=np.abs(sfx).max()
save('music.wav',music*0.8); save('sfx.wav',sfx*0.8)
