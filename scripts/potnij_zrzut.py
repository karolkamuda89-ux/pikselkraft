"""Tnie pelny zrzut strony (PNG) na kawalki WebP do podgladu projektu i dopisuje je do manifestu.

Uzycie (z folderu projektu, Pillow wymagany tylko tutaj – strona go nie potrzebuje):
    node scripts/zrzut.mjs https://szybypleszew.pl/ szyby-desktop.png 1280 800 1 0 "" full
    node scripts/zrzut.mjs https://szybypleszew.pl/ szyby-mobile.png 390 844 2 0 mobile full
    python scripts/potnij_zrzut.py szyby-desktop.png szyby desktop
    python scripts/potnij_zrzut.py szyby-mobile.png szyby mobile

Kawalki po max 3000 px wysokosci (WebP ma limit ~16 tys. px, a mniejsze pliki laduja sie szybciej).
"""
import json
import sys
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / 'static' / 'img' / 'realizacje' / 'pelne'
PART_HEIGHT = 3000


def main(src, slug, kind):
    im = Image.open(src).convert('RGB')
    for old in OUT.glob(f'{slug}-{kind}-*.webp'):
        old.unlink()
    parts, y, i = [], 0, 1
    while y < im.height:
        h = min(PART_HEIGHT, im.height - y)
        name = f'{slug}-{kind}-{i}.webp'
        im.crop((0, y, im.width, y + h)).save(OUT / name, 'WEBP', quality=80, method=6)
        parts.append([name, im.width, h])
        y, i = y + h, i + 1
    manifest_path = OUT / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
    manifest[f'{slug}-{kind}'] = parts
    manifest_path.write_text(json.dumps(manifest, indent=1), encoding='utf-8')
    print(f'{slug}-{kind}: {len(parts)} czesci')


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
