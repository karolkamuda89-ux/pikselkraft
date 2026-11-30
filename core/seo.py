"""Dane strukturalne (schema.org, JSON-LD) dla Google i czatow AI.

organization() – firma na kazdej stronie (base.html przez context processor): obszar dzialania, pakiety z cenami.
Pozostale (FAQ, okruszki, usluga w miescie) dokladaja podstrony w bloku extra_head.
"""
import json

from django.conf import settings
from django.utils.safestring import mark_safe

from . import pricing, seo_content


def base_url(request):
    return f'{request.scheme}://{request.get_host()}'


def organization(request):
    url = base_url(request)
    area = [{'@type': 'City', 'name': c['name']} for c in seo_content.CITIES]
    area += [{'@type': 'City', 'name': n} for n in seo_content.NEARBY]
    area.append({'@type': 'Country', 'name': 'Polska'})
    offers = []
    for o in pricing.BASE_OPTIONS:
        offer = {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': o['label'], 'description': o['hint']}}
        if o['price']:
            offer.update(price=o['price'], priceCurrency='PLN')
        offers.append(offer)
    data = {
        '@context': 'https://schema.org',
        '@type': 'ProfessionalService',
        '@id': f'{url}/#firma',
        'name': settings.SITE_NAME,
        'description': f'{settings.SITE_TAGLINE} – projekt, kod i wdrożenie. Andrychów, Wadowice, Kęty, Kozy i cała Polska.',
        'url': f'{url}/',
        'telephone': '+48' + settings.SITE_PHONE.replace(' ', ''),
        'email': settings.SITE_EMAIL,
        'founder': {'@type': 'Person', 'name': settings.SITE_OWNER},
        'address': {'@type': 'PostalAddress', 'addressLocality': seo_content.HOME_TOWN,
                    'addressRegion': 'małopolskie', 'addressCountry': 'PL'},
        'areaServed': area,
        'priceRange': f'od {min(o["price"] for o in pricing.BASE_OPTIONS if o["price"])} zł',
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Strony internetowe', 'itemListElement': offers},
    }
    if settings.SITE_FACEBOOK:
        data['sameAs'] = [settings.SITE_FACEBOOK]
    return data


def faq(qas):
    return {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q,
                            'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, *_ in qas]}


def breadcrumbs(request, items):
    """items: [(nazwa, sciezka)] – strona glowna dodawana automatycznie."""
    url = base_url(request)
    trail = [('Strona główna', '/')] + list(items)
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': url + p}
                                for i, (n, p) in enumerate(trail, 1)]}


def city_service(request, city):
    return {'@context': 'https://schema.org', '@type': 'Service',
            'serviceType': 'Tworzenie stron internetowych',
            'name': f'Strony internetowe {city["name"]}',
            'provider': {'@id': f'{base_url(request)}/#firma'},
            'areaServed': {'@type': 'City', 'name': city['name']},
            'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'PLN',
                       'lowPrice': min(o['price'] for o in pricing.BASE_OPTIONS if o['price'])}}


def to_json(*objects):
    """Bezpieczny JSON do <script type="application/ld+json"> (bez mozliwosci zamkniecia znacznika)."""
    blocks = [json.dumps(o, ensure_ascii=False).replace('</', '<\\/') for o in objects]
    return mark_safe(''.join(f'<script type="application/ld+json">{b}</script>' for b in blocks))
