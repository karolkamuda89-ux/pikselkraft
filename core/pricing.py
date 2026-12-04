"""Cennik kalkulatora wyceny – jedno miejsce, z ktorego korzysta strona i formularz.

Kwoty "od" w zlotych. Zmiana tutaj zmienia kalkulator na stronie (trafia do JS przez json_script)
i opis wyceny zapisywany przy wiadomosci z formularza.
None = wycena indywidualna (kalkulator nie pokazuje kwoty).
"""

# Rodzaj strony – klient wybiera jeden.
# Panel do edycji: wizytowka – BEZ panelu (strona w Django, ale panelu nie rozwijamy); firmowa – wybrane rzeczy;
# pelny panel – tresci wszystkich podstron + wlasne typy wpisow (oferty, posty, galerie) w gotowych ukladach;
# NIE obiecujemy tworzenia nowych podstron od zera (to wymagaloby kreatora stron); projekt indywidualny – panel szyty na miare.
# 'panel'      = co klient sam zmienia (karty oferty, ksiezyce w historii),
# 'for'        = dla kogo (jedno zdanie), 'features' = co dokladnie jest w pakiecie (karty w sekcji Oferta),
# 'time'       = typowy czas realizacji.
# 'card'       = krotki opis na kafelku pakietu (telefon, scena z planetami).
# 'wp_short'   = to samo w jednej linijce (karta przy planecie, kafelki w wycenie).
# 'wp'         = wersja na WordPressie (ten sam pakiet i cena "od"; lekki motyw + motyw potomny, bez kreatorow typu Elementor).
# Czasy realizacji ustalone z Karolem (2026-11-21). Narzedzia: bez limitu w kazdym pakiecie (decyzja Karola 2026-11-30).
BASE_OPTIONS = [
    {'id': 'landing', 'card': 'Jedna strona z ofertą i kontaktem', 'label': 'Strona-wizytówka', 'hint': 'Jedna strona: oferta, o firmie, kontakt', 'price': 800,
     'panel': 'Bez panelu do edycji: gotowa strona, która po prostu działa',
     'for': 'Dla firmy, która chce dobrze wyglądać w sieci i być łatwa do znalezienia, np. zakładu usługowego, warsztatu albo gabinetu.',
     'features': [
         'jedna przewijana strona: o firmie, usługi, kilka zdjęć, opinie klientów, kontakt',
         'na telefonie przycisk „Zadzwoń” i dojazd jednym kliknięciem',
         'formularz kontaktowy z ochroną przed spamem',
         'mapa dojazdu, godziny otwarcia, linki do Facebooka i Instagrama',
         'podpięcie wizytówki Google i dane firmy dla wyszukiwarek',
     ],
     'time': '3–7 dni',
     'wp_short': 'Możliwa też wersja na WordPressie, z panelem.',
     'wp': 'Wolisz WordPressa? Mogę zrobić tę stronę na nim. Dostajesz wtedy prosty panel do zmiany tekstów i zdjęć.'},
    {'id': 'firmowa', 'card': 'Kilka podstron, galeria i prosty panel', 'label': 'Strona firmowa', 'hint': 'Kilka podstron, galeria, formularz', 'price': 1100,
     'panel': 'Panel rozszerzony: teksty, zdjęcia i galeria realizacji',
     'for': 'Dla firmy z szerszą ofertą, która chce pokazać usługi, realizacje i zbudować zaufanie przed pierwszym telefonem.',
     'features': [
         'kilka podstron, np. Oferta, Realizacje, O firmie, Kontakt',
         'galeria realizacji, do której sam dodajesz nowe zdjęcia w panelu',
         'osobny opis każdej usługi, dzięki czemu łatwiej znaleźć ją w Google',
         'formularz kontaktowy i szybki kontakt z telefonu',
         'narzędzia do wyboru bez limitu, np. blog, opinie Google, rezerwacje',
     ],
     'time': '7–14 dni',
     'wp_short': 'Panel do wyboru: mój albo WordPress.',
     'wp': 'Panel do wyboru: mój albo WordPress. Na WordPressie stawiam lekki motyw z własnym kodem. '
           'Elementora i podobnych kreatorów nie używam, bo spowalniają stronę.'},
    {'id': 'cms', 'card': 'Sam zmieniasz treść każdej podstrony', 'label': 'Strona z pełnym panelem', 'hint': 'Rozbudowana strona, którą rozwijasz sam', 'price': 1700,
     'panel': 'Pełny panel: treści wszystkich podstron, oferty, wpisy, galerie',
     'for': 'Dla firmy, która często zmienia oferty, cenniki albo teksty i chce robić to sama, bez czekania na informatyka.',
     'features': [
         'edytujesz teksty i zdjęcia na każdej podstronie',
         'własne listy ofert lub produktów ze zdjęciami, cenami i filtrami',
         'kolejność ofert i zdjęć ustawiasz strzałkami w panelu',
         'statusy, np. „dostępne”, „zarezerwowane”, „sprzedane”',
         'narzędzia do wyboru bez limitu, np. druga wersja językowa, blog, rezerwacje',
     ],
     'time': '14–28 dni',
     'wp_short': 'Panel do wyboru: Django albo WordPress.',
     'wp': 'Pełny panel w Django albo WordPress z edytorem bloków. Wybierasz, w czym wolisz pracować, '
           'a jeśli nie wiesz, podpowiem, co pasuje do Twojej strony.'},
    # id zostaje "sklep" (uzywa go tez scena 3 w core/scenes.json)
    {'id': 'sklep', 'card': 'Sklep, zamówienia lub rezerwacje online', 'label': 'Projekt indywidualny', 'hint': 'Sklep (WooCommerce albo szyty na miarę), restauracja z zamówieniami, płatności online, konta klientów', 'price': None,
     'panel': 'Panel szyty na miarę: produkty, zamówienia, płatności, klienci',
     'for': 'Gdy strona ma sprzedawać albo obsługiwać klientów: zamówienia, rezerwacje terminów, płatności, konta.',
     'features': [
         'sklep na WooCommerce (WordPress) z Twoim własnym wyglądem albo szyty na miarę w Django: technologię dobieram do potrzeb',
         'koszyk i zamówienia online z panelem zamówień dla obsługi',
         'płatności online przez operatora płatności (np. BLIK, przelewy, karty)',
         'konta klientów z historią zamówień i resetem hasła',
         'dostawy (np. InPost, kurierzy) i faktury przez program do fakturowania',
         'kalendarz wolnych terminów i rezerwacje',
         'powiadomienia e-mail o nowych zamówieniach i rezerwacjach',
     ],
     'time': 'termin ustalamy po rozmowie',
     'wp_short': 'WooCommerce albo sklep szyty na miarę.',
     'wp': 'WooCommerce, gdy chcesz znany panel i gotowe integracje. Sklep szyty na miarę w Django, gdy sprzedajesz w nietypowy sposób.'},
]

