# Mixa voz + música + efeitos + plateia, só com ganho linear; a voz não é alterada.
# Níveis em dB relativos ao RMS (com gate) da voz. Uso: python3 mix.py voice.wav music.wav sfx.wav crowd.wav out.wav
import numpy as np, wave, sys
MUSICA_DB, EFEITOS_DB, PLATEIA_DB, PICO = -23.0, -12.0, -13.0, 0.4     # "sempre baixinho"
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
    if w.getnchannels()==2: x=x.reshape(-1,2).mean(1)
    return x,w.getframerate()
def grms(x,sr):
    n=int(sr*0.05); fr=x[:len(x)//n*n].reshape(-1,n); r=np.sqrt((fr**2).mean(1)); g=r[r>r.max()*0.03]; return np.sqrt((g**2).mean())
v,sr=rd(sys.argv[1]); L=len(v); rv=grms(v,sr); pk=PICO*np.abs(v).max(); o=v.copy()
for nome,arq,db in [('musica',sys.argv[2],MUSICA_DB),('efeitos',sys.argv[3],EFEITOS_DB),('plateia',sys.argv[4],PLATEIA_DB)]:
    x,_=rd(arq); x=np.pad(x,(0,max(0,L-len(x))))[:L]; x*=10**(db/20)*rv/grms(x,sr); x=np.clip(x,-pk,pk)
    print(f'{nome}: {20*np.log10(grms(x,sr)/rv):+.1f} dB em relação à voz, pico {np.abs(x).max()/np.abs(v).max():.2f}x'); o+=x
o/=max(1,np.abs(o).max()/0.98)
w=wave.open(sys.argv[5],'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((o*32767).astype(np.int16).tobytes())
