"""Tresci podstron pod SEO: lokalne (miasta w okolicy Andrychowa) i ogolnopolskie (cennik, realizacje, pytania,
strona dla restauracji). Plan i zasady: docs/seo-plan.md.

ZASADA: podstrona miasta musi miec tresc naprawde rozna od innych (lokalne realizacje, typy firm, pytania).
Szablon z podmieniona nazwa miasta Google traktuje jak spam ("doorway pages") – dlatego osobne podstrony maja
tylko 4 miasta, a reszta okolicy jest na jednej stronie "Obszar dzialania".
UWAGA: teksty to propozycja do przeczytania przez Karola (fakty o miastach ogolne, bez liczb, ktorych nie sprawdzilismy).
"""

HOME_TOWN = 'Inwałd'   # miejscowosc Karola (gmina Andrychow) – bez adresu ulicy

CITIES = [
    {
        'slug': 'andrychow', 'name': 'Andrychów', 'loc': 'w Andrychowie', 'gen': 'Andrychowa',
        'title': 'Strony internetowe Andrychów – projekt i wykonanie | Pikselkraft',
        'description': 'Strony internetowe dla firm z Andrychowa i okolic. Mieszkam w Inwałdzie, więc spotkamy się na miejscu. '
                       'Projekt od zera, panel do edycji, ceny od 800 zł.',
        'lead': 'Mieszkam w Inwałdzie, kilka kilometrów od Andrychowa, i robię strony dla firm z miasta i okolicznych wsi. '
                'Możemy spotkać się na miejscu, a projekt pokażę Ci na Twoim telefonie.',
        'sections': [
            ('Strona, którą Andrychów już zna',
             'Dla restauracji Sajgon przy ul. Krakowskiej zrobiłem stronę z menu edytowanym w panelu, zamówieniami online '
             'z dowozem i odbiorem, płatnościami i kontami klientów. Zamówienia trafiają prosto na ekran w kuchni, '
             'a restauracja nie oddaje klientów portalowi pośredniczącemu.'),
            ('Dla jakich firm z Andrychowa',
             'Najczęściej dla firm usługowych, które klienci z okolicy szukają w Google z dopiskiem „Andrychów”: warsztatów, '
             'gabinetów, salonów, firm budowlanych i gastronomii. Strona z jasną ofertą, telefonem pod kciukiem i podpiętą '
             'wizytówką Google ułatwia znalezienie Cię w okolicy.'),
            ('Wszystko u jednej osoby',
             'Projektuję, koduję, wdrażam i, jeśli chcesz, opiekuję się stroną po starcie. Nie ma pośredników ani '
             'podwykonawców: masz jeden numer telefonu do kogoś, kto zna Twoją stronę od środka.'),
        ],
        'faq': [
            ('Czy przyjedziesz na spotkanie w Andrychowie?',
             'Tak. Mieszkam w Inwałdzie, więc spotkanie w Andrychowie albo w okolicznych wsiach (Roczyny, Sułkowice, Rzyki, '
             'Targanice) to dla mnie kilka minut drogi.'),
            ('Ile kosztuje strona internetowa w Andrychowie?',
             'Tyle samo co w całej Polsce. Ceny wszystkich pakietów są w cenniku, a ostateczną kwotę ustalamy po krótkiej rozmowie.',
             'pricing'),
            ('Czy pomożesz z wizytówką Google?',
             'Tak. Przy wdrożeniu pomagam założyć albo uzupełnić wizytówkę Google i podpinam ją do strony.'),
        ],
        'case': 'sajgon',
    },
    {
        'slug': 'wadowice', 'name': 'Wadowice', 'loc': 'w Wadowicach', 'gen': 'Wadowic',
        'title': 'Strony internetowe Wadowice – firmy i noclegi | Pikselkraft',
        'description': 'Strony internetowe dla firm z Wadowic: noclegi z rezerwacją, restauracje z menu i zamówieniami, '
                       'strony firmowe z panelem. Spotkanie na miejscu, ceny od 800 zł.',
        'lead': 'Do Wadowic przyjeżdżają turyści i pielgrzymi z całej Polski i zza granicy. Dla noclegów, restauracji '
                'i firm usługowych strona internetowa to często pierwsze miejsce, w którym gość sprawdza ofertę, zanim zadzwoni.',
        'sections': [
            ('Noclegi i gastronomia',
             'Robię strony z kalendarzem wolnych terminów i rezerwacją (tak działa strona Chaty Górskiej w Beskidzie Małym) '
             'oraz strony restauracji z menu, które zmieniasz sam, i zamówieniami online, jak Sajgon w pobliskim Andrychowie.'),
            ('Gość z zagranicy',
             'Do strony firmowej i strony z pełnym panelem można dodać drugą wersję językową, np. angielską. '
             'Gość z zagranicy znajdzie wtedy ofertę, ceny i kontakt w swoim języku.'),
            ('Firmy usługowe z powiatu',
             'Wadowice to siedziba powiatu i miejsce, gdzie załatwia się sprawy z całej okolicy. Strona firmowa '
             'z osobnym opisem każdej usługi pomaga klientom z Wadowic i okolicznych gmin trafić właśnie do Ciebie.'),
        ],
        'faq': [
            ('Czy zrobisz stronę z rezerwacją noclegów?',
             'Tak. Kalendarz wolnych terminów, formularz rezerwacji i powiadomienia e-mail to projekt indywidualny. '
             'Wyceniam go po krótkiej rozmowie o liczbie pokoi i sposobie rezerwacji.'),
            ('Czy strona może mieć wersję angielską?',
             'Tak. Druga wersja językowa to jedno z narzędzi do wyboru w stronie firmowej i stronie z pełnym panelem.'),
            ('Czy przyjedziesz do Wadowic na spotkanie?',
             'Tak, z Inwałdu to kilkanaście minut. Możemy też porozmawiać przez telefon albo wideo.'),
        ],
        'case': 'chata',
    },
    {
        'slug': 'kety', 'name': 'Kęty', 'loc': 'w Kętach', 'gen': 'Kęt',
        'title': 'Strony internetowe Kęty – firmy i katalogi | Pikselkraft',
        'description': 'Strony internetowe dla firm z Kęt: strony firmowe, katalog produktów w panelu, wersje językowe '
                       'dla klientów z zagranicy. Spotkanie na miejscu, ceny od 1100 zł.',
        'lead': 'Kęty to miasto zakładów produkcyjnych i firm, które współpracują z innymi firmami. Klient z działu zakupów '
                'albo przyszły kontrahent oczekuje konkretów: co robisz, dla kogo, w jakiej skali i jak się z Tobą skontaktować.',
        'sections': [
            ('Strona firmowa dla firm B2B',
             'Przejrzysta oferta, realizacje, certyfikaty do pobrania i formularz zapytania ofertowego. Teksty mówią '
             'konkretnie, co robisz i dla kogo, bo tego szuka klient biznesowy.'),
            ('Katalog produktów w panelu',
             'W stronie z pełnym panelem sam dodajesz produkty albo usługi ze zdjęciami, parametrami i filtrami, ustawiasz '
             'kolejność i statusy. Tak samo biuro nieruchomości sole.pl zarządza swoimi ofertami.'),
            ('Klienci z zagranicy',
             'Jeśli eksportujesz albo współpracujesz z firmami z zagranicy, druga wersja językowa (np. angielska '
             'lub niemiecka) pozwala pokazać ofertę w ich języku.'),
        ],
        'faq': [
            ('Czy zrobisz katalog produktów na stronie?',
             'Tak, w stronie z pełnym panelem. Produkty ze zdjęciami, parametrami i filtrami dodajesz i edytujesz sam.'),
            ('Ile trwa wykonanie strony firmowej?',
             'Zwykle 7–14 dni od otrzymania kompletu materiałów (tekstów, zdjęć, logo). Strona z pełnym panelem zajmuje 14–28 dni.'),
            ('Czy przyjedziesz na spotkanie do Kęt?',
             'Tak, Kęty są blisko Andrychowa. Spotkamy się w firmie, żebym zobaczył, czym się zajmujecie.'),
        ],
        'case': 'sole',
    },
    {
        'slug': 'kozy', 'name': 'Kozy', 'loc': 'w Kozach', 'gen': 'Kóz',
        'title': 'Strony internetowe Kozy – dla fachowców | Pikselkraft',
        'description': 'Strony internetowe dla firm z Kóz: strona-wizytówka od 800 zł w 3–7 dni, strony firmowe z galerią '
                       'realizacji. Spotkanie na miejscu.',
        'lead': 'Kozy to jedna z największych wsi w Polsce, tuż obok Bielska-Białej, i działa tu mnóstwo fachowców i małych firm. '
                'Klienci porównują je z firmami z Bielska, a z dobrą stroną łatwiej wypaść w tym porównaniu.',
        'sections': [
            ('Strona-wizytówka na start',
             'Dla wykonawcy, mechanika czy gabinetu często wystarczy jedna dobra strona: kim jesteś, co robisz, kilka zdjęć, '
             'opinie i kontakt. Na telefonie klient dzwoni albo wyznacza trasę jednym kliknięciem. Czas realizacji: 3–7 dni.'),
            ('Galeria realizacji',
             'Firmy budowlane i wykończeniowe najlepiej sprzedają zdjęcia swojej pracy. W stronie firmowej nowe realizacje '
             'dodajesz sam w panelu, tak jak robi to Auto Szyby Pleszew.'),
            ('Bez umowy na lata',
             'Opieka i hosting po starcie są w abonamencie, z którego możesz zrezygnować na koniec opłaconego okresu. '
             'Domena jest zawsze zarejestrowana na Ciebie.'),
        ],
        'faq': [
            ('Czy wystarczy mi prosta strona?',
             'Często tak. Strona-wizytówka to jedna przewijana strona z ofertą, zdjęciami, opiniami i kontaktem. '
             'Jeśli z czasem będziesz chciał więcej, rozbudujemy ją.'),
            ('Czy strona pomoże mi w Google?',
             'Dobrze zbudowana strona z danymi firmy i podpiętą wizytówką Google ułatwia znalezienie Cię w okolicy. '
             'Nikt uczciwy nie zagwarantuje jednak konkretnego miejsca w wynikach wyszukiwania.'),
            ('Czy przyjedziesz na spotkanie do Kóz?',
             'Tak, dojeżdżam z okolic Andrychowa. Możemy też zacząć od rozmowy telefonicznej.'),
        ],
        'case': 'szyby',
    },
    {
        'slug': 'krakow', 'name': 'Kraków', 'loc': 'w Krakowie', 'gen': 'Krakowa',
        'title': 'Strony internetowe Kraków | Pikselkraft',
        'description': 'Strony dla firm z Krakowa: projekt od zera, panel do edycji, sklepy i zamówienia online. '
                       'Często bywam w Krakowie. Od 800 zł.',
        'lead': 'W Krakowie bywam często, więc z firmami z miasta i okolic mogę spotkać się na miejscu. Robię strony dla małych '
                'firm, którym nie jest potrzebna agencja z kilkuosobowym zespołem, tylko jedna osoba, która zaprojektuje, '
                'zakoduje i wdroży stronę.',
        'sections': [
            ('Mała firma na dużym rynku',
             'W Krakowie o tego samego klienta walczy więcej firm z jednej branży niż w mniejszym mieście. Pomaga strona, '
             'która w kilka sekund pokazuje, czym się wyróżniasz, ma osobny opis każdej usługi i mówi, w której części '
             'miasta albo okolicy pracujesz.'),
            ('Gastronomia, salony i gabinety',
             'Dla restauracji robię strony z menu edytowanym w panelu i zamówieniami online bez prowizji dla portali, '
             'jak dla Sajgonu w Andrychowie. Dla salonów, gabinetów i studiów robię strony z rezerwacją terminów.'),
            ('Bez stawek agencji',
             'Pracuję sam, bez biura i pośredników, dlatego wychodzę taniej niż typowa krakowska agencja. Ceny wszystkich '
             'pakietów są w cenniku, a ostateczną kwotę ustalamy po krótkiej rozmowie.'),
        ],
        'faq': [
            ('Czy spotkasz się ze mną w Krakowie?',
             'Tak. Często bywam w Krakowie, więc spotkanie ustalimy przy okazji. Możemy też zacząć od rozmowy przez telefon '
             'albo wideo.'),
            ('Ile kosztuje strona internetowa w Krakowie?',
             'Tyle samo co w całej Polsce. Ceny pakietów są w cenniku, a ostateczną kwotę ustalamy po krótkiej rozmowie.',
             'pricing'),
            ('Czy zrobisz sklep internetowy dla firmy z Krakowa?',
             'Tak, na WooCommerce albo szyty na miarę, z płatnościami online, dostawami InPost i fakturami. '
             'Sklep wyceniam indywidualnie.'),
        ],
        'case': 'sajgon',
    },
    {
        'slug': 'bielsko-biala', 'name': 'Bielsko-Biała', 'loc': 'w Bielsku-Białej', 'gen': 'Bielska-Białej',
        'title': 'Strony internetowe Bielsko-Biała i Beskidy | Pikselkraft',
        'description': 'Strony internetowe dla firm z Bielska-Białej i okolic: strony firmowe z panelem, sklepy, strony dla '
                       'noclegów w Beskidach. Spotkanie na miejscu, ceny od 800 zł.',
        'lead': 'Bielsko-Biała jest niedaleko Andrychowa, więc z firmami z miasta spotykam się na miejscu. Robię strony dla '
                'firm usługowych i produkcyjnych z Bielska oraz dla obiektów noclegowych w okolicznych Beskidach.',
        'sections': [
            ('Firmy usługowe i produkcyjne',
             'W Bielsku działa wiele firm produkcyjnych, motoryzacyjnych i usługowych, które sprzedają innym firmom. '
             'Strona firmowa z ofertą, realizacjami i formularzem zapytania ofertowego pokazuje konkretnie, co robisz '
             'i dla kogo.'),
            ('Noclegi w Beskidach',
             'Dla domków i pensjonatów w Beskidzie Śląskim i Małym robię strony z kalendarzem wolnych terminów '
             'i rezerwacją, tak jak strona Chaty Górskiej w Beskidzie Małym.'),
            ('Strona, którą aktualizujesz sam',
             'W stronie firmowej i stronie z pełnym panelem sam zmieniasz oferty, ceny i zdjęcia, bez czekania '
             'na informatyka. Panel jest przygotowany pod Twoją stronę, więc jest prosty w obsłudze.'),
        ],
        'faq': [
            ('Czy przyjedziesz na spotkanie do Bielska-Białej?',
             'Tak, Bielsko jest niedaleko Andrychowa. Spotkamy się w firmie albo zaczniemy od rozmowy telefonicznej.'),
            ('Czy zrobisz stronę dla pensjonatu albo domku w górach?',
             'Tak. Kalendarz wolnych terminów, formularz rezerwacji i powiadomienia e-mail wyceniam po krótkiej rozmowie '
             'o liczbie pokoi i sposobie rezerwacji.'),
            ('Ile trwa wykonanie strony?',
             'Strona-wizytówka 3–7 dni, strona firmowa 7–14 dni, strona z pełnym panelem 14–28 dni. Czas liczę '
             'od otrzymania tekstów i zdjęć.'),
        ],
        'case': 'chata',
    },
]
CITY_BY_SLUG = {c['slug']: c for c in CITIES}