# Ta sama linijka przy kazdym pakiecie (karta pakietu, karta przy planecie, kafelki wyceny): mozna dolozyc narzedzia.
TOOLS_NOTE = 'Możesz dołożyć narzędzia, np. kalendarz rezerwacji, blog albo galerię.'
for _opt in BASE_OPTIONS:
    _opt['tools'] = TOOLS_NOTE

# Narzedzia (dodatki) – klient zaznacza dowolne, w kazdym pakiecie.
# 'price' = kwota doliczana w kalkulatorze (dolna granica); 'price_max' (opcjonalnie) = gorna granica pokazywana jako zakres.
# UWAGA: kwoty dodatkow to propozycja do zatwierdzenia przez Karola.
ADDONS = [
    {'id': 'jezyk', 'label': 'Druga wersja językowa', 'price': 400,
     'info': 'Cała strona np. po angielsku lub niemiecku, z przełącznikiem języka. Tłumaczenia też edytujesz w panelu.'},
    {'id': 'blog', 'label': 'Blog / aktualności', 'price': 300,
     'info': 'Wpisy i aktualności dodajesz sam w panelu: tytuł, tekst, zdjęcia i gotowe. To tak proste jak post na Facebooku i działa też z telefonu.'},
    {'id': 'galeria', 'label': 'Rozbudowana galeria realizacji', 'price': 200,
     'info': 'Galerią zarządzasz w całości sam: w panelu dodajesz, usuwasz i układasz zdjęcia oraz albumy, podobnie jak na Facebooku.'},
    {'id': 'rezerwacje', 'label': 'Formularz rezerwacji / zapisów', 'price': 400,
     'info': 'Klient wybiera termin i wysyła zgłoszenie, a Ty dostajesz e-mail i widzisz wszystkie zgłoszenia w panelu.'},
    {'id': 'opinie', 'label': 'Opinie z Google na stronie', 'price': 200,
     'info': 'Ocena i najlepsze opinie z Twojej wizytówki Google pobierają się na stronę automatycznie, kilka razy na dobę. Nic nie musisz przepisywać.'},
    {'id': 'teksty', 'label': 'Pomoc w napisaniu tekstów', 'price': 150, 'price_max': 300,
     'info': 'Po krótkiej rozmowie piszę za Ciebie teksty na stronę, a Ty je tylko sprawdzasz i akceptujesz.'},
    # dodane 2026-11-30 po porownaniu z konkurencja (kwoty – propozycja do zatwierdzenia)
    {'id': 'kalkulator', 'label': 'Kalkulator wyceny / konfigurator', 'price': 300, 'price_max': 600,
     'info': 'Klient sam liczy orientacyjną cenę albo składa zamówienie z opcji, a wynik przychodzi do Ciebie razem z zapytaniem. Taki jak kalkulator na tej stronie.'},
    {'id': 'chatbot', 'label': 'Asystent AI (chatbot)', 'price': 500,
     'info': 'Odpowiada klientom o każdej porze na pytania o ofertę, ceny i dojazd, na podstawie informacji z Twojej strony. Niewielki koszt zapytań do AI rozliczamy osobno.'},
    {'id': 'integracje', 'label': 'Integracja z innym systemem', 'price': 300, 'price_max': 800,
     'info': 'Połączenie strony z systemem, z którego już korzystasz, np. Booksy, kalendarzem Google, systemem rezerwacji albo programem do faktur.'},
]

