"""Arkusz podgladu wynikow: przezroczystosc pokazana na szachownicy. python podglad.py <folder> <wynik.png> [pliki...]"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

folder, out = Path(sys.argv[1]), sys.argv[2]
names = sys.argv[3:] or sorted(p.name for p in folder.iterdir() if p.suffix in ('.png', '.webp'))
cw, ch = 420, 440
cols = 4
rows = (len(names) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cw, rows * ch), '#555')
d = ImageDraw.Draw(sheet)
for k, n in enumerate(names):
    im = Image.open(folder / n).convert('RGBA')
    im.thumbnail((400, 400))
    bg = Image.new('RGBA', im.size)
    bd = ImageDraw.Draw(bg)
    for y in range(0, im.height, 16):
        for x in range(0, im.width, 16):
            bd.rectangle((x, y, x + 15, y + 15), fill=(200, 60, 200) if (x // 16 + y // 16) % 2 else (40, 160, 70))
    bg.alpha_composite(im)
    x, y = (k % cols) * cw + 10, (k // cols) * ch + 10
    sheet.paste(bg.convert('RGB'), (x, y))
    d.text((x, y + im.height + 4), n, fill='white')
sheet.save(out)
print(sheet.size)
