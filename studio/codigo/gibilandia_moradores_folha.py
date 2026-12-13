import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import gibilandia_personagens as gp
import gibilandia_ep01 as ep
W,H=1920,1080; CH=900
img=Image.new("RGBA",(W,H),(236,244,250))
d=ImageDraw.Draw(img); d.rectangle([0,CH,W,H],fill=(214,210,200)); d.line([(0,CH),(W,CH)],fill=ep.INK,width=5)
for x,f in ((280,gp.ORLANDO),(740,gp.MARI),(1190,gp.TITO),(1640,gp.CLARA)):
    gp.pessoa(img,x,CH,0.95,dict(f))
img=ep.acabamento(img)
fo=ImageFont.truetype(ep.FONT_B,40); fs=ImageFont.truetype(ep.FONT_B,24)
d=ImageDraw.Draw(img)
for x,n,t in ((280,"SEU ORLANDO","72 · conversa com as rosas"),(740,"MARI","25 · ansiosa, emprego novo"),(1190,"TITO","28 · entregador e comediante"),(1640,"DRA. CLARA","35 · dentista que só sussurra")):
    d.text((x,CH+60),n,font=fo,fill=ep.INK,anchor="mm"); d.text((x,CH+110),t,font=fs,fill=(80,80,90),anchor="mm")
img.convert("RGB").save(sys.argv[1])
