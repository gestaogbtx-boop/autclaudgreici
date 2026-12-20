from PIL import Image
import gibilandia_ep05_cenas as c5, gibilandia_personagens as gp, gibilandia_ep01 as ep
img=Image.new("RGBA",(1200,800),(250,240,214,255))
gp.pessoa(img,320,1250,2.2,dict(c5.ENZO_FERIAS)); gp.pessoa(img,880,1250,2.2,dict(c5.VALENTINA_FERIAS))
ep.acabamento(img).convert("RGB").save("../gibilandia/ep05/prints/00b-celular-abacaxi.png")