# Pozostala okolica – bez osobnych podstron (tylko strona "Obszar dzialania")
NEARBY = ['Oświęcim', 'Kalwaria Zebrzydowska', 'Zator', 'Porąbka', 'Wieprz']
GMINA_ANDRYCHOW = ['Inwałd', 'Roczyny', 'Rzyki', 'Sułkowice', 'Targanice', 'Zagórnik']

# Opisy realizacji (strona /realizacje/) – fakty z projektow; slug jak w core/portfolio.py
CASES = {
    'sajgon': {
        'place': 'Andrychów', 'kind': 'Restauracja z zamówieniami online',
        'points': [
            'menu z cenami i zdjęciami dań, które restauracja zmienia sama w panelu',
            'zamówienia online z dowozem (strefy dostawy z minimalną kwotą) albo odbiorem osobistym',
            'płatności online i konta klientów z historią zamówień',
            'ekran w kuchni: nowe zamówienie z dźwiękiem, akceptacja jednym kliknięciem',
            'godziny przyjmowania zamówień, kody QR na stoliki i ulotki, codzienne kopie zapasowe',
        ],
    },
    'sole': {
        'place': 'Teneryfa / Polska', 'kind': 'Biuro nieruchomości',
        'points': [
            'oferty nieruchomości ze zdjęciami, opisem i ceną, dodawane w panelu',
            'filtry ofert i statusy („dostępne”, „zarezerwowane”, „sprzedane”)',
            'kolejność ofert i zdjęć ustawiana strzałkami w panelu',
            'wersja na telefon i komputer',
        ],
    },
    'szyby': {
        'place': 'Pleszew', 'kind': 'Warsztat samochodowy (szyby)',
        'points': [
            'przebudowa bardzo starej strony od zera',
            'wersja na telefon i bezpieczne połączenie (HTTPS)',
            'galeria realizacji uzupełniana w panelu i blog',
            'opinie klientów z Google na stronie',
        ],
    },
    'chata': {
        'place': 'Beskid Mały', 'kind': 'Dom do wynajęcia w górach',
        'points': [
            'prezentacja domu z jacuzzi i sauną: zdjęcia, udogodnienia, dojazd',
            'kalendarz wolnych terminów',
            'formularz rezerwacji',
        ],
    },
}

