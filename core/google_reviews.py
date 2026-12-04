"""Ocena i opinie z wizytowki Google Pikselkraft (Places API (New)), odswiezane same, z cache.

Jak to dziala:
1. Strona glowna wola get_google_reviews().
2. Jesli opinie sa w cache (pamieci podrecznej), zwracamy je od razu.
3. Jesli nie - pytamy Google o ocene i opinie, odfiltrowujemy slabe i puste, zapisujemy na
   GOOGLE_REVIEWS_CACHE_SECONDS (12 h) i zwracamy. Google jest odpytywane ok. 2 razy na dobe,
   co miesci sie w darmowym miesiecznym limicie Places API.
Bez klucza API / Place ID albo przy bledzie: pusta lista, a sekcja opinii po prostu sie nie pokazuje.

Zdjec autorow celowo nie pokazujemy (inicjal zamiast zdjecia): zdjecie ladowaloby sie z serwera Google,
czyli przegladarka odwiedzajacego laczylaby sie z Google bez zgody na cookies.
Ten sam mechanizm dziala na szybypleszew.pl (core/google_reviews.py).
"""
import json
import logging
import urllib.error
import urllib.parse
import urllib.request

from django.conf import settings
from django.core.cache import cache

logger = logging.getLogger(__name__)

CACHE_KEY = 'google_reviews'
FIELD_MASK = 'rating,userRatingCount,reviews,googleMapsUri'   # placi sie za zakres pol, bierzemy tylko potrzebne
MIN_RATING = 4     # pokazujemy opinie 4- i 5-gwiazdkowe
MAX_REVIEWS = 3


def _empty():
    return {'rating': 0, 'count': 0, 'reviews': [], 'url': settings.GOOGLE_REVIEWS_URL}


def _write_review_url():
    """Link "Wystaw opinie": z Place ID otwiera od razu okno pisania opinii w Google."""
    if settings.GOOGLE_PLACE_ID:
        return 'https://search.google.com/local/writereview?placeid=' + urllib.parse.quote(settings.GOOGLE_PLACE_ID)
    return settings.GOOGLE_REVIEWS_URL


def _fetch():
    """Surowe dane wizytowki z Places API (New). Rzuca wyjatek przy bledzie sieci/HTTP."""
    url = 'https://places.googleapis.com/v1/places/{}?languageCode=pl'.format(urllib.parse.quote(settings.GOOGLE_PLACE_ID))
    request = urllib.request.Request(url, headers={
        'X-Goog-Api-Key': settings.GOOGLE_PLACES_API_KEY,
        'X-Goog-FieldMask': FIELD_MASK,
    })
    with urllib.request.urlopen(request, timeout=5) as response:
        return json.load(response)


def _parse(data):
    """Odpowiedz Google -> prosty slownik dla szablonu."""
    reviews = []
    for item in data.get('reviews', []):
        # Google daje tlumaczenie w 'text', oryginal w 'originalText' - bierzemy, co jest
        text = (item.get('text') or item.get('originalText') or {}).get('text', '').strip()
        rating = item.get('rating', 0)
        if rating < MIN_RATING or not text:   # slabe oceny i same gwiazdki bez tresci pomijamy
            continue
        author = item.get('authorAttribution', {})
        name = author.get('displayName', 'Klient Google')
        reviews.append({
            'author': name, 'initial': (name[:1] or 'K').upper(),
            'author_url': author.get('uri', ''),
            'rating': rating, 'text': text,
            'when': item.get('relativePublishTimeDescription', ''),
        })
    return {
        'rating': data.get('rating', 0),
        'count': data.get('userRatingCount', 0),
        'reviews': reviews[:MAX_REVIEWS],
        'url': data.get('googleMapsUri') or settings.GOOGLE_REVIEWS_URL,
    }


def get_google_reviews():
    """Zwraca slownik: rating, count, reviews, url, write_url, stars_full."""
    if not (settings.GOOGLE_PLACES_API_KEY and settings.GOOGLE_PLACE_ID):
        result = _empty()
    else:
        result = cache.get(CACHE_KEY)
        if result is None:
            try:
                result = _parse(_fetch())
                cache.set(CACHE_KEY, result, settings.GOOGLE_REVIEWS_CACHE_SECONDS)
            except (urllib.error.URLError, TimeoutError, ValueError) as exc:
                logger.warning('Nie udalo sie pobrac opinii Google: %s', exc)
                result = _empty()
                cache.set(CACHE_KEY, result, 10 * 60)   # przy awarii nie pytamy Google przy kazdym wejsciu
    result = dict(result)
    result['write_url'] = _write_review_url()
    result['stars_full'] = int(round(result['rating'] or 0))
    return result
