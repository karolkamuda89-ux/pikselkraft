"""Obrobka grafik do historii "Rakieta": grafiki-surowe/ -> static/img/sceny/.
Uzycie: python obrobka.py <folder_surowe> <folder_wynik> [nazwa ...]
Uzycie z Real-ESRGAN: SKALA=4 python obrobka.py <folder_x4> <folder_wynik> – wejscie juz powiekszone 4x,
dalej tylko zmniejszanie do docelowych rozmiarow. Bez SKALA: powiekszanie Lanczos + wyostrzenie.
"""
import os
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

# foldery ustawiane przy uruchomieniu (na dole pliku); import samych funkcji (cut, trim…) niczego nie przetwarza
SRC = OUT = None
ONLY = set()
SCALE = float(os.environ.get('SKALA', '1'))   # ile razy wejscie jest wieksze od surowego pliku z Klinga
REPORT = []
_session = None


def session():
    global _session
    if _session is None:
        from rembg import new_session
        _session = new_session('isnet-general-use')
    return _session


def load(name):
    return Image.open(SRC / f'{name}.png').convert('RGB')


def upscale(im, factor=None, width=None, longest=None):
    if width:
        factor = width / im.width
    if longest:
        factor = longest / max(im.size)
    if factor <= 1:
        # wejscie z Real-ESRGAN jest wieksze niz cel – tylko zmniejszamy (bez wyostrzania)
        return im if factor == 1 else im.resize((round(im.width * factor), round(im.height * factor)), Image.LANCZOS)
    im = im.resize((round(im.width * factor), round(im.height * factor)), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=2))


def cut(im):
    """Wyciecie tla (rembg) + usuniecie jasnej obwodki na krawedziach (dekontaminacja koloru tla)."""
    from rembg import remove
    rgba = remove(im, session=session(), post_process_mask=True)
    return rgba


def defringe(rgba, bg=(255, 255, 255), erode=1):
    a = np.asarray(rgba).astype(np.float32)
    alpha = a[..., 3] / 255.0
    if erode:
        alpha = ndimage.grey_erosion(alpha, size=(erode * 2 + 1, erode * 2 + 1))
    rgb = a[..., :3]
    m = (alpha > 0.02) & (alpha < 0.98)
    bgv = np.array(bg, np.float32)
    rgb[m] = np.clip((rgb[m] - (1 - alpha[m, None]) * bgv) / alpha[m, None], 0, 255)
    out = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def trim(rgba, margin=0.02):
    a = np.asarray(rgba)[..., 3]
    ys, xs = np.where(a > 8)
    pad = round(max(rgba.size) * margin)
    box = (max(0, xs.min() - pad), max(0, ys.min() - pad), min(rgba.width, xs.max() + pad + 1), min(rgba.height, ys.max() + pad + 1))
    return rgba.crop(box)


def inpaint(im, mask, sigma=12):
    """Zamalowanie obszaru maski kolorem otoczenia (znormalizowane rozmycie)."""
    a = np.asarray(im).astype(np.float32)
    keep = (~mask).astype(np.float32)
    out = a.copy()
    w = ndimage.gaussian_filter(keep, sigma)
    for c in range(3):
        v = ndimage.gaussian_filter(a[..., c] * keep, sigma) / np.maximum(w, 1e-4)
        out[..., c] = np.where(mask, v, a[..., c])
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def levels_black(im, black=None, gamma=1.0):
    """Dociagniecie poziomow: wszystko ponizej 'black' -> czysta czern, jasne partie zachowane."""
    a = np.asarray(im).astype(np.float32)
    if black is None:
        black = np.percentile(a.max(axis=2), 55)
    a = np.clip((a - black) / (255 - black), 0, 1) ** gamma * 255
    return Image.fromarray(a.astype(np.uint8)), black