# Pytania i odpowiedzi (/pytania/ – takze dane FAQPage dla Google i czatow AI)
FAQ = [
    ('Ile kosztuje strona internetowa?',
     'Zależy od pakietu: od prostej strony-wizytówki po projekty indywidualne (sklep, zamówienia online, płatności). '
     'Ceny „od” wszystkich pakietów są w cenniku, a ostateczną kwotę ustalamy po krótkiej rozmowie.', 'pricing'),
    ('Ile trwa wykonanie strony?',
     'Strona-wizytówka 3–7 dni, strona firmowa 7–14 dni, strona z pełnym panelem 14–28 dni. Czas liczę od otrzymania '
     'kompletu materiałów (tekstów, zdjęć, logo).'),
    ('Kiedy płacę?',
     'W dwóch częściach: pierwszą dopiero po akceptacji pierwszej wersji projektu, drugą przy odbiorze strony.'),
    ('Czy będę mógł sam zmieniać treści na stronie?',
     'Tak, od strony firmowej w górę dostajesz panel do edycji. W stronie firmowej zmieniasz teksty, zdjęcia i galerię, '
     'a w stronie z pełnym panelem treści wszystkich podstron, oferty, wpisy i galerie. Strona-wizytówka jest '
     'bez panelu, ale gdy dobierzesz do niej narzędzie, np. blog albo galerię, dostaje prosty panel do jego obsługi.'),
    ('Czy pomożesz z domeną i hostingiem?',
     'Tak. Mogę utrzymywać stronę na swoim serwerze (Hosting) albo zająć się wszystkim łącznie z domeną i drobnymi '
     'zmianami (Opieka). Ceny obu pakietów są w cenniku. Domena jest zawsze zarejestrowana na Ciebie.', 'pricing'),
    ('Do kogo należy strona po zakończeniu współpracy?',
     'Do Ciebie. Autorskie prawa majątkowe do projektu i kodu przechodzą na Ciebie po zapłacie, a po zakończeniu opieki '
     'dostajesz kopię strony i bazy danych oraz kod do przeniesienia domeny.'),
    ('Czy przebudujesz moją obecną stronę?',
     'Tak. Przenoszę treści i zdjęcia ze starej strony, a nową buduję od zera: szybką, czytelną na telefonie, z panelem i HTTPS. '
     'Domena i adres zostają te same, a cena jest taka jak za nowy pakiet. Tak powstała nowa strona Auto Szyby Pleszew.', 'pricing'),
    ('Czy strona będzie wysoko w Google?',
     'Każdą stronę buduję tak, żeby Google dobrze ją rozumiał: szybkie działanie, wersja na telefon, opisy, dane firmy '
     'i podpięta wizytówka Google. Nikt uczciwy nie zagwarantuje jednak konkretnego miejsca w wynikach wyszukiwania.'),
    ('Czy pracujesz tylko w okolicy Andrychowa?',
     'Nie, pracuję zdalnie w całej Polsce. Z firmami z Andrychowa, Wadowic, Kęt, Kóz i okolic chętnie spotykam się '
     'na miejscu, a z pozostałymi rozmawiamy przez telefon albo wideo. Strona Auto Szyby Pleszew powstała w całości zdalnie.'),
    ('Na czym robisz strony?',
     'Na Django (Python) albo na WordPressie, zależnie od potrzeb. Strona w Django jest bardzo szybka, nie ma wtyczek '
     'do aktualizowania, a panel robię pod konkretną stronę. WordPress ma panel, który zna wiele osób. '
     'Sklepy robię na WooCommerce albo w Django, szyte na miarę.'),
    ('Robisz strony na WordPressie?',
     'Tak, na WordPressie zrobię każdy pakiet, jeśli go znasz albo po prostu wolisz. Używam lekkiego motywu (GeneratePress '
     'albo Kadence) z motywem potomnym, w którym piszę wygląd pod Twoją markę. Elementora, Divi i podobnych kreatorów '
     'nie stosuję, bo mocno spowalniają stronę. Teksty zmieniasz w edytorze bloków, a wpis na blogu dodajesz podobnie '
     'jak post na Facebooku. Wtyczek instaluję niewiele i tylko sprawdzone, a w pakiecie Opieka aktualizuję WordPressa, '
     'motyw i wtyczki.', 'pricing'),
    ('WordPress czy Django, co wybrać?',
     'WordPress sprawdzi się, gdy chcesz znanego panelu, prowadzisz dużo wpisów albo potrzebujesz sklepu z gotowymi '
     'integracjami. Django wybierz, gdy zależy Ci na jak największej szybkości, na stronie bez wtyczek do aktualizowania '
     'albo na nietypowych funkcjach, np. zamówieniach online czy rezerwacjach. Pakiet kosztuje tyle samo w obu wersjach. '
     'Jeśli nie masz zdania, doradzę po krótkiej rozmowie.', 'pricing'),
    ('Czy zrobisz sklep na WooCommerce?',
     'Tak. Sklep na WooCommerce dostaje własny wygląd, a nie gotowy szablon, do tego płatności online, dostawy (np. InPost) '
     'i faktury przez program do fakturowania. Produkty, zamówienia i promocje obsługujesz sam w panelu WordPressa. '
     'Sklep wyceniam indywidualnie, a w pakiecie Opieka dbam o aktualizacje WordPressa i wtyczek.', 'pricing'),
    ('Czy strona będzie bezpieczna?',
     'Tak, i nie płacisz za to dodatkowo. Strony buduję na Django, które ma wbudowaną ochronę przed '
     'najczęstszymi atakami: podszywaniem się pod formularze (CSRF), wstrzykiwaniem kodu do bazy danych (SQL injection), '
     'złośliwymi skryptami (XSS) i osadzaniem strony w cudzej ramce (clickjacking). Strona ma też szyfrowane połączenie HTTPS '
     'i ochronę formularzy przed spamem, a w pakietach Hosting i Opieka codzienne kopie zapasowe. Strony w Django nie mają '
     'wtyczek od różnych autorów, przez które najczęściej włamuje się do stron. Na stronach i w sklepach na WordPressie '
     'używam tylko sprawdzonych wtyczek, a w pakiecie Opieka regularnie je aktualizuję.'),
    ('Czy dostanę umowę?',
     'Tak, każdą współpracę zaczynamy od umowy na piśmie. Wzór umowy możesz przeczytać przed rozmową.'),
]

