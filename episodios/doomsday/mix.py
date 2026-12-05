# Mixa voz + música + efeitos. Música a 50% do RMS (com gate) da voz (-6 dB); efeitos a 50% com pico limitado a 0,7x o pico da voz.
# Só ganho linear; a voz não é alterada. Uso: python3 mix.py voice.wav music.wav sfx.wav out.wav
import numpy as np, wave, sys
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
    if w.getnchannels()==2: x=x.reshape(-1,2).mean(1)
    return x,w.getframerate()
def grms(x,sr):
    n=int(sr*0.05); fr=x[:len(x)//n*n].reshape(-1,n); r=np.sqrt((fr**2).mean(1)); g=r[r>r.max()*0.03]; return np.sqrt((g**2).mean())
v,sr=rd(sys.argv[1]); m,_=rd(sys.argv[2]); s,_=rd(sys.argv[3]); L=len(v)
fit=lambda x:np.pad(x,(0,max(0,L-len(x))))[:L]; m=fit(m); s=fit(s)
rv=grms(v,sr); m*=0.5*rv/grms(m,sr); s*=0.5*rv/grms(s,sr)
pk=0.7*np.abs(v).max(); s=np.clip(s,-pk,pk)
db=lambda a,b:20*np.log10(a/b)
print(f'voz RMS {rv:.4f} | musica {db(grms(m,sr),rv):+.1f} dB | efeitos {db(grms(s,sr),rv):+.1f} dB | pico efeitos/voz {np.abs(s).max()/np.abs(v).max():.2f}')
o=v+m+s; o/=max(1,np.abs(o).max()/0.98)
w=wave.open(sys.argv[4],'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((o*32767).astype(np.int16).tobytes())
