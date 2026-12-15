"""Swiateczna promocja (pasek nad menu na kazdej stronie + ramka w /cennik/#promocja).
Pokazuje sie sama do daty UNTIL wlacznie, potem znika bez zmian w kodzie. Nowa promocja = zmiana slownika ponizej."""
import datetime

from django.utils import timezone

PROMO = {
    'until': datetime.date(2026, 12, 14),   # wylaczona 15.12.2026; nowa promocja = data w przyszlosci + tresc ponizej
    'until_label': '31 stycznia',
    'slots': 5,
    'deals': [
        {'label': 'Strona-wizytówka', 'bar': 'na stronę-wizytówkę', 'discount': 15, 'price': 800},
        {'label': 'Strona firmowa', 'bar': 'na stronę firmową', 'discount': 20, 'price': 1100},
    ],
    'gift': 'Rozszerzone SEO, analityka i 45 dni opieki',
    'gift_bar': 'rozszerzone SEO z 45 dniami opieki',
    'gift_points': [
        'analityka: w co klikają odwiedzający, ile czasu spędzają na stronie i gdzie rezygnują',
        'lejek od wejścia na stronę do telefonu albo zapytania, poprawiany na podstawie danych',
        'przez 45 dni cotygodniowy przegląd statystyk w Google i pomoc przy starcie bloga',
    ],
}


def get_promo():
    """Slownik promocji z wyliczonymi cenami albo None, gdy promocja sie skonczyla."""
    if timezone.localdate() > PROMO['until']:
        return None
    deals = [{**d, 'new_price': round(d['price'] * (100 - d['discount']) / 100)} for d in PROMO['deals']]
    return {**PROMO, 'deals': deals}