# Sklep internetowy i zamowienia online (/sklep-internetowy/): sklepy (WooCommerce albo szyte na miare w Django)
# i restauracje z zamowieniami (realna realizacja: Sajgon Andrychow). Dawniej "Strona dla restauracji".
SHOP = {
    'title': 'Sklep internetowy i zamówienia online | Pikselkraft',
    'description': 'Sklep na WooCommerce albo szyty na miarę i zamówienia online dla restauracji: płatności, '
                   'dostawy, faktury, bez prowizji dla portali.',
    'lead': 'Sprzedaż i zamówienia przez własną stronę, a nie przez portal, który pobiera prowizję od każdego zamówienia '
            'i trzyma kontakt do Twoich klientów u siebie. Robię sklepy internetowe i strony restauracji z zamówieniami online.',
    'groups': [
        ('Sklep internetowy',
         'Technologię dobieram do sklepu. WooCommerce (WordPress) sprawdza się, gdy liczy się znany panel i gotowe integracje. '
         'Sklep szyty na miarę w Django, gdy sprzedaż ma nietypowe zasady albo sklep ma działać bez wtyczek.',
         [
             ('Produkty, które dodajesz sam', 'Zdjęcia, warianty (np. rozmiar, kolor), ceny, stany magazynowe i promocje w panelu.'),
             ('Płatności online', 'BLIK, przelewy i karty przez operatora płatności. Pieniądze trafiają bezpośrednio do Ciebie.'),
             ('Dostawy', 'Paczkomaty InPost, kurierzy i odbiór osobisty, z kosztem dostawy liczonym w koszyku.'),
             ('Faktury', 'Faktury przez program do fakturowania (np. Fakturownia), także w KSeF.'),
             ('Konta klientów', 'Historia zamówień, ponowne zamówienie jednym kliknięciem, newsletter za zgodą klienta.'),
             ('Własny wygląd', 'Projekt pod Twoją markę, a nie gotowy szablon, szybki na telefonie.'),
         ]),
        ('Restauracja z zamówieniami online',
         'Tak działa strona restauracji Sajgon w Andrychowie: klienci zamawiają przez stronę restauracji, a nie przez portal.',
         [
             ('Menu, które zmieniasz sam', 'Dania, ceny, zdjęcia i menu sezonowe edytujesz w prostym panelu.'),
             ('Zamówienia z dowozem i odbiorem', 'Strefy dostawy z kosztem i minimalną kwotą, godziny przyjmowania zamówień.'),
             ('Ekran w kuchni', 'Nowe zamówienie z dźwiękiem i powiadomieniem, akceptacja albo odrzucenie jednym kliknięciem.'),
             ('Kody QR', 'Na stoliki i ulotki. Prowadzą prosto do menu i zamawiania.'),
         ]),
    ],
    'faq': [
        ('Czy płacę prowizję od zamówień?',
         'Mnie nie. Płacisz tylko standardową opłatę operatora za płatności online, a zamówienia za gotówkę '
         'przy odbiorze nie mają żadnej prowizji.'),
        ('WooCommerce czy sklep szyty na miarę?',
         'WooCommerce, gdy chcesz znany panel, dużo produktów i gotowe integracje, np. z Allegro albo hurtownią. '
         'Sklep szyty na miarę, gdy sprzedajesz w nietypowy sposób (zamówienia z dowozem, rezerwacje, abonamenty) '
         'albo chcesz sklep bez wtyczek do aktualizowania. Doradzę po krótkiej rozmowie.'),
        ('Ile kosztuje sklep internetowy?',
         'To projekt indywidualny: cena zależy od liczby produktów, płatności, dostaw i integracji. '
         'Wycenię go po krótkiej rozmowie.', 'pricing'),
        ('Czy mogę mieć jednocześnie własną stronę i konto na portalu z jedzeniem?',
         'Tak. Wiele restauracji zostawia portal dla nowych klientów, a stałych zaprasza do zamawiania przez własną stronę.'),
    ],
}


