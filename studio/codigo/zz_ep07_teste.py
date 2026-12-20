import sys
from PIL import Image
import gibilandia_ep07_cenas as c7
import gibilandia_personagens as gp
img = c7.fundo_palco(); c7.lampadas(img, 0)
c7.moto_parada(img); c7.banquinho(img, capacete_em_cima=True)
gp.pessoa(img, c7.X_TITO, c7.CH_PALCO, 0.95, dict(c7.TITO, pose=("baixo","tchau"), aceno=20, olhar=0))
c7.pedestal(img)
gp.pessoa(img, 1560, c7.CH_PALCO, 0.95, dict(c7.TITO_CAPACETE, pose=("baixo","baixo"), olhar=0))
img.convert("RGB").save("../gibilandia/ep07/prints/t-palco.jpg", quality=88)
img = c7.fundo_plateia()
for x,f in ((c7.X_LEILA, dict(c7.LEILA, pose=("cintura","cintura"))), (c7.X_VILMA, c7.VILMA)):
    gp.pessoa(img, x, c7.CH_TRAS, c7.S_TRAS, dict(f, sentado=True))
c7.poltronas_frente(img)
gp.pessoa(img, c7.X_DONA, c7.CH_FRENTE, c7.S_FRENTE, c7.ficha_dona(objeto=c7.caderno(0.5), olhar=1)("fechada"))
for x,f in ((c7.X_LEO, dict(c7.LEO, pose=("segura","acena"))), (c7.X_BIA, dict(c7.BIA, pose=("acena","segura"))), (c7.X_RIC, dict(c7.RICHARD, pose=("cintura","tchau"), aceno=20))):
    gp.pessoa(img, x, c7.CH_FRENTE, c7.S_FRENTE, dict(f, sentado=True))
img.convert("RGB").save("../gibilandia/ep07/prints/t-plateia.jpg", quality=88)
print("ok")