def circle_cut(im, thresh=60, shrink=0.012, target=2000):
    """Wyciecie kuli jako idealnego kola (dopasowanie okregu do krawedzi), bez poswiaty i iskier."""
    a = np.asarray(im).astype(np.float32)
    dist = np.sqrt(((255 - a) ** 2).sum(axis=2))
    lum = a.mean(axis=2)
    sat = a.max(axis=2) - a.min(axis=2)
    # cialo kuli: wyraznie rozne od bialego tla i nie jest jasna, nasycona poswiata
    body = (dist > thresh) & ~((lum > 170) & (sat > 40))
    body = ndimage.binary_opening(body, iterations=3)
    lab, n = ndimage.label(body)
    sizes = ndimage.sum(body, lab, range(1, n + 1))
    body = lab == (np.argmax(sizes) + 1)
    body = ndimage.binary_fill_holes(body)
    edge = body ^ ndimage.binary_erosion(body)
    ys, xs = np.nonzero(edge)
    pts = np.c_[xs, ys].astype(np.float64)
    # RANSAC: okrag, na ktorym lezy najwiecej punktow krawedzi (cien / poswiata / iskry go nie przesuwaja)
    rng = np.random.default_rng(1)
    best, best_in = None, 0
    tol = max(2.0, 0.004 * max(im.size))
    for _ in range(4000):
        p1, p2, p3 = pts[rng.choice(len(pts), 3, replace=False)]
        A = np.array([[p2[0] - p1[0], p2[1] - p1[1]], [p3[0] - p1[0], p3[1] - p1[1]]]) * 2
        if abs(np.linalg.det(A)) < 1e-6:
            continue
        bb = np.array([p2 @ p2 - p1 @ p1, p3 @ p3 - p1 @ p1])
        c = np.linalg.solve(A, bb)
        r0 = np.hypot(*(p1 - c))
        if not (0.15 * min(im.size) < r0 < 0.6 * max(im.size)):
            continue
        inl = np.abs(np.hypot(pts[:, 0] - c[0], pts[:, 1] - c[1]) - r0) < tol
        if inl.sum() > best_in:
            best, best_in = (c, r0, inl), inl.sum()
    c, r0, inl = best
    q = pts[inl]
    A = np.c_[2 * q[:, 0], 2 * q[:, 1], np.ones(len(q))]
    sol = np.linalg.lstsq(A, (q ** 2).sum(axis=1), rcond=None)[0]
    cx, cy = sol[0], sol[1]
    r = math.sqrt(sol[2] + cx ** 2 + cy ** 2) * (1 - shrink)
    s = target / (2 * r)
    big = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if s > 1:
        big = big.filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    cx, cy, r = cx * s, cy * s, r * s
    yy, xx = np.mgrid[0:big.height, 0:big.width]
    d = np.hypot(xx - cx, yy - cy)
    alpha = np.clip((r - d) / 1.5 + 0.5, 0, 1)
    rgba = np.dstack([np.asarray(big), (alpha * 255).astype(np.uint8)])
    out = Image.fromarray(rgba, 'RGBA')
    return out.crop((round(cx - r - 2), round(cy - r - 2), round(cx + r + 2), round(cy + r + 2))), (cx, cy, r)


