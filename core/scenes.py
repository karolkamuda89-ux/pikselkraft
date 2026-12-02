"""Historia "Rakieta" na poczatku strony: sceny sterowane przewijaniem (static/js/story.js).

Dane leza w core/scenes.json. Scena:
  id, title (linie rozdzielone "|"; ^slowo^ = slowo w ogniu, _slowo_ = slowo podkreslone, ~slowo~ = pierscien planety wokol slowa), text, cta (przyciski na koncu), kicker (krotki pasek nad tytulem),
  intro   – animacja wejscia sceny w story.js: "land" = rakieta laduje z gory, "arrive" = wlatuje w kosmos
            wzdluz swojego kierunku (obrot rot) i zawisa, "flyby" = przelatuje przez caly ekran i znika,
  outro   – animacja wyjscia, odpalana ruchem kolka: "launch" = start rakiety, "depart" = odlot w kosmosie,
  bg      – kolor / tlo CSS pod warstwami, shade – ciemny gradient pod napisem (jasne tla),
  stars   – liczba mrugajacych gwiazd dorysowanych na niebie,
  objects – warstwy (grafiki), od najdalszej do najblizszej:
    src     – sciezka w static/ (np. img/sceny/rakieta.webp)
    id      – nazwa warstwy (scenariusz animacji odwoluje sie do niej, np. "dym")
    role    – "rocket" = rakieta z plomieniem i swiecacym okienkiem (aktor historii)
    cover   – true = warstwa na caly ekran (tlo); x/y/w nie sa wtedy uzywane
    x, y    – srodek warstwy w % sceny; w – szerokosc w % sceny; rot – obrot w stopniach
    depth   – glebia 0–1: im wiecej, tym mocniej warstwa przesuwa sie za myszka (paralaksa, tylko komputer)
    blend   – tryb mieszania, np. "screen" (plomien, dym na czarnym tle)
    mask    – "radial" / "fade-bottom" / "fade-top" – miekkie wygaszenie krawedzi
    loop    – ciagla petla: "drift" (dym), "pulse" (swiatla), "float" (powolne unoszenie, np. ksiezyce),
              "hover" (rakieta zawieszona w kosmosie kolysze sie), "walk" (postac idzie w glab sceny)
    offer   – id pakietu z core/pricing.py (np. "landing"): warstwa staje sie przyciskiem z cena i opisem pakietu
    project – slug realizacji z core/portfolio.py (np. "sole"): warstwa (np. flaga) otwiera podglad calego projektu
    filter  – filtr CSS, np. "brightness(.7) saturate(.8)"
    flip    – true = odbicie w poziomie (np. druga kopia dymu, flagi)
    alt     – opis dla czytnikow ekranu (puste = ozdobnik)
    hotspots – punkty na warstwie, po najechaniu pokazuja opis: [{"x": 48, "y": 8, "title": "...", "text": "..."}]
               x, y w % obrazka warstwy (np. czesci rakiety)
    mx, my, mw – opcjonalne x / y / w dla telefonu (ekran < 720 px)
Ustawianie warstw: http://localhost:8000/?edycja=1 (tylko lokalnie, DEBUG=True).
"""
import json
from pathlib import Path

from django.conf import settings

from . import portfolio, pricing, seo_content

SCENES_FILE = Path(__file__).with_name('scenes.json')
NUMBERS = {  # pole: (min, max, domyslnie)
    'x': (-100, 200, 50), 'y': (-100, 200, 50), 'w': (1, 400, 20), 'rot': (-360, 360, 0),
    'depth': (0, 1, 0.3),
}
MOBILE = {'mx': 'x', 'my': 'y', 'mw': 'w'}
CHOICES = {
    'role': ('', 'rocket'),
    'blend': ('', 'screen', 'lighten', 'multiply', 'overlay', 'soft-light'),
    'mask': ('', 'radial', 'fade-bottom', 'fade-top'),
    'loop': ('', 'drift', 'pulse', 'float', 'hover', 'walk'),
}
INTROS = ('', 'land', 'arrive', 'flyby')
OUTROS = ('', 'launch', 'depart')
OFFERS = {o['id']: o for o in pricing.BASE_OPTIONS}
PROJECTS = {p['slug']: p for p in portfolio.PROJECTS}


def _project(slug):
    """Dane flagi: projekt z portfolio + rodzaj, miejsce i 3 zalety (seo_content.CASES) + kadry hero do makiet
    laptopa i telefonu (static/img/realizacje/hero/<slug>-d.webp / -m.webp)."""
    p = PROJECTS.get(slug)
    if not p:
        return None
    case = seo_content.CASES.get(slug, {})
    return {**p, 'kind': case.get('kind', ''), 'place': case.get('place', ''), 'points': case.get('points', [])[:3],
            'hero_d': f'img/realizacje/hero/{slug}-d.webp', 'hero_m': f'img/realizacje/hero/{slug}-m.webp'}


def _num(value, lo, hi, default):
    try:
        return round(min(hi, max(lo, float(value))), 2)
    except (TypeError, ValueError):
        return default


def _text(value, limit):
    return str(value or '').strip()[:limit]