# Strony na WordPressie (/strony-wordpress/): dla klientow, ktorzy szukaja wykonawcy wlasnie na WordPressie.
# Teksty po humanizerze (2026-12-02). Ceny jak w pakietach (core/pricing.py).
WORDPRESS = {
    'title': 'Strony na WordPressie – Andrychów, Wadowice | Pikselkraft',
    'description': 'Strony i sklepy na WordPressie: lekki motyw bez Elementora, prosty panel i blog. '
                   'Andrychów, Wadowice, Kęty i cała Polska. Od 800 zł.',
    'lead': 'Znasz WordPressa albo ktoś Ci go polecił? Zrobię na nim stronę firmową, blog albo sklep na WooCommerce. '
            'Wygląd projektuję od zera pod Twoją firmę, a strona ładuje się szybko, bo stoi na lekkim motywie.',
    'groups': [
        ('Jak buduję strony na WordPressie',
         'Panel jest ten sam co wszędzie. O szybkości i wygodzie decyduje to, jak strona jest zbudowana.',
         [
             ('Lekki motyw', 'GeneratePress albo Kadence z motywem potomnym. Wygląd piszę w kodzie, więc strona nie dźwiga zbędnych skryptów.'),
             ('Bez Elementora i Divi', 'Kreatory stron dokładają dużo kodu i spowalniają stronę, zwłaszcza na telefonie. '
                                       'Treści edytujesz w standardowym edytorze bloków.'),
             ('Gotowe sekcje do wstawiania', 'Przygotowuję bloki w wyglądzie Twojej strony, np. ofertę, opinie czy galerię. '
                                             'Wstawiasz je i zmieniasz tylko tekst i zdjęcia.'),
             ('Blog jak post na Facebooku', 'Tytuł, tekst, zdjęcia i publikujesz. Zdjęcia same się zmniejszają i zapisują w formacie WebP.'),
             ('Mało wtyczek', 'Tylko sprawdzone, np. do formularza, kopii zapasowych i SEO. Każda wtyczka to kolejna rzecz '
                              'do aktualizowania, więc nie dokładam ich na zapas.'),
             ('SEO od startu', 'Tytuły i opisy stron, mapa strony, dane firmy dla Google, podpięcie Search Console i wizytówki Google.'),
         ]),
        ('Sklep na WooCommerce',
         'Gdy chcesz sprzedawać, dokładam do WordPressa WooCommerce.',
         [
             ('Płatności i dostawy', 'BLIK, przelewy i karty, paczkomaty InPost i kurierzy.'),
             ('Faktury', 'Przez program do fakturowania, np. Fakturownię, także w KSeF.'),
             ('Produkty i zamówienia w panelu', 'Dodajesz produkty, warianty i promocje, a zamówienia widzisz w jednym miejscu.'),
         ]),
        ('Po starcie strony',
         'WordPress, motyw i wtyczki trzeba regularnie aktualizować. W pakiecie Opieka robię to za Ciebie.',
         [
             ('Aktualizacje', 'WordPress, motyw i wtyczki, po sprawdzeniu, że nic się nie psuje.'),
             ('Kopie zapasowe', 'Codzienna kopia strony i bazy danych.'),
             ('Drobne zmiany', 'Do 30 minut w miesiącu, np. godziny otwarcia albo ceny.'),
         ]),
    ],
    'faq': [
        ('Ile kosztuje strona na WordPressie?',
         'Tyle samo co strona pisana od zera: wizytówka od 800 zł, strona firmowa od 1100 zł, strona z pełnym panelem '
         'od 1700 zł. Sklep wyceniam indywidualnie.'),
        ('Mam już stronę na WordPressie. Zajmiesz się nią?',
         'Tak. Mogę przejąć opiekę nad stroną albo ją przebudować, jeśli jest wolna albo przestarzała. '
         'Najpierw sprawdzam, co działa, a co trzeba poprawić.'),
        ('Dostanę dostęp administratora?',
         'Tak. Strona jest Twoja, masz pełny dostęp do panelu, a po zakończeniu współpracy dostajesz też kopię plików i bazy danych.'),
        ('WordPress czy Django, co wybrać?',
         'WordPress sprawdzi się, gdy chcesz znanego panelu, prowadzisz dużo wpisów albo potrzebujesz sklepu z gotowymi '
         'integracjami. Django wybierz, gdy zależy Ci na jak największej szybkości, na stronie bez wtyczek do aktualizowania '
         'albo na nietypowych funkcjach, np. zamówieniach online czy rezerwacjach. Pakiet kosztuje tyle samo w obu wersjach. '
         'Jeśli nie masz zdania, doradzę po krótkiej rozmowie.'),
    ],
}


