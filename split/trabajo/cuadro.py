"""PNG RGBA 1080x1920 con el cuadro blanco y la frase (2 líneas separadas por '|').
uso: python cuadro.py "linea1|linea2" salida.png"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
FONT = os.path.join(os.path.dirname(__file__), "fonts/Montserrat-ExtraBold.ttf")
BOX = (25, 681, 1047, 905)          # x0,y0,x1,y1 inclusivos
CX, B1, B2, SIZE, GAP, MAXW = 536, 774, 868, 80, 94, 980

def render(texto, salida):
    l1, l2 = [s.strip() for s in texto.split("|")]
    size = SIZE
    while True:
        f = ImageFont.truetype(FONT, size)
        if max(f.getlength(l1), f.getlength(l2)) <= MAXW or size <= 64: break
        size -= 2
    gap = round(GAP*size/SIZE)
    if size == SIZE: b1, b2 = B1, B2
    else:   # recentrar verticalmente con el mismo centro del bloque original (792)
        asc = 58*size/SIZE; c0 = (B1-58+B2)/2
        b1 = round(c0 - (asc+gap)/2 + asc); b2 = b1 + gap
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle(BOX, fill=(255, 255, 255, 255))
    for t, b in ((l1, b1), (l2, b2)):
        d.text((CX, b), t, font=f, fill=(0, 0, 0, 255), anchor="ms")
    im.save(salida)
    return dict(size=size, baselines=[b1, b2], anchos=[round(f.getlength(l1)), round(f.getlength(l2))])

if __name__ == "__main__":
    print(render(sys.argv[1], sys.argv[2]))
