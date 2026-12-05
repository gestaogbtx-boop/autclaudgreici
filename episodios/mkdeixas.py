# Monta deixas.json de um episódio: pops automáticos + whoosh nas trocas + cues extras (<ep>/extra.json) + abertura e encerramento fixos.
import json,sys
ep=sys.argv[1]; r=json.load(open(f'/tmp/pops_{ep}.json')); OUT=r['OUT']
c=[]
for t in r['pops']:
    c.append({'f':'pop','a':[t]})
for a,b,m in r['segs'][1:]:
    c.append({'f':'whoosh','a':[round(a-0.05,2)]})
c+= json.load(open(f'{ep}/extra.json'))
c+= [{'f':'palmas','a':[0.0,2.6],'k':{'dens':60}},{'f':'uuh','a':[0.1,1.2,0.8],'k':{'sobe':0.5,'base':[300,360,420,480],'nv':8}}]
c+= [{'f':'ding','a':[round(OUT+0.75+i*0.12,2),2093]} for i in range(5)]
c+= [{'f':'palmas','a':[round(OUT+2.0,2),2.6],'k':{'dens':18,'g':0.5}},{'f':'palmas','a':[round(OUT+4.55,2),0.9],'k':{'dens':70}}]
json.dump({'pause':[999,999],'cues':c},open(f'{ep}/deixas.json','w'))
print(len(c),'cues')