# Cennik (/cennik/): od czego zalezy cena strony i porownanie z rynkiem (haslo "strona internetowa cena", 100-1 tys./mies.)
PRICE_GUIDE = {
    'intro': 'Cena strony zależy głównie od tego, ile ma podstron, czy sam chcesz ją edytować i czy ma coś sprzedawać albo rezerwować.',
    'compare': [
        ('Kreator stron (np. Wix)', 'abonament, zwykle kilkadziesiąt złotych miesięcznie',
         'Robisz stronę sam z gotowego szablonu i płacisz, dopóki strona działa.'),
        ('Freelancer', 'zwykle od 800 do kilku tysięcy złotych',
         'Jedna osoba projektuje i koduje stronę. U mnie od 800 zł, a pierwszą część płacisz po akceptacji projektu.'),
        ('Agencja', 'zwykle od kilku do kilkunastu tysięcy złotych',
         'Pracuje zespół: projektant, programista i opiekun klienta. To dobre przy dużych projektach.'),
    ],
    'factors': [
        ('Liczba podstron', 'Wizytówka na jednej stronie kosztuje mniej niż strona z osobną podstroną dla każdej usługi.'),
        ('Panel do edycji', 'Jeśli chcesz sam zmieniać teksty, ceny i zdjęcia, strona potrzebuje panelu. W pakiecie firmowym '
                            'edytujesz wybrane rzeczy, w pakiecie z pełnym panelem wszystko.'),
        ('Sprzedaż i rezerwacje', 'Sklep, zamówienia online, płatności i kalendarz terminów to osobne systemy, więc wyceniam je indywidualnie.'),
        ('Teksty i zdjęcia', 'Gdy masz własne, płacisz mniej. Teksty mogę napisać za Ciebie za 150–300 zł.'),
        ('Narzędzia', 'Blog, galeria, druga wersja językowa czy opinie z Google to dodatki od 200 zł za narzędzie.'),
        ('Utrzymanie', 'Po starcie płacisz za serwer i domenę. U mnie hosting kosztuje od 30 zł miesięcznie, a opieka z domeną od 80 zł.'),
    ],
}

# Bielsko-Biala: najwiekszy rynek w okolicy (100-1 tys. wyszukiwan/mies.) – dodatkowe sekcje i pytanie o cene
_bielsko = next(c for c in CITIES if c['slug'] == 'bielsko-biala')
_bielsko['sections'] = list(_bielsko['sections']) + [
    ('Bielsko i okolice', 'Pracuję z firmami z Bielska-Białej, Czechowic-Dziedzic, Szczyrku, Wilkowic, Jaworza, Buczkowic i Kóz. '
                          'Bielsko jest około pół godziny od Andrychowa, więc możemy spotkać się na miejscu albo zacząć od rozmowy przez telefon.'),
    ('Sklep albo strona na WordPressie', 'Sklep internetowy robię na WooCommerce albo szyty na miarę. '
                                         'Jeśli znasz WordPressa, zrobię na nim też zwykłą stronę firmową.'),
]
_bielsko['faq'] = [('Ile kosztuje strona internetowa w Bielsku-Białej?',
                    'Tyle samo co w innych miastach: wizytówka od 800 zł, strona firmowa od 1100 zł, strona z pełnym panelem od 1700 zł. '
                    'Sklep i system rezerwacji wyceniam indywidualnie.')] + list(_bielsko['faq'])