# Uslugi dodatkowe – poza pakietami (cennik, pelna oferta pakietu, llms.txt). 'price' None = wycena jak za pakiet.
# UWAGA: kwoty to propozycja do zatwierdzenia przez Karola.
EXTRAS = [
    {'id': 'przebudowa', 'label': 'Przebudowa istniejącej strony', 'price': None, 'price_note': 'cena jak za nowy pakiet',
     'info': 'Masz starą, wolną albo nieczytelną na telefonie stronę? Przenoszę z niej treści i zdjęcia, a stronę buduję od nowa, '
             'z panelem i HTTPS. Domena i adres zostają te same. Tak powstała nowa strona Auto Szyby Pleszew.'},
    {'id': 'seo-start', 'label': 'Audyt SEO i wizytówka Google', 'price': 300,
     'info': 'Jednorazowo: sprawdzam, jak Twoja obecna strona wypada w Google, zakładam albo uzupełniam wizytówkę Google, '
             'podpinam Google Search Console i dostajesz listę konkretnych poprawek. Bez obietnic konkretnych pozycji.'},
    {'id': 'social', 'label': 'Profile w mediach społecznościowych na start', 'price': 200,
     'info': 'Zakładam albo porządkuję profil firmy na Facebooku i Instagramie: zdjęcie, opis, dane kontaktowe i link do strony, '
             'spójnie z wyglądem nowej strony.'},
]

