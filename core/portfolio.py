"""Realizacje w portfolio – dane do kart w sekcji "Realizacje" i do okna "Zobacz cały projekt".

Pelne zrzuty stron (komputer + telefon) leza w static/img/realizacje/pelne/ pociete na kawalki;
liste kawalkow z wymiarami trzyma manifest.json (tworzy go scripts/potnij_zrzut.py).
"""
import json
from functools import lru_cache

from django.conf import settings
from django.templatetags.static import static

PROJECTS = [
    {
        'slug': 'sajgon',
        'card': 'Restauracja z zamówieniami online',   # krotki opis na kafelku (telefon, scena z flagami)
        'name': 'Sajgon Andrychów',
        'url': 'https://sajgonandrychow.pl/',
        'summary': 'Restauracja wietnamska: menu edytowane w panelu, konta klientów i zamówienia online z płatnością.',
    },
    {
        'slug': 'szyby',
        'card': 'Odnowiona strona z blogiem i galerią',   # krotki opis na kafelku (telefon, scena z flagami)
        'name': 'Auto Szyby Pleszew',
        'url': 'https://szybypleszew.pl/',
        'summary': 'Przebudowa bardzo starej strony: wersja na telefon, HTTPS, galeria z panelu, blog, opinie Google.',
    },
    {
        'slug': 'sole',
        'card': 'Biuro nieruchomości z ofertami w panelu',   # krotki opis na kafelku (telefon, scena z flagami)
        'name': 'sole.pl',
        'url': 'https://sole.pl/',
        'summary': 'Biuro nieruchomości (Teneryfa / Polska) z panelem do dodawania ofert.',
    },
    {
        'slug': 'chata',
        'card': 'Dom w górach z kalendarzem rezerwacji',   # krotki opis na kafelku (telefon, scena z flagami)
        'name': 'Chata Górska',
        'url': 'https://chatagorska.pl/',
        'summary': 'Dom w górach z jacuzzi i sauną. Strona ma kalendarz wolnych terminów i rezerwację.',
    },
]


@lru_cache
def _manifest():
    path = settings.BASE_DIR / 'static' / 'img' / 'realizacje' / 'pelne' / 'manifest.json'
    return json.loads(path.read_text(encoding='utf-8'))


def preview_data():
    """Dane dla okna podgladu (JS, przez |json_script): adresy kawalkow zrzutow z wymiarami."""
    if settings.DEBUG:
        _manifest.cache_clear()   # lokalnie nowe zrzuty widac bez restartu serwera
    manifest = _manifest()
    data = {}
    for p in PROJECTS:
        views = {}
        for kind in ('desktop', 'mobile'):
            parts = manifest.get(f"{p['slug']}-{kind}", [])
            views[kind] = [{'src': static(f'img/realizacje/pelne/{name}'), 'w': w, 'h': h} for name, w, h in parts]
        data[p['slug']] = {'name': p['name'], 'url': p['url'], 'summary': p['summary'], 'views': views}
    return data
