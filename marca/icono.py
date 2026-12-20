# Ícono 1024x1024 de la app de TikTok de Techtory HQ: fondo azul noche con brillo, "T" cian con líneas de circuito y "HQ".
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 1024; F = 'C:/Windows/Fonts/'
bg = Image.new('RGB', (S, S), (6, 9, 18)); d = ImageDraw.Draw(bg)
for r in range(700, 0, -4):  # brillo azul suave en el centro
    t = 1 - r / 700; d.ellipse([S/2-r, S/2-80-r, S/2+r, S/2-80+r], fill=(int(6+10*t), int(9+40*t), int(18+80*t)))
bg = bg.filter(ImageFilter.GaussianBlur(30))
grad = Image.new('RGB', (S, S)); g = ImageDraw.Draw(grad)
for y in range(S):  # degradado cian (arriba) a azul (abajo)
    t = y / S; g.line([(0, y), (S, y)], fill=(int(90-60*t), int(235-90*t), 255))
mask = Image.new('L', (S, S), 0); m = ImageDraw.Draw(mask)
m.rectangle([212, 150, 812, 280], fill=255)   # barra de la T
m.rectangle([447, 150, 577, 740], fill=255)   # tronco de la T
for x0, y0, x1, y1, cx, cy in [(150, 215, 212, 215, 150, 215), (812, 215, 874, 215, 874, 215),  # pistas de circuito con nodos
                               (512, 740, 512, 790, 512, 790), (300, 280, 300, 420, 300, 420), (724, 280, 724, 420, 724, 420)]:
    m.line([(x0, y0), (x1, y1)], fill=255, width=22); m.ellipse([cx-30, cy-30, cx+30, cy+30], fill=255); m.ellipse([cx-12, cy-12, cx+12, cy+12], fill=0)
fh = ImageFont.truetype(F + 'ariblk.ttf', 150)
m.text((S/2, 900), 'HQ', font=fh, anchor='mm', fill=255)
halo = mask.filter(ImageFilter.GaussianBlur(28)).point(lambda v: v * 0.6)
bg.paste(Image.new('RGB', (S, S), (60, 200, 255)), (0, 0), halo); bg.paste(grad, (0, 0), mask)
bg.save(sys.argv[1]); assert Image.open(sys.argv[1]).size == (S, S)