# Zawsze w cenie (lista pod kalkulatorem)
INCLUDED = [
    'indywidualny projekt graficzny',
    'wersja na telefon i komputer',
    'podstawowe SEO',
    'pomoc przy wdrożeniu',
    '30 dni poprawek',
    'bezpieczeństwo w standardzie: HTTPS i ochrona przed typowymi atakami (CSRF, SQL injection, XSS)',
    'szybkie ładowanie: zoptymalizowane zdjęcia i lekki kod',
    'zdjęcia dodawane przez panel same zmniejszają się i zapisują w lekkim formacie WebP',
    'formularz kontaktowy z ochroną przed spamem',
    'polityka prywatności i informacja o plikach cookies',
]


# Po starcie strony: hosting i opieka (abonament). Cena = zl miesiecznie przy danym okresie rozliczenia.
# Hosting: serwer Karola (Hetzner) + codzienne kopie zapasowe (Cloudflare R2) – kopii NIE wylaczamy:
# kosztuja grosze, a bez nich awaria serwera = utrata strony klienta (i wina wykonawcy).
# Opieka: Hosting + domena (zawsze na dane klienta) + drobne zmiany w tresci + szybsza reakcja.
# Opieka: rocznie 960 zl (80/mies.), pol roku 510 zl (85/mies.), miesiecznie 90 zl – ustalone z Karolem (2026-11-21);
# limit zmian i brutto/netto do ustalenia.
CARE_PERIODS = [
    {'id': 'mies', 'label': 'miesięcznie', 'months': 1},
    {'id': 'pol', 'label': 'co pół roku', 'months': 6},
    {'id': 'rok', 'label': 'rocznie', 'months': 12},
]
CARE_PLANS = [
    {'id': 'hosting', 'label': 'Hosting', 'prices': {'mies': 35, 'pol': 32, 'rok': 30},
     'hint': 'Masz już domenę, a ja trzymam stronę na serwerze i pilnuję, żeby działała.',
     'features': [
         'serwer dla Twojej strony i certyfikat SSL (kłódka https)',
         'codzienna kopia zapasowa strony i bazy danych',
         'aktualizacje bezpieczeństwa serwera',
         'pilnowanie, czy strona działa',
     ]},
    {'id': 'opieka', 'label': 'Opieka', 'prices': {'mies': 90, 'pol': 85, 'rok': 80},
     'hint': 'Domena, serwer i drobne zmiany są po mojej stronie, więc nie musisz o niczym pamiętać.',
     'features': [
         'wszystko z pakietu Hosting',
         'domena .pl w cenie, zarejestrowana na Ciebie (odnawiam ją za Ciebie)',
         'drobne zmiany w treści do 30 minut w miesiącu (np. godziny, ceny, zdjęcia)',
         'pierwszeństwo przy zgłoszeniach',
         'przy stronie na WordPressie: aktualizacje WordPressa, motywu i wtyczek',
     ]},
]


def care_table():
    """Plany opieki z cenami dla kazdego okresu (do szablonu): miesiecznie i lacznie za okres."""
    out = []
    for plan in CARE_PLANS:
        prices = [{'period': p['id'], 'monthly': plan['prices'][p['id']],
                   'total': plan['prices'][p['id']] * p['months'], 'months': p['months']} for p in CARE_PERIODS]
        out.append({**plan, 'price_list': prices})
    return out


def pricing_data():
    """Dane do kalkulatora w JS (przekazywane w szablonie przez |json_script)."""
    return {'base': BASE_OPTIONS, 'addons': ADDONS}


def describe(base_id, addon_ids):
    """Czytelny opis wyboru z kalkulatora, np. "Strona firmowa + Blog / aktualności – od 1400 zł".
    Liczony po stronie serwera, wiec klient nie podmieni kwoty. Zwraca '' przy braku wyboru."""
    base = next((b for b in BASE_OPTIONS if b['id'] == base_id), None)
    if not base:
        return ''
    addons = [a for a in ADDONS if a['id'] in addon_ids]
    names = ' + '.join([base['label']] + [a['label'] for a in addons])
    if base['price'] is None:
        return f'{names} – wycena indywidualna'
    total = base['price'] + sum(a['price'] for a in addons)
    return f'{names} – od {total} zł'
