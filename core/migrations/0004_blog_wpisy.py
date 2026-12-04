"""Pierwsze 4 wpisy na blogu (teksty po humanizerze, 2026-12-04). Kolejne wpisy dodajesz w panelu /admin/."""
import datetime

from django.db import migrations

WPISY = [
    {
        'slug': 'ile-kosztuje-strona-internetowa',
        'title': 'Ile kosztuje strona internetowa dla małej firmy w 2026 roku?',
        'description': 'Ile kosztuje strona internetowa dla firmy: ceny kreatora, freelancera i agencji, od czego zależy kwota i jakie są koszty po starcie.',
        'lead': 'To pierwsze pytanie, jakie słyszę od klientów. Samo „to zależy” niczego nie wyjaśnia, więc rozpisuję, od czego zależy cena i ile realnie płaci się za stronę w 2026 roku.',
        'body': """## Ceny: kreator, freelancer, agencja
- Kreator stron (np. Wix): abonament, zwykle kilkadziesiąt złotych miesięcznie. Stronę składasz sam z gotowego szablonu i płacisz, dopóki strona działa.
- Freelancer: zwykle od 800 do kilku tysięcy złotych za stronę. Jedna osoba projektuje, koduje i wdraża.
- Agencja: zwykle od kilku do kilkunastu tysięcy złotych. W okolicy Andrychowa i Wadowic agencje zaczynają najczęściej od około 1500–2500 zł netto za prostą stronę.

## Od czego zależy cena
Najwięcej zmienia liczba podstron. Wizytówka na jednej stronie kosztuje mniej niż strona z osobną podstroną dla każdej usługi.

Liczy się też panel do edycji. Jeśli chcesz sam zmieniać teksty, ceny i zdjęcia, strona potrzebuje panelu, a to więcej pracy niż strona, której nie edytujesz.

Sklep, zamówienia online, płatności albo kalendarz rezerwacji to osobne systemy, więc zwykle wycenia się je indywidualnie.

Na cenę wpływają też teksty i zdjęcia. Gdy masz własne, płacisz mniej. Jeśli trzeba je napisać albo zrobić, dochodzi osobny koszt.

## Koszty po uruchomieniu strony
Po starcie co roku płacisz za domenę (zwykle od kilkudziesięciu do ponad stu złotych rocznie) i za serwer, na którym stoi strona. Strona na WordPressie potrzebuje też regularnych aktualizacji. Zanim podpiszesz umowę, zapytaj wykonawcę wprost, ile to wszystko kosztuje miesięcznie.

## Jak porównywać oferty
Sama kwota niewiele mówi. Zapytaj każdego wykonawcę:
- czy dostajesz panel do edycji i co dokładnie w nim zmienisz,
- czy strona będzie dobrze działać na telefonie,
- co wchodzi w podstawowe SEO,
- kto jest właścicielem domeny i strony po zakończeniu współpracy,
- ile kosztuje utrzymanie i poprawki po starcie,
- czy płacisz z góry, czy po akceptacji projektu.

## Moje ceny
U mnie strona-wizytówka kosztuje od 800 zł, strona firmowa od 1100 zł, a strona z pełnym panelem od 1700 zł. Pierwszą część płacisz dopiero po akceptacji projektu graficznego. Wszystkie pakiety i kalkulator wyceny znajdziesz w [cenniku](/cennik/).""",
    },
    {
        'slug': 'wordpress-czy-strona-od-zera',
        'title': 'WordPress czy strona pisana od zera? Co wybrać dla firmy',
        'description': 'WordPress czy strona pisana od zera (np. w Django)? Porównanie dla małej firmy: panel, szybkość, aktualizacje, koszt i przejęcie strony.',
        'lead': 'Robię strony na oba sposoby, więc mogę je porównać bez namawiania na jeden. Wybór zależy głównie od tego, co chcesz robić na stronie sam.',
        'body': """## Czym się różnią
WordPress to gotowy system z panelem, który zna bardzo dużo osób. Strona pisana od zera (u mnie w Django) to kod przygotowany tylko pod Twoją firmę, z panelem skrojonym pod Twoje treści.

## Kiedy WordPress
- Chcesz sam dodawać nowe podstrony z dowolnym układem, a nie tylko zmieniać istniejące treści.
- Planujesz dużo wpisów na blogu.
- Chcesz sklep z gotowymi integracjami, np. z hurtownią albo Allegro (WooCommerce).
- Zależy Ci, żeby w przyszłości łatwo znaleźć kogoś, kto przejmie stronę.

WordPress, motyw i wtyczki trzeba regularnie aktualizować, bo nieaktualne wtyczki to najczęstsza droga włamań na strony. Ciężkie kreatory typu Elementor mocno spowalniają stronę, dlatego stawiam WordPressa na lekkim motywie i z małą liczbą wtyczek. Więcej o tym piszę na stronie [Strony na WordPressie](/strony-wordpress/).

## Kiedy strona pisana od zera
- Zależy Ci na jak największej szybkości.
- Nie chcesz pilnować aktualizacji wtyczek.
- Potrzebujesz nietypowych funkcji, np. zamówień online z dowozem, rezerwacji albo kalkulatora wyceny.

Panel pozwala tu edytować to, co przewidzieliśmy przy budowie. Samodzielne dodawanie zupełnie nowych podstron wymaga dobudowania dodatkowego modułu.

## A cena?
U mnie pakiety kosztują tyle samo w obu wersjach. Różnica pojawia się przy utrzymaniu (WordPress wymaga aktualizacji) i przy nietypowych funkcjach, które w jednym systemie są gotowe, a w drugim trzeba je dorobić.

## Moja rada
Zwykła strona firmowa, w której sam chcesz dodawać podstrony i wpisy: WordPress. Strona, która ma coś robić (zamówienia, rezerwacje, wyceny) albo ma być maksymalnie szybka: kod pisany od zera. Jeśli nie wiesz, co wybrać, [napisz do mnie](/#kontakt) i opisz, czego potrzebujesz.""",
    },
    {
        'slug': 'ile-trwa-zrobienie-strony',
        'title': 'Ile trwa zrobienie strony internetowej i co przygotować przed startem',
        'description': 'Ile trwa zrobienie strony internetowej, jak wygląda współpraca krok po kroku i co przygotować, żeby strona była gotowa szybciej.',
        'lead': 'Samo kodowanie to zwykle najkrótsza część pracy. Najwięcej czasu zajmuje czekanie na teksty i zdjęcia, więc warto je przygotować przed startem.',
        'body': """## Ile to trwa
U mnie, licząc od otrzymania tekstów i zdjęć:
- strona-wizytówka: 3–7 dni,
- strona firmowa: 7–14 dni,
- strona z pełnym panelem: 14–28 dni,
- sklep albo system zamówień: termin ustalamy po rozmowie.

## Jak wygląda współpraca
1. Krótka rozmowa: czym się zajmujesz, kto jest Twoim klientem, co strona ma robić.
2. Wycena i umowa.
3. Projekt graficzny strony głównej. Akceptujesz go albo nanosisz poprawki.
4. Budowa całej strony i wersji na telefon.
5. Poprawki i Twoja akceptacja.
6. Start strony, podpięcie Google Search Console i wizytówki Google, krótkie szkolenie z panelu.

## Co przygotować
- Logo w dobrej jakości, najlepiej plik SVG albo PNG z przezroczystym tłem.
- Teksty: o firmie, opis usług, dane kontaktowe, godziny otwarcia. Nie muszą być idealne, poprawię je.
- Zdjęcia realizacji, zespołu, miejsca. Własne zdjęcia działają lepiej niż zdjęcia z banków.
- Domenę albo pomysł na nią. Jeśli domena już jest, przygotuj dostęp do konta u rejestratora.
- 2–3 strony, które Ci się podobają, nawet z innej branży. Tak najszybciej pokażesz, jakiego wyglądu szukasz.
- Opinie klientów, jeśli je masz.

## Co najczęściej opóźnia start
Najczęściej czekamy na teksty. Często blokują też dostępy do domeny, które ma „kolega, który robił poprzednią stronę”, więc warto je odzyskać wcześniej.

## Masz mało czasu?
Zacznij od wizytówki. Uruchomisz ją w kilka dni, a później rozbudujesz o kolejne podstrony, galerię albo bloga. Ile to kosztuje, sprawdzisz w [cenniku](/cennik/).""",
    },
    {
        'slug': 'wizytowka-google-i-strona-internetowa',
        'title': 'Wizytówka Google i strona internetowa: jak zdobywać klientów z okolicy',
        'description': 'Jak lokalna firma może być widoczna w Google i Mapach: wizytówka Google, opinie, strona internetowa i podstawy lokalnego SEO.',
        'lead': 'Gdy ktoś wpisuje „mechanik Andrychów” albo „fryzjer Wadowice”, Google pokazuje najpierw mapę z firmami. Żeby się tam znaleźć, potrzebujesz wizytówki Google i dobrej strony.',
        'body': """## Wizytówka Google: od tego zacznij
Wizytówka jest darmowa i często daje więcej telefonów niż sama strona. Zadbaj o:
- właściwą kategorię główną, bo to ona decyduje, na jakie wyszukiwania się pokażesz,
- obszar działania albo adres, godziny otwarcia i numer telefonu,
- zdjęcia, najlepiej własne i aktualne,
- link do strony internetowej,
- regularne wpisy, np. o nowej realizacji albo promocji.

## Opinie klientów
Google chętniej pokazuje firmy z większą liczbą dobrych opinii, a klienci częściej do nich dzwonią. Poproś o opinię każdego zadowolonego klienta. W wizytówce jest przycisk „Poproś o opinię”, który daje gotowy link do wysłania SMS-em albo na Messengerze. Odpowiadaj też na każdą opinię, także na krytyczną.

## Co strona robi dla lokalnego SEO
Wizytówka pokazuje, że firma istnieje. Strona tłumaczy Google i klientowi, czym dokładnie się zajmujesz. Dobra lokalna strona:
- ma w tytułach i nagłówkach usługę i miasto, np. „Wymiana szyb Pleszew”,
- ma osobne podstrony dla głównych usług, a przy większym obszarze także dla miast,
- szybko działa na telefonie, bo większość lokalnych wyszukiwań odbywa się na telefonie,
- ma te same dane (nazwa, adres, telefon) co wizytówka.

## Podepnij Google Search Console
To darmowe narzędzie Google, w którym widzisz, na jakie hasła pokazuje się Twoja strona i ile osób ją klika. Bez niego nie wiesz, czy zmiany na stronie cokolwiek dają.

## Czego się spodziewać
Lokalne SEO działa, ale nie od razu. Nowa strona zwykle potrzebuje kilku tygodni do kilku miesięcy, żeby zacząć pokazywać się wysoko. Uczciwy wykonawca nie zagwarantuje Ci konkretnego miejsca w Google, bo zależy ono też od konkurencji. Może natomiast przygotować wszystko tak, żeby Google dobrze rozumiał Twoją stronę.

Mogę sprawdzić Twoją wizytówkę i stronę i powiedzieć, co poprawić. To usługa „Audyt SEO i wizytówka Google”, opisana w [cenniku](/cennik/).""",
    },
]


def dodaj(apps, schema_editor):
    BlogPost = apps.get_model('core', 'BlogPost')
    data = datetime.date(2026, 12, 4)
    for w in WPISY:
        BlogPost.objects.update_or_create(slug=w['slug'], defaults={**w, 'published': data, 'is_published': True})


def usun(apps, schema_editor):
    apps.get_model('core', 'BlogPost').objects.filter(slug__in=[w['slug'] for w in WPISY]).delete()


class Migration(migrations.Migration):
    dependencies = [('core', '0003_blog')]
    operations = [migrations.RunPython(dodaj, usun)]