def save(im, name, what):
    path = OUT / name
    if name.endswith('.webp'):
        im.convert('RGB').save(path, 'WEBP', quality=85, method=6)
    else:
        im.save(path, 'PNG', optimize=True)
    REPORT.append((name, im.size, path.stat().st_size // 1024, what))
    print(f'{name:22} {im.size}  {path.stat().st_size // 1024} KB  {what}', flush=True)


def to_16_9(im):
    w, h = im.size
    if w / h > 16 / 9:
        nw = round(h * 16 / 9); x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = round(w * 9 / 16); y = (h - nh) // 2
    return im.crop((0, y, w, y + nh))


def horizon_row(a, x, y0, y1):
    col = a[y0:y1, max(0, x - 3):x + 4].mean(axis=(1, 2))
    return y0 + int(np.argmax(np.abs(np.diff(ndimage.gaussian_filter1d(col, 2)))))


# ---------------------------------------------------------------- pliki
def rakieta():
    im = upscale(load('rakieta'), longest=2400)
    rgba = defringe(cut(im))
    a = np.asarray(rgba).copy()
    h = a.shape[0]
    # cien na podlodze: plaskie, jasnoszare, polprzezroczyste piksele w dolnych 7% obok podstawy
    rgb = a[..., :3].astype(np.int16)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    lum = rgb.mean(axis=2)
    bottom = np.zeros(a.shape[:2], bool); bottom[int(h * 0.93):] = True
    shadow = bottom & (sat < 18) & (lum > 120) & (a[..., 3] < 250)
    a[shadow, 3] = 0
    save(trim(Image.fromarray(a, 'RGBA')), 'rakieta.png', 'powiekszenie, wyciete tlo, usuniety cien przy podstawie')


def plomien():
    im = load('plomien')
    im = im.crop((0, round(14 * SCALE), im.width, im.height))            # kawalek metalu na gorze
    a = np.asarray(im).astype(np.float32).max(axis=2)
    edge_w = int(im.width * 0.06)
    black = float(np.percentile(np.r_[a[:, :edge_w].ravel(), a[:, -edge_w:].ravel()], 95)) + 3   # tlo z brzegow kadru
    im, black = levels_black(im, black=black)
    im = upscale(im, longest=2400)
    save(im, 'plomien.png', f'przyciete gorne 14 px (surowego), czern od poziomu {black:.0f}')


def s1_tlo():
    im = load('s1-tlo')
    a = np.asarray(im).astype(np.float32)
    yl = horizon_row(a, 60, int(im.height * 0.6), im.height - 20)
    yr = horizon_row(a, im.width - 60, int(im.height * 0.6), im.height - 20)
    ang = math.degrees(math.atan2(yr - yl, im.width - 120))
    im = im.rotate(ang, resample=Image.BICUBIC, expand=False)
    m = math.ceil(abs(math.tan(math.radians(ang))) * im.width / 2) + 4   # przyciecie pustych rogow
    im = to_16_9(im.crop((m, m, im.width - m, im.height - m)))
    save(upscale(im, width=2560), 's1-tlo.webp', f'obrot {ang:+.2f}° (horyzont poziomo), 16:9')


def s1_platforma():
    im = upscale(load('s1-platforma'), longest=2400)
    rgba = defringe(cut(im))
    a = np.asarray(rgba).copy()
    h = a.shape[0]
    rgb = a[..., :3].astype(np.int16)
    warm = (rgb[..., 0] - rgb[..., 2] > 25)
    lum = rgb.mean(axis=2)
    bottom = np.zeros(a.shape[:2], bool); bottom[int(h * 0.94):] = True
    glow = bottom & warm & (lum > 110) & (a[..., 3] < 245)
    a[glow, 3] = 0
    save(trim(Image.fromarray(a, 'RGBA')), 's1-platforma.png', 'wyciete tlo, usunieta pomaranczowa poswiata pod wieza')


def s1_dym():
    im = load('s1-dym')
    a = np.asarray(im).astype(np.float32)
    # pionowe smugi szumu w tle: odejmij profil kolumn liczony z gornej (pustej) czesci
    top = a[: int(im.height * 0.25)]
    prof = np.median(top, axis=0, keepdims=True)
    a = np.clip(a - prof * 0.9, 0, 255)
    im2 = Image.fromarray(a.astype(np.uint8))
    im2, black = levels_black(im2, black=np.percentile(a.max(axis=2)[: int(im.height * 0.35)], 99.5) + 4)
    # maly kwadracik nad dymem (srodek): wyczysc na czarno
    b = np.asarray(im2).copy()
    lum = b.mean(axis=2)
    zone = np.zeros(lum.shape, bool); zone[: int(im.height * 0.55), int(im.width * 0.3): int(im.width * 0.75)] = True
    lab, n = ndimage.label((lum > 30) & zone)
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(ys) < 900 * SCALE ** 2 and ys.max() < im.height * 0.55:
            pd = round(3 * SCALE)
            b[ys.min() - pd: ys.max() + pd + 1, xs.min() - pd: xs.max() + pd + 1] = 0
    save(upscale(Image.fromarray(b), width=2560), 's1-dym.png', f'tlo do czerni (smugi kolumn odjete, czern od {black:.0f}), usuniety kwadracik')


def s2_tlo():
    save(upscale(load('s2-tlo'), width=2560), 's2-tlo.webp', 'konwersja')


def s2_grunt():
    im = upscale(load('s2-grunt'), width=2560)
    a = np.asarray(im).astype(np.float32)
    white = (a.min(axis=2) > 225)
    h, w = white.shape
    # horyzont: pierwszy nie-bialy wiersz w kazdej kolumnie, wygladzony
    hz = np.argmax(~white, axis=0).astype(np.float32)
    hz = ndimage.median_filter(hz, size=61)
    hz = ndimage.gaussian_filter1d(hz, 25)
    cut_y = hz + h * 0.05                                  # odrobine ponizej horyzontu (napisy, kulka)
    yy = np.arange(h)[:, None]
    alpha = np.clip((yy - cut_y[None, :]) / 3.0, 0, 1)
    # przyciemnienie, -25% nasycenia, dol ciemniejszy gradientem
    grey = a.mean(axis=2, keepdims=True)
    a = grey + (a - grey) * 0.75
    a *= 0.82
    grad = np.clip((yy - cut_y.mean()) / (h - cut_y.mean()), 0, 1)[..., None]
    a *= 1 - 0.45 * grad
    out = np.dstack([np.clip(a, 0, 255), alpha * 255]).astype(np.uint8)
    res = Image.fromarray(out, 'RGBA')
    res = res.crop((0, int(cut_y.min()) - 4, w, h))
    save(res, 's2-grunt.png', 'wyciete niebo ponizej horyzontu, -25% nasycenia, przyciemnienie + gradient w dol')


def s3_tlo():
    im = load('s3-tlo')
    hsv = np.asarray(im.convert('HSV')).astype(np.int16)
    hsv[..., 0] = (hsv[..., 0] + round(10 / 360 * 255)) % 256
    im = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')
    save(upscale(im, width=2560), 's3-tlo.webp', 'barwa mgławicy +10° w strone pomaranczu')


def s3_planeta():
    out, _ = circle_cut(load('s3-planeta'), shrink=0.024)
    save(out, 's3-planeta.png', 'wyciete idealne kolo, bez poswiaty')


def ksiezyc(n):
    def run():
        out, _ = circle_cut(load(f's3-ksiezyc-{n}'), shrink=0.018)
        save(out, f's3-ksiezyc-{n}.png', 'wyciete idealne kolo, bez poswiaty/iskier')
    return run


def s4_tlo():
    im = load('s4-tlo')
    a = np.asarray(im).astype(np.float32)
    h, w = a.shape[:2]
    # maly pomaranczowy krazek-odblask w lewej gornej cwiartce (poza sama luna w rogu)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    orange = (r - b > 30) & (r > 60)
    zone = np.zeros((h, w), bool); zone[int(h * 0.05): int(h * 0.4), int(w * 0.08): int(w * 0.35)] = True
    lab, n = ndimage.label(orange & zone)
    mask = np.zeros((h, w), bool)
    for i in range(1, n + 1):
        comp = lab == i
        if 20 * SCALE ** 2 < comp.sum() < 4000 * SCALE ** 2:
            mask |= ndimage.binary_dilation(comp, iterations=round(6 * SCALE))
    found = int(mask.sum() > 0)
    if found:
        im = inpaint(im, mask, sigma=14 * SCALE)
    save(upscale(im, width=2560), 's4-tlo.webp', 'usuniety odblask' if found else 'UWAGA: odblasku nie znaleziono automatycznie')


def flaga():
    im = upscale(load('flaga'), longest=2400)
    rgba = cut(im)
    a = np.asarray(rgba).copy()
    h = a.shape[0]
    rgb = a[..., :3].astype(np.int16)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    bottom = np.zeros(a.shape[:2], bool); bottom[int(h * 0.9):] = True
    # cien na podlodze: szare, polprzezroczyste piksele u dolu (maszt jest waski i ciemniejszy/mosiezny)
    shadow = bottom & (sat < 20) & (a[..., 3] < 235)
    a[shadow, 3] = 0
    rgba = defringe(Image.fromarray(a, 'RGBA'), bg=(150, 150, 150))
    save(trim(rgba), 'flaga.png', 'wyciete szare tlo i cien')


def s5_tlo():
    save(upscale(load('s5-tlo'), width=2560), 's5-tlo.webp', 'konwersja')


def s5_wieza():
    im = upscale(load('s5-wieza'), longest=2400)
    rgba = defringe(cut(im))
    a = np.asarray(rgba).copy()
    h = a.shape[0]
    rgb = a[..., :3].astype(np.int16)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    lum = rgb.mean(axis=2)
    bottom = np.zeros(a.shape[:2], bool); bottom[int(h * 0.9):] = True
    shadow = bottom & (lum > 150) & (a[..., 3] < 240)
    a[shadow, 3] = 0
    save(trim(Image.fromarray(a, 'RGBA')), 's5-wieza.png', 'wyciete tlo i cien')


JOBS = {
    'rakieta': rakieta, 'plomien': plomien, 's1-tlo': s1_tlo, 's1-platforma': s1_platforma, 's1-dym': s1_dym,
    's2-tlo': s2_tlo, 's2-grunt': s2_grunt, 's3-tlo': s3_tlo, 's3-planeta': s3_planeta,
    's3-ksiezyc-1': ksiezyc(1), 's3-ksiezyc-2': ksiezyc(2), 's3-ksiezyc-3': ksiezyc(3),
    's4-tlo': s4_tlo, 'flaga': flaga, 's5-tlo': s5_tlo, 's5-wieza': s5_wieza,
}
if __name__ == '__main__':
    SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
    ONLY = set(sys.argv[3:])
    OUT.mkdir(parents=True, exist_ok=True)
    for name, job in JOBS.items():
        if not ONLY or name in ONLY:
            job()
