"""Skad przyszedl klient, ktory wyslal formularz: czytelny opis do panelu admina i maila.

Ukryte pole "source" wypelnia static/js/main.js (sekcja 5c) w formacie zapytania URL, np.
  ref=www.google.com&landing=/cennik/
  utm_source=google&utm_medium=cpc&utm_term=ile kosztuje strona&gclid=1&landing=/
Zapisujemy tylko domene strony, z ktorej ktos przyszedl, i parametry kampanii, bez pelnych adresow.
Wartosc przychodzi z przegladarki, wiec traktujemy ja jako zwykly tekst (Django i tak ja ekranuje).
"""
from urllib.parse import parse_qs

SEARCH = {'google.': 'Google (wyniki wyszukiwania albo Mapy)', 'bing.': 'Bing', 'duckduckgo.': 'DuckDuckGo',
          'yahoo.': 'Yahoo', 'ecosia.': 'Ecosia'}
SOCIAL = ('facebook.com', 'instagram.com', 'messenger.com', 'fb.me')
AI = ('chatgpt.com', 'openai.com', 'perplexity.ai', 'claude.ai', 'gemini.google.com', 'copilot.microsoft.com')


def describe(raw):
    """Surowa wartosc z formularza -> np. 'Reklama Google, fraza: ile kosztuje strona · pierwsza strona: /'."""
    raw = (raw or '')[:1000]
    if not raw:
        return 'nieznane (wyłączony JavaScript albo stara wersja strony)'
    q = {k: v[0].strip()[:100] for k, v in parse_qs(raw).items() if v and v[0].strip()}
    ref = q.get('ref', '').lower()
    utm_source, medium = q.get('utm_source', '').lower(), q.get('utm_medium', '').lower()
    term = q.get('utm_term', '')

    if 'gclid' in q or 'gbraid' in q or 'wbraid' in q or (utm_source == 'google' and medium in ('cpc', 'ppc', 'paid')):
        text = 'Reklama Google'
        if term:
            text += f', fraza: {term}'
    elif utm_source:
        text = f'Kampania: {utm_source}' + (f' / {medium}' if medium else '') + (f', fraza: {term}' if term else '')
    elif 'fbclid' in q or any(s in ref for s in SOCIAL):
        text = 'Facebook / Instagram'
    elif any(a in ref for a in AI):
        text = f'Czat AI ({ref})'
    elif ref and any(k in ref for k in SEARCH):
        text = next(v for k, v in SEARCH.items() if k in ref)
    elif ref:
        text = f'Link z innej strony: {ref}'
    elif 'internal' in q:
        text = 'nieznane (wcześniejsze kroki bez zgody na cookies)'
    else:
        text = 'Wejście bezpośrednie (wpisany adres, zakładka, link z maila lub SMS-a)'

    landing = q.get('landing', '')
    if landing and landing.startswith('/'):
        text += f' · pierwsza strona: {landing}'
    return text[:300]