def clean(data):
    """Sprawdza i porzadkuje sceny (np. przyslane z trybu edycji). Zwraca liste scen."""
    scenes = []
    for raw in data:
        objects = []
        for o in raw.get('objects', []):
            src = _text(o.get('src'), 200).lstrip('/')
            if not src or '..' in src:
                continue
            obj = {'src': src, 'id': _text(o.get('id'), 40), 'alt': _text(o.get('alt'), 150),
                   'cover': bool(o.get('cover')), 'flip': bool(o.get('flip')), 'filter': _text(o.get('filter'), 120)}
            for key, (lo, hi, default) in NUMBERS.items():
                obj[key] = _num(o.get(key), lo, hi, default)
            for key, allowed in CHOICES.items():
                obj[key] = o.get(key) if o.get(key) in allowed else ''
            obj['offer'] = o.get('offer') if o.get('offer') in OFFERS else ''
            obj['project'] = o.get('project') if o.get('project') in PROJECTS else ''
            for key, base in MOBILE.items():
                if o.get(key) not in (None, ''):
                    lo, hi, default = NUMBERS[base]
                    obj[key] = _num(o.get(key), lo, hi, default)
            obj['hotspots'] = [
                {'x': _num(h.get('x'), 0, 100, 50), 'y': _num(h.get('y'), 0, 100, 50),
                 'title': _text(h.get('title'), 80), 'text': _text(h.get('text'), 300),
                 'part': _text(h.get('part'), 40), 'rocket': _text(h.get('rocket'), 200),
                 'plus': _text(h.get('plus'), 200)}   # "U mnie": plus stron Pikselkraft
                for h in (o.get('hotspots') or []) if isinstance(h, dict) and h.get('title')
            ][:12]
            objects.append(obj)
        scenes.append({
            'id': _text(raw.get('id'), 40) or f'scena-{len(scenes) + 1}',
            'title': _text(raw.get('title'), 120),
            'title_m': _text(raw.get('title_m'), 120),   # inny podzial na linie na telefon (opcjonalnie)
            'blur_m': _text(raw.get('blur_m'), 200),     # telefon: gotowe rozmyte tlo sceny z kartami (zamiast blur na zywo)
            'text': _text(raw.get('text'), 400),
            'text_m': _text(raw.get('text_m'), 200),   # krotszy tekst na telefon (opcjonalnie)
            'bg': _text(raw.get('bg'), 300) or '#05070d',
            'intro': raw.get('intro') if raw.get('intro') in INTROS else '',
            # 'script' – stara nazwa pola outro (zgodnosc wstecz)
            'outro': next((v for v in (raw.get('outro'), raw.get('script')) if v in OUTROS and v), ''),
            'shade': bool(raw.get('shade')),
            'stars': int(_num(raw.get('stars'), 0, 300, 0)),
            'cta': bool(raw.get('cta')),
            'stay': bool(raw.get('stay')),   # scena nie przechodzi dalej sama (np. planety – ktos czyta opisy pakietow)
            'kicker': _text(raw.get('kicker'), 120),
            'badge': _text(raw.get('badge'), 120),
            'badge_tags': [_text(t, 30) for t in (raw.get('badge_tags') or [])[:10] if _text(t, 30)],   # technologie w pasku (pierwsza wyrozniona)   # wyrozniony pasek pod tekstem (pierwsza scena: WordPress), link do /strony-wordpress/
            'objects': objects,
        })
    return scenes


def _words(line):
    """Linia tytulu -> slowa z wyroznieniem: ^wystrzel^ -> ogien, _dobra_ -> podkreslenie (style w style.css)."""
    out = []
    for w in line.split():
        fx, after = '', ''
        # znak interpunkcyjny za wyroznionym slowem (np. "_pakiet_,") – poza efektem, zeby nie byl podkreslony
        while len(w) > 3 and w[-1] in '.,!?:;' and w[-2] in '^_~':
            after, w = w[-1] + after, w[:-1]
        if len(w) > 2 and w[0] == w[-1] == '^':
            fx, w = 'fire', w[1:-1]
        elif len(w) > 2 and w[0] == w[-1] == '_':
            fx, w = 'underline', w[1:-1]
        elif len(w) > 2 and w[0] == w[-1] == '~':
            fx, w = 'orbit', w[1:-1]
        out.append({'t': w, 'fx': fx, 'after': after})
    return out


def load():
    """Sceny do szablonu: z dopisanymi liniami tytulu."""
    scenes = clean(json.loads(SCENES_FILE.read_text(encoding='utf-8'))['scenes'])
    for s in scenes:
        s['lines'] = [_words(line) for line in s['title'].split('|') if line.strip()]
        # najdluzsza linia (w znakach) – rozmiar tytulu dopasowuje sie, zeby kazda linia zmiescila sie w jednym wierszu
        s['longest'] = max((len(' '.join(w['t'] for w in line)) for line in s['lines']), default=10)
        s['lines_m'] = [_words(line) for line in s['title_m'].split('|') if line.strip()]
        s['longest_m'] = max((len(' '.join(w['t'] for w in line)) for line in s['lines_m']), default=10)
        # na telefonie scena z pakietami / realizacjami pokazuje karty zamiast planet i flag
        for o in s['objects']:
            o['offer_data'] = OFFERS.get(o['offer'])   # cena i opis zawsze z cennika (jedno zrodlo)
            o['project_data'] = _project(o['project'])
            # wersja na telefon obok pliku (np. s1-tlo-m.webp, s1-dym-a-m.webp): tla to wycinek 9:16, ciezkie obiekty
            # (dym, mgla, grunt, wieza) – pomniejszona kopia; 2–3x mniej danych na komorce
            stem, dot, ext = o['src'].rpartition('.')
            mobile = f'{stem}-m.{ext}'
            o['src_m'] = mobile if (Path(settings.STATICFILES_DIRS[0]) / mobile).exists() else ''
        # na telefonie scena z pakietami / realizacjami pokazuje karty zamiast planet i flag
        s['projects'] = [o['project_data'] for o in s['objects'] if o['project_data']]
        s['cards'] = 'offer' if any(o['offer'] for o in s['objects']) else ('projects' if s['projects'] else '')
    return scenes


def save(scenes):
    """Zapisuje sceny do pliku (tryb edycji)."""
    SCENES_FILE.write_text(json.dumps({'scenes': clean(scenes)}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
