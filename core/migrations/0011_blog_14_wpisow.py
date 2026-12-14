"""14 nowych wpisow na blogu (2026-12-14) pod pytania, ktore ludzie wpisuja w Google przed zamowieniem strony.
Teksty po humanizerze. Format kart: "## Tytul | napis / podpis | Plakietka" + "> zapowiedz" (core/blog.py: sections).
card_visual = naglowek na karcie listy bloga w formie pytania z Google. Kolejne wpisy dodajesz w panelu /admin/."""
import datetime

from django.db import migrations

WPISY = [
    {
        'slug': 'jak-zalozyc-strone-internetowa-dla-firmy',
        'title': 'Jak założyć stronę internetową dla firmy? Krok po kroku',
        'card_visual': 'Jak założyć stronę internetową dla firmy?',
        'description': 'Jak założyć stronę internetową dla firmy: cel, domena, hosting, wybór wykonawcy, treści i podpięcie Google. Krok po kroku.',
        'lead': 'Założenie strony to kilka decyzji podjętych w dobrej kolejności. Gdy je poukładasz, strona powstanie szybciej i nie zapłacisz dwa razy za to samo.',
        'body': """## Zacznij od celu strony | 1 / pytanie na start | Cel
> Zanim wybierzesz wykonawcę, odpowiedz, co strona ma robić.
Strona może pokazywać ofertę i telefon, zbierać zapytania o wycenę, przyjmować rezerwacje albo zamówienia. Od tej odpowiedzi zależy cena, czas realizacji i to, czego potrzebujesz od wykonawcy. Zapisz jedno zdanie, np. „chcę, żeby klienci z okolicy dzwonili po wycenę remontu”.

## Domena i hosting | .pl / adres firmy | Domena
> Adres strony i serwer, na którym będzie działać.
Domena to adres, np. twojafirma.pl. Najlepiej krótka, bez polskich znaków i łatwa do podyktowania przez telefon. Hosting to serwer, na którym działa strona. Domena powinna być zarejestrowana na Ciebie, a nie na wykonawcę. Więcej piszę we wpisie [jak wybrać domenę dla firmy](/blog/jak-wybrac-domene-dla-firmy/).

## Wybór wykonawcy | 3 / drogi do strony | Wykonawca
> Kreator, freelancer albo agencja. Każda droga ma inny rachunek.
Kreator jest najtańszy na start, ale stronę składasz sam i płacisz abonament. Freelancer robi stronę pod Twoją firmę za jednorazową kwotę. Agencja ma zespół i wyższe ceny. Porównanie kwot znajdziesz w [poradniku o cenach](/wycena/).

## Treści i zdjęcia | logo / teksty i zdjęcia | Treści
> Najdłużej czeka się zwykle na teksty i zdjęcia.
Przygotuj logo, opis usług, dane kontaktowe, godziny otwarcia i własne zdjęcia. Teksty nie muszą być idealne, dobry wykonawca je poprawi. Pełną listę znajdziesz we wpisie [ile trwa zrobienie strony](/blog/ile-trwa-zrobienie-strony/).

## Start i Google | 2 / narzędzia Google | Start
> Po uruchomieniu trzeba podpiąć stronę do Google.
Po starcie dodaj stronę do Google Search Console i wpisz jej adres w wizytówce Google. Sprawdź też, czy wiadomości z formularza dochodzą na Twoją skrzynkę. Mogę przeprowadzić Cię przez to krok po kroku, [napisz do mnie](/#kontakt).""",
    },
    {
        'slug': 'czy-firma-musi-miec-strone-internetowa',
        'title': 'Czy firma musi mieć stronę internetową w 2026 roku?',
        'card_visual': 'Czy firma musi mieć stronę internetową?',
        'description': 'Czy firmie wystarczy Facebook i wizytówka Google, czy potrzebna jest strona internetowa? Kiedy strona się opłaca, a kiedy można poczekać.',
        'lead': 'Prawo tego nie wymaga, ale klienci coraz częściej sprawdzają firmę w internecie, zanim zadzwonią. Wyjaśniam, kiedy strona się opłaca, a kiedy można jeszcze poczekać.',
        'body': """## Prawo nie wymaga, klienci tak | 0 / obowiązku | Prawo
> Żaden przepis nie każe mieć strony. Decydują klienci.
Firma nie musi mieć strony internetowej. Klient, który szuka usługi, wpisuje ją jednak w Google, porównuje kilka firm i wybiera tę, o której szybko dowie się najwięcej: co robi, ile to kosztuje i jak się skontaktować.

## Kiedy strona się opłaca | 4 / sytuacje | Kiedy warto
> Gdy jedno zlecenie jest warte więcej niż cała strona.
- Jedno zlecenie przynosi kilka tysięcy złotych, np. remont, meble na wymiar, wesele.
- Klienci szukają Twojej usługi w Google, np. „mechanik Kęty”.
- Chcesz przyjmować zamówienia albo rezerwacje bez telefonu.
- Konkurencja w okolicy ma już dobre strony.

## Kiedy można poczekać | 2 / przypadki | Kiedy nie
> Gdy masz pełny grafik z poleceń albo dopiero sprawdzasz pomysł.
Jeśli masz zajęte terminy na miesiące do przodu z samych poleceń, strona nie jest pilna. Podobnie, gdy dopiero testujesz pomysł na biznes. Na start wystarczy wtedy dobrze uzupełniona wizytówka Google.

## Facebook i wizytówka to za mało | FB / to nie strona | Media
> Fanpage i wizytówka pomagają, ale strony nie zastąpią.
Fanpage dociera głównie do osób, które już Cię znają, a wizytówka pokazuje podstawowe dane. Strona odpowiada na pytania klienta i pokazuje się w Google na konkretne usługi. Szerzej piszę o tym we wpisie [strona czy Facebook](/blog/strona-internetowa-czy-facebook/).

## Od czego zacząć | 800 zł / na start | Start
> Najprościej od jednej strony z ofertą i telefonem.
Na początek wystarczy strona-wizytówka: kim jesteś, co robisz, gdzie działasz i jak się skontaktować. U mnie kosztuje od 800 zł, a pierwszą część płacisz po akceptacji projektu. Szczegóły są w [cenniku](/cennik/).""",
    },
    {
        'slug': 'jak-wybrac-domene-dla-firmy',
        'title': 'Jak wybrać domenę dla firmy? Nazwa, końcówka i pułapki',
        'card_visual': 'Jak wybrać domenę dla firmy?',
        'description': 'Jak wybrać dobrą domenę dla firmy: .pl czy .com, nazwa firmy czy usługa i miasto, ile kosztuje domena i na kogo ją zarejestrować.',
        'lead': 'Domenę wybierasz raz na lata, więc warto poświęcić jej kwadrans. Oto zasady, które oszczędzą Ci kłopotów.',
        'body': """## .pl czy .com? | .pl / dla Polski | Końcówka
> Jeśli działasz w Polsce, najprościej wybrać .pl.
Klienci w Polsce najczęściej wpisują i zapamiętują końcówkę .pl. Jeśli planujesz sprzedaż za granicą, rozważ .com albo osobną wersję językową. Końcówki typu .online czy .site bywają tanie na start, ale wyglądają mniej poważnie, a ich odnowienie jest drogie.

## Nazwa firmy czy usługa i miasto? | 2 / podejścia | Nazwa
> Nazwa firmy buduje markę, a usługa z miastem mówi, czym się zajmujesz.
- Nazwa firmy, np. kowalskiremonty.pl: łatwo ją zapamiętać i polecić.
- Usługa i miasto, np. remonty-wadowice.pl: od razu wiadomo, co robisz i gdzie.

Sama domena z miastem nie da wysokiej pozycji w Google, bo liczy się treść strony. Wybierz wersję, którą łatwiej podyktować klientowi przez telefon.

## Zasady dobrej domeny | 4 / zasady | Zasady
> Krótko, bez polskich znaków i bez dziwnych skrótów.
- Bez polskich liter, bo ludzie wpisują je różnie.
- Najlepiej do 15–20 znaków.
- Bez cyfr i myślników, chyba że są częścią nazwy.
- Sprawdź, czy nie myli się z domeną konkurencji.

## Ile kosztuje domena | 50–150 / zł rocznie | Koszt
> Pierwszy rok bywa tani, więc sprawdź cenę odnowienia.
Domena .pl kosztuje zwykle od kilkudziesięciu do ponad stu złotych rocznie. Rejestratorzy często dają promocję na pierwszy rok, a potem cena rośnie. Przed zakupem zobacz, ile kosztuje odnowienie.

## Na kogo zarejestrować | Ty / jesteś właścicielem | Własność
> Domena ma być na Twoją firmę, nawet jeśli kupuje ją wykonawca.
To najważniejsza zasada. Jeśli domena jest zapisana na wykonawcę, przy zmianie współpracy możesz mieć problem z jej odzyskaniem. U mnie domena zawsze jest na klienta. Pomogę ją wybrać i zarejestrować, [napisz do mnie](/#kontakt).""",
    },
    {
        'slug': 'ile-kosztuje-utrzymanie-strony-internetowej',
        'title': 'Ile kosztuje utrzymanie strony internetowej miesięcznie?',
        'card_visual': 'Ile kosztuje utrzymanie strony?',
        'description': 'Ile kosztuje utrzymanie strony internetowej: domena, hosting, aktualizacje, kopie zapasowe i zmiany treści. Kwoty miesięcznie i rocznie.',
        'lead': 'Za zrobienie strony płacisz raz, ale strona kosztuje też po starcie. Rozpisuję, za co płacisz co miesiąc i co roku.',
        'body': """## Domena | 50–150 / zł rocznie | Domena
> Adres strony opłacasz raz w roku.
Domena .pl kosztuje zwykle od kilkudziesięciu do ponad stu złotych rocznie. Uważaj na promocje na pierwszy rok, bo odnowienie bywa droższe.

## Hosting | 100–400 / zł rocznie | Hosting
> Serwer, na którym działa strona.
Dla małej strony firmowej hosting kosztuje zwykle od 100 do 400 zł rocznie. Sklep albo strona z zamówieniami potrzebuje mocniejszego serwera, więc kosztuje więcej.

## Aktualizacje i bezpieczeństwo | WP / wymaga opieki | Aktualizacje
> Strona na WordPressie potrzebuje regularnych aktualizacji.
WordPress, motyw i wtyczki trzeba aktualizować, bo stare wtyczki to najczęstsza droga włamań. Możesz robić to sam albo wykupić opiekę u wykonawcy. Strona pisana od zera ma mniej elementów do aktualizowania.

## Kopie zapasowe i zmiany | kopia / co tydzień | Opieka
> Kopia chroni przed utratą strony, a treści możesz zmieniać sam.
Sprawdź, czy ktoś robi kopie zapasowe strony i jak szybko da się ją przywrócić. Teksty i ceny zmienisz sam, jeśli strona ma panel. Bez panelu każda zmiana to prośba do wykonawcy.

## Ile to razem | od 30 / zł miesięcznie | Razem
> Mała strona to zwykle kilkadziesiąt złotych miesięcznie.
Domena, hosting i podstawowa opieka dla małej strony kosztują zwykle kilkadziesiąt złotych miesięcznie. U mnie hosting zaczyna się od 30 zł, a opieka razem z domeną od 80 zł miesięcznie. Pełne ceny są w [cenniku](/cennik/).""",
    },
    {
        'slug': 'strona-internetowa-czy-facebook',
        'title': 'Strona internetowa czy Facebook? Co lepsze dla firmy',
        'card_visual': 'Strona internetowa czy Facebook?',
        'description': 'Czy firmie wystarczy fanpage na Facebooku, czy lepsza jest strona internetowa? Porównanie zasięgu, widoczności w Google, kontroli i kosztów.',
        'lead': 'Wiele firm zaczyna od fanpage’a, bo jest darmowy. To dobry start, ale fanpage i strona służą do czego innego.',
        'body': """## Do czego służy fanpage | FB / stali klienci | Facebook
> Fanpage dobrze działa na ludzi, którzy już Cię znają.
Na Facebooku pokażesz nowe realizacje, promocje i zmiany godzin otwarcia. Posty widzi jednak głównie część obserwujących, a bez płatnej reklamy rzadko trafiają do nowych osób.

## Do czego służy strona | Google / nowi klienci | Strona
> Strona przyciąga ludzi, którzy szukają usługi w Google.
Ktoś, kto wpisuje „hydraulik Andrychów”, trafia na strony i wizytówki, a posty z fanpage’a pojawiają się tam rzadko. Na stronie ułożysz ofertę po swojemu: cennik, realizacje, formularz, mapa dojazdu.

## Kto ma kontrolę | 100% / Twoje | Kontrola
> Stronę masz na własność, a fanpage zależy od zasad Facebooka.
Facebook może zmienić zasady, ograniczyć zasięgi albo zablokować konto. Strona i domena należą do Ciebie, więc decydujesz, co na nich jest i jak wyglądają.

## Najlepiej razem | FB + / strona | Razem
> Fanpage przyprowadza stałych klientów, strona nowych.
Najlepiej działa połączenie: na fanpage’u link do strony, a na stronie najnowsze posty albo przycisk do Facebooka. Posty pokazują, że firma działa, a strona zamienia odwiedzających w zapytania.

## Ile to kosztuje | 0 zł / fanpage | Koszt
> Fanpage jest darmowy, strona to jednorazowy koszt plus utrzymanie.
Fanpage nic nie kosztuje poza Twoim czasem. Prosta strona to u mnie od 800 zł plus kilkadziesiąt złotych miesięcznie na utrzymanie. Więcej o kosztach znajdziesz we wpisie [ile kosztuje utrzymanie strony](/blog/ile-kosztuje-utrzymanie-strony-internetowej/).""",
    },
    {
        'slug': 'dlaczego-strony-nie-ma-w-google',
        'title': 'Dlaczego mojej strony nie ma w Google? Najczęstsze przyczyny',
        'card_visual': 'Dlaczego mojej strony nie ma w Google?',
        'description': 'Strona nie wyświetla się w Google? Sprawdź najczęstsze przyczyny: brak indeksowania, blokada noindex, nowa domena, słaba treść i jak to naprawić.',
        'lead': 'Strona działa, ale w Google jej nie widać. Zwykle przyczyna jest prosta i da się ją sprawdzić w kilka minut.',
        'body': """## Strona jest za nowa | 2–4 / tygodnie | Czas
> Nowa strona potrzebuje czasu, zanim Google ją odwiedzi i oceni.
Google musi stronę znaleźć, odwiedzić i dodać do indeksu. Przy nowej domenie trwa to zwykle od kilku dni do kilku tygodni, a na wyższe pozycje czeka się dłużej. Wpisz w Google `site:twojastrona.pl`. Jeśli pojawią się wyniki, strona jest w indeksie, tylko jeszcze nisko.

## Nikt nie zgłosił strony | GSC / Search Console | Zgłoszenie
> Search Console pokazuje, czy Google w ogóle zna Twoją stronę.
Dodaj stronę do Google Search Console, zgłoś mapę witryny (sitemap.xml) i poproś o zindeksowanie strony głównej. To darmowe narzędzie Google, w którym zobaczysz też, na jakie hasła się pokazujesz.

## Strona jest zablokowana | noindex / blokada | Blokada
> Czasem strona sama prosi Google, żeby jej nie pokazywał.
Podczas budowy strony włącza się czasem blokadę dla wyszukiwarek, a po starcie ktoś zapomina ją wyłączyć. W WordPressie to opcja „Proś wyszukiwarki o nieindeksowanie witryny”. Search Console pokaże taki problem w raporcie stron.

## Za mało treści | 1 / zdanie to za mało | Treść
> Google pokazuje strony, które odpowiadają na pytanie szukającego.
Strona z jednym zdaniem i telefonem rzadko pojawia się wysoko. Opisz usługi, dodaj miasto, w którym działasz, realizacje i odpowiedzi na częste pytania. Każda główna usługa może mieć osobną podstronę.

## Konkurencja jest mocniejsza | ? / miejsce w Google | Konkurencja
> Czasem strona jest w Google, tylko na dalszej stronie wyników.
Firmy z dłuższą historią, większą liczbą opinii i linków są zwykle wyżej. Nikt uczciwy nie zagwarantuje Ci konkretnego miejsca. Mogę sprawdzić Twoją stronę i powiedzieć, co poprawić, to usługa „Audyt SEO i wizytówka Google” z [cennika](/cennik/).""",
    },
    {
        'slug': 'jak-byc-wyzej-w-google-za-darmo',
        'title': 'Jak być wyżej w Google za darmo? 6 rzeczy dla lokalnej firmy',
        'card_visual': 'Jak być wyżej w Google za darmo?',
        'description': 'Jak poprawić pozycję strony w Google bez płacenia za reklamy: wizytówka, opinie, treść, szybkość, katalogi i Search Console.',
        'lead': 'Pozycję w Google możesz poprawić bez wydawania pieniędzy na reklamy. Potrzebujesz trochę systematyczności i cierpliwości.',
        'body': """## Uzupełnij wizytówkę Google | Mapy / Google | Wizytówka
> Lokalni klienci często widzą najpierw mapę z firmami.
Wybierz właściwą kategorię główną, dodaj godziny otwarcia, zdjęcia, opis i link do strony. Raz w tygodniu dodaj wpis, np. o nowej realizacji. Więcej piszę we wpisie [jak zdobywać klientów z okolicy](/blog/wizytowka-google-i-strona-internetowa/).

## Zbieraj opinie | ★★★★★ / opinie | Opinie
> Każda nowa opinia pomaga w Mapach i przekonuje klientów.
Po każdym zleceniu wyślij klientowi link do wystawienia opinii (jest w wizytówce, przycisk „Poproś o opinię”). Odpowiadaj na wszystkie opinie, także na krytyczne.

## Opisz usługi z miastem | usługa / + miasto | Treść
> Google musi wiedzieć, co robisz i gdzie.
W tytułach i nagłówkach pisz usługę i miejscowość, np. „Montaż okien Kęty”. Ważniejsze usługi mogą mieć osobne podstrony. Pisz tak, jak mówią klienci, a nie branżowym żargonem.

## Wpisy w katalogach firm | NAP / te same dane | Katalogi
> Te same dane firmy w kilku miejscach potwierdzają, że istniejesz.
Dodaj firmę do Panoramy Firm, PKT.pl, Oferteo czy aleo. Nazwa, adres i telefon muszą być wszędzie identyczne jak na stronie i w wizytówce. Link do strony z takiego katalogu też pomaga.

## Szybka strona na telefonie | 2,5 s / do treści | Szybkość
> Większość lokalnych wyszukiwań to telefony, więc strona musi się szybko ładować.
Sprawdź stronę w PageSpeed Insights. Duże zdjęcia zmniejsz i zapisz w formacie WebP. Szczegóły znajdziesz we wpisie [jak sprawdzić szybkość strony](/blog/jak-sprawdzic-szybkosc-strony/).

## Sprawdzaj wyniki | GSC / co miesiąc | Pomiar
> Bez pomiaru nie wiesz, czy zmiany coś dają.
W Google Search Console zobaczysz, na jakie hasła się pokazujesz i na której pozycji. Raz w miesiącu sprawdź, które frazy rosną. Jeśli wolisz, żeby ktoś zrobił to za Ciebie, [napisz do mnie](/#kontakt).""",
    },
    {
        'slug': 'co-powinna-zawierac-strona-firmowa',
        'title': 'Co powinna zawierać strona internetowa firmy? Lista elementów',
        'card_visual': 'Co powinna zawierać strona firmy?',
        'description': 'Co musi być na stronie internetowej firmy: oferta, ceny, realizacje, opinie, kontakt i dane firmy. Lista elementów, które przekonują klientów.',
        'lead': 'Klient na Twojej stronie szuka odpowiedzi na kilka prostych pytań. Jeśli ich nie znajdzie w kilka sekund, wraca do Google.',
        'body': """## Co robisz i gdzie | 5 s / na pierwsze wrażenie | Oferta
> Na pierwszym ekranie klient musi zobaczyć, czym się zajmujesz.
Nagłówek w stylu „Remonty łazienek w Wadowicach i okolicy” mówi więcej niż „Witamy na naszej stronie”. Obok niego daj przycisk kontaktu albo numer telefonu.

## Ceny albo widełki | od / ile kosztuje | Ceny
> Ludzie chętniej piszą do firmy, która pokazuje choćby orientacyjną cenę.
Jeśli nie możesz podać stałej ceny, pokaż „od” albo przykład z ostatniego zlecenia. Brak jakiejkolwiek kwoty sprawia, że część klientów nawet nie zapyta.

## Realizacje i opinie | foto / przed i po | Dowody
> Zdjęcia prawdziwych prac przekonują bardziej niż opisy.
Pokaż kilka realizacji z krótkim opisem: co było do zrobienia i jaki jest efekt. Dodaj opinie klientów, najlepiej pobierane z Google, żeby było widać, że są prawdziwe.

## Łatwy kontakt | 1 / kliknięcie do telefonu | Kontakt
> Telefon, formularz i mapa dojazdu w zasięgu jednego kliknięcia.
Numer telefonu powinien dać się kliknąć na komórce. Formularz krótki: imię, telefon albo e-mail i jedno pole na wiadomość. Dodaj godziny otwarcia i obszar, na którym działasz.

## Dane firmy i prywatność | NIP / dane firmy | Formalności
> Pełne dane firmy budują zaufanie, a polityka prywatności jest potrzebna przy formularzu.
Podaj nazwę firmy, adres albo obszar działania i NIP. Jeśli zbierasz dane przez formularz, potrzebujesz polityki prywatności. Więcej piszę we wpisie [polityka prywatności i cookies na stronie](/blog/polityka-prywatnosci-i-cookies-na-stronie/).""",
    },
    {
        'slug': 'jak-napisac-teksty-na-strone-internetowa',
        'title': 'Jak napisać teksty na stronę internetową firmy?',
        'card_visual': 'Jak napisać teksty na stronę?',
        'description': 'Jak napisać teksty na stronę firmową, które czytają klienci i rozumie Google: nagłówki, opis usług, język klienta i wezwanie do kontaktu.',
        'lead': 'Teksty to część strony, którą większość firm odkłada na koniec. A to od nich zależy, czy klient zadzwoni.',
        'body': """## Pisz o kliencie, nie o sobie | Ty / zamiast „my” | Perspektywa
> Klienta bardziej interesuje jego problem niż historia firmy.
Zamiast „Jesteśmy dynamicznie rozwijającą się firmą” napisz „Wymienimy szybę w Twoim aucie w jeden dzień, także w Twoim garażu”. Konkret mówi więcej niż ogólne zapewnienia.

## Nagłówki jak odpowiedzi | ? / pytanie klienta | Nagłówki
> Dobry nagłówek odpowiada na to, czego klient szuka.
Klienci przewijają stronę i czytają głównie nagłówki. Niech mówią, co robisz i gdzie, np. „Ile kosztuje montaż klimatyzacji w Kętach?”. Takie frazy wpisują też ludzie w Google.

## Język klienta | mechanik / a nie serwis | Słowa
> Używaj słów, które klienci wpisują w wyszukiwarkę.
Klient szuka „mechanika”, a nie „kompleksowego serwisu motoryzacyjnego”. Zapisz pytania, które słyszysz przez telefon, i odpowiedz na nie na stronie. To najlepszy materiał na teksty.

## Krótko i konkretnie | 3 / zdania na akapit | Forma
> Krótkie akapity i listy czyta się szybciej, szczególnie na telefonie.
Pisz krótkimi akapitami, ważne rzeczy wypunktuj, liczby podawaj cyframi. Jeden akapit to jedna myśl.

## Powiedz, co dalej | CTA / zadzwoń, napisz | Kontakt
> Każda sekcja powinna kończyć się propozycją kontaktu.
Na końcu opisu usługi dodaj prostą zachętę, np. „Zadzwoń, wycenię w 10 minut”. Jeśli nie masz czasu na pisanie, przygotuję teksty za Ciebie (150–300 zł), szczegóły w [cenniku](/cennik/).""",
    },
    {
        'slug': 'wix-czy-strona-na-zamowienie',
        'title': 'Wix czy strona na zamówienie? Kreator kontra programista',
        'card_visual': 'Wix czy strona na zamówienie?',
        'description': 'Kreator stron (Wix i podobne) czy strona zrobiona przez programistę? Porównanie kosztów, czasu, możliwości, SEO i własności strony.',
        'lead': 'Kreator kusi niską ceną na start i tym, że zrobisz wszystko sam. Zanim wybierzesz, policz koszty po kilku latach i swój czas.',
        'body': """## Ile to kosztuje naprawdę | 3 lata / porównaj | Koszt
> Abonament kreatora płacisz co miesiąc, stronę na zamówienie raz.
Kreator to kilkadziesiąt złotych miesięcznie, czyli po trzech latach często ponad tysiąc złotych, a strona dalej należy do platformy. Strona na zamówienie to jednorazowy koszt (u mnie od 800 zł) plus utrzymanie.

## Twój czas | 20 h / na start? | Czas
> W kreatorze stronę składasz sam, a to zajmuje więcej czasu, niż się wydaje.
Wybór szablonu, teksty, zdjęcia, ustawienia, wersja na telefon. Dla osoby bez doświadczenia to często kilkanaście albo kilkadziesiąt godzin. Warto policzyć, ile ten czas jest wart w Twojej firmie.

## Wygląd i plan strony | szablon / czy projekt | Projekt
> Szablon wygląda ładnie, ale nie wie, jak klient ma dojść do telefonu.
Kreator daje gotowy układ. Projekt na zamówienie zaczyna się od pytania, kim jest Twój klient i co ma zrobić na stronie: zadzwonić, wysłać zapytanie, zamówić. Od tego zależy kolejność sekcji i nagłówki.

## Własność i przeniesienie | ? / przy rezygnacji | Własność
> Strony z kreatora zwykle nie da się przenieść gdzie indziej.
Jeśli przestaniesz płacić abonament, strona znika. Przeniesienie jej do innej firmy zwykle oznacza budowę od nowa. Strona na zamówienie z domeną zapisaną na Ciebie jest Twoja.

## Kiedy kreator ma sens | 2 / sytuacje | Kiedy kreator
> Na próbę albo przy bardzo małym budżecie.
Kreator ma sens, gdy sprawdzasz pomysł na biznes albo potrzebujesz strony na kilka miesięcy. Gdy strona ma przyprowadzać klientów przez lata, zwykle lepiej wyjść na stronie zrobionej pod firmę. Porównanie cen znajdziesz w [poradniku o cenach](/wycena/).""",
    },
    {
        'slug': 'strona-dla-restauracji-zamowienia-online',
        'title': 'Strona dla restauracji z zamówieniami online bez prowizji',
        'card_visual': 'Jak przyjmować zamówienia online bez prowizji?',
        'description': 'Strona internetowa dla restauracji z własnymi zamówieniami online: ile zostaje bez prowizji portali, co musi mieć strona i jak przenieść stałych klientów.',
        'lead': 'Portale z jedzeniem przyprowadzają klientów, ale pobierają prowizję od każdego zamówienia. Własna strona z zamówieniami pozwala część tych pieniędzy zatrzymać.',
        'body': """## Ile zabierają portale | 13–30% / prowizji | Prowizja
> Od każdego zamówienia z portalu część pieniędzy zostaje u pośrednika.
Pyszne, Glovo czy Wolt pobierają zwykle od kilkunastu do około 30% wartości zamówienia, zależnie od tego, kto dowozi. Przy zamówieniu za 70 zł i prowizji 25% portal bierze 17,50 zł. Na własnej stronie płacisz tylko za płatność online, około 1,5%, a przy płatności przy odbiorze nic.

## Kiedy strona się zwraca | 150 / zamówień | Zwrot
> Policz na swoich liczbach, ile zamówień musi przejść na stronę.
Przy oszczędności około 16 zł na zamówieniu strona za 2500 zł zwraca się po mniej więcej 150 zamówieniach przeniesionych z portali. Przy 5 takich zamówieniach dziennie to około miesiąc. Te liczby to przykład, każda restauracja ma swoje.

## Co musi mieć strona | menu / koszyk, płatność | Funkcje
> Menu ze zdjęciami, koszyk, płatność i powiadomienie w kuchni.
- Menu, które zmieniasz sam w panelu, także z telefonu.
- Zamówienia z dowozem i na wynos, ze strefami dowozu i minimalną kwotą.
- Płatność BLIK, kartą albo przy odbiorze.
- Powiadomienie o zamówieniu na telefonie, tablecie albo komputerze w kuchni.

## Jak przenieść stałych klientów | QR / w torbie | Klienci
> Portali nie trzeba wyłączać. Wystarczy zachęcić stałych klientów.
Do każdej torby z portalu włóż ulotkę z kodem QR i rabatem, np. 5 albo 10%. Taki rabat kosztuje mniej niż prowizja. Dodaj przycisk „Zamów online” w wizytówce Google i link na Instagramie.

## Przykład z okolicy | Sajgon / Andrychów | Realizacja
> Tak działa to w restauracji Sajgon w Andrychowie.
Dla restauracji Sajgon zrobiłem stronę z menu i zamówieniami online: [sajgonandrychow.pl](https://sajgonandrychow.pl/). Jeśli prowadzisz lokal i chcesz policzyć, ile zostałoby u Ciebie, [napisz do mnie](/#kontakt). Więcej o sklepach i zamówieniach znajdziesz na stronie [sklep internetowy](/sklep-internetowy/).""",
    },
    {
        'slug': 'polityka-prywatnosci-i-cookies-na-stronie',
        'title': 'Polityka prywatności i cookies na stronie firmy: co musi być?',
        'card_visual': 'Czy strona musi mieć politykę prywatności?',
        'description': 'Czy strona firmowa musi mieć politykę prywatności i baner cookies? Kiedy są potrzebne, co powinny zawierać i jakich błędów unikać.',
        'lead': 'Formularz kontaktowy, Google Analytics, piksel Facebooka: każda z tych rzeczy wiąże się z obowiązkami wobec odwiedzających. Wyjaśniam, kiedy i co musi być na stronie.',
        'body': """## Kiedy potrzebna jest polityka | formularz / = dane osobowe | Kiedy
> Jeśli strona zbiera dane, np. przez formularz, polityka prywatności jest potrzebna.
Imię, telefon czy e-mail z formularza to dane osobowe. RODO wymaga, żeby poinformować, kto je zbiera, w jakim celu, jak długo je przechowuje i jakie prawa ma osoba, która je podała. Najprościej zrobić to w polityce prywatności z linkiem przy formularzu.

## Co powinna zawierać | 5 / punktów | Treść
> Kto, po co, jak długo, komu przekazujesz i jakie prawa ma klient.
- Dane firmy, która zbiera dane.
- Cel, np. odpowiedź na zapytanie.
- Jak długo przechowujesz dane.
- Komu je przekazujesz, np. firmie hostingowej albo dostawcy poczty.
- Prawa osoby: dostęp, poprawienie, usunięcie, skarga do UODO.

## Baner cookies | zgoda / przed tagami | Cookies
> Narzędzia analityczne i reklamowe wolno uruchomić dopiero po zgodzie.
Ciasteczka niezbędne do działania strony, np. zabezpieczenie formularza, nie wymagają zgody. Google Analytics, tag Google Ads czy piksel Facebooka już tak. Baner musi dawać realny wybór, a przycisk odmowy powinien być tak samo widoczny jak zgoda.

## Najczęstsze błędy | 3 / błędy | Błędy
> Skopiowana polityka i tagi uruchamiane przed zgodą.
Polityka skopiowana z innej strony opisuje nie Twoją firmę i nie Twoje narzędzia. Częsty błąd to też baner, który tylko informuje, a tagi i tak ładują się od razu. Trzeci błąd to brak linku do polityki przy formularzu.

## Jak robię to ja | 0 / tagów bez zgody | Pikselkraft
> Na moich stronach tagi reklamowe ładują się dopiero po kliknięciu „Akceptuję”.
Każda strona, którą robię, ma politykę prywatności dopasowaną do użytych narzędzi i baner z równym wyborem „Akceptuję” albo „Tylko niezbędne”. Nie jestem prawnikiem, więc przy nietypowych sytuacjach, np. sklepie z kontami klientów, warto skonsultować dokumenty z prawnikiem. Przykład znajdziesz w mojej [polityce prywatności](/polityka-prywatnosci/).""",
    },
    {
        'slug': 'jak-sprawdzic-szybkosc-strony',
        'title': 'Jak sprawdzić szybkość strony internetowej i co ją spowalnia?',
        'card_visual': 'Jak sprawdzić szybkość strony?',
        'description': 'Jak sprawdzić, czy strona ładuje się szybko: PageSpeed Insights, Core Web Vitals i najczęstsze przyczyny wolnej strony. Proste poprawki dla firm.',
        'lead': 'Wolna strona traci klientów, zanim się w ogóle wczyta. Sprawdzenie szybkości zajmuje minutę, a wiele poprawek jest prostych.',
        'body': """## Jak sprawdzić | PSI / PageSpeed | Narzędzie
> Wpisz adres strony w PageSpeed Insights i patrz na wynik dla telefonu.
Wejdź na stronę PageSpeed Insights od Google, wklej adres i poczekaj kilkanaście sekund. Patrz przede wszystkim na wynik dla telefonu, bo tak wchodzi większość klientów lokalnych firm.

## Co znaczą wyniki | 2,5 s / do głównej treści | Wskaźniki
> Trzy wskaźniki mówią, czy strona jest szybka i stabilna.
- LCP: jak szybko pojawia się główna treść. Dobrze, gdy do 2,5 sekundy.
- INP: jak szybko strona reaguje na kliknięcie. Dobrze do 200 ms.
- CLS: czy elementy nie skaczą podczas ładowania. Dobrze do 0,1.

## Co najczęściej spowalnia | MB / zdjęcia | Przyczyny
> Najczęściej winne są za duże zdjęcia i za dużo wtyczek.
Zdjęcie prosto z aparatu waży kilka megabajtów, a na stronie wystarczy kilkadziesiąt kilobajtów. Ciężkie kreatory w WordPressie i dziesiątki wtyczek też dokładają sekundy. Czasem winny jest tani, przeciążony hosting.

## Proste poprawki | WebP / zamiast JPG | Poprawki
> Zmniejsz zdjęcia, ogranicz wtyczki, wczytuj obrazki dopiero przy przewijaniu.
Zapisz zdjęcia w formacie WebP w rozmiarze, w jakim są pokazywane. Usuń wtyczki, których nie używasz. Obrazki niżej na stronie mogą wczytywać się dopiero, gdy klient do nich przewinie (lazy loading).

## Czy szybkość wpływa na Google | tak / choć nie najbardziej | SEO
> Szybkość pomaga, ale treść i opinie są ważniejsze.
Google bierze pod uwagę szybkość strony, ale treść i dopasowanie do pytania liczą się bardziej. Szybka strona przede wszystkim mniej osób zniechęca do kontaktu. Jeśli Twoja strona ładuje się długo, mogę sprawdzić dlaczego, [napisz do mnie](/#kontakt).""",
    },
    {
        'slug': 'ile-kosztuje-sklep-internetowy',
        'title': 'Ile kosztuje sklep internetowy w 2026 roku?',
        'card_visual': 'Ile kosztuje sklep internetowy?',
        'description': 'Ile kosztuje sklep internetowy: platforma z abonamentem, WooCommerce czy sklep na zamówienie. Koszty startu, prowizje za płatności i utrzymanie.',
        'lead': 'Sklep internetowy może kosztować kilkadziesiąt złotych miesięcznie albo kilkanaście tysięcy na start. Wyjaśniam, od czego to zależy.',
        'body': """## Sklep z abonamentem | abonament / co miesiąc | Platforma
> Gotowa platforma, na której zakładasz sklep sam.
Platformy sklepowe działają na abonament, zwykle od kilkudziesięciu do kilkuset złotych miesięcznie, zależnie od pakietu. Szybko zaczniesz, ale płacisz co miesiąc, a wygląd i funkcje ograniczają możliwości platformy.

## WooCommerce | WP / + sklep | WooCommerce
> Sklep na WordPressie, z dużą liczbą gotowych dodatków.
Sama wtyczka WooCommerce jest darmowa, płacisz za hosting, wdrożenie i ewentualne płatne dodatki. Dobrze sprawdza się przy typowej sprzedaży i integracjach z hurtowniami. Wymaga regularnych aktualizacji. Więcej we wpisie [WordPress: wady i zalety](/blog/wordpress-czy-strona-od-zera/).

## Sklep na zamówienie | indywidualnie / wycena | Na zamówienie
> Gdy sklep ma działać nietypowo, np. zamówienia z dowozem albo produkty na wymiar.
Sklep pisany pod firmę wycenia się indywidualnie, bo zależy od liczby funkcji: konta klientów, warianty produktów, dostawy, płatności. Ma sens, gdy gotowe rozwiązania wymagałyby wielu obejść.

## Koszty po starcie | 1–2% / za płatność | Utrzymanie
> Prowizje za płatności online, hosting i opieka nad sklepem.
Operator płatności (BLIK, karta, szybki przelew) pobiera zwykle 1–2% od transakcji. Do tego dochodzi hosting, domena, aktualizacje i czas na dodawanie produktów. Zanim wybierzesz rozwiązanie, policz koszty na rok, a nie tylko na start.

## Od czego zacząć | 10 / produktów na start | Start
> Zacznij od małej oferty i sprawdź, czy ludzie kupują.
Na start nie potrzebujesz tysiąca produktów. Kilka, kilkanaście najlepiej sprzedających się rzeczy wystarczy, żeby sprawdzić zainteresowanie. Opisz mi, co chcesz sprzedawać, a podpowiem, które rozwiązanie będzie najtańsze. Szczegóły na stronie [sklep internetowy](/sklep-internetowy/).""",
    },
]


def dodaj(apps, schema_editor):
    BlogPost = apps.get_model('core', 'BlogPost')
    data = datetime.date(2026, 12, 14)
    for w in WPISY:
        BlogPost.objects.update_or_create(slug=w['slug'], defaults={**w, 'published': data, 'is_published': True})


def usun(apps, schema_editor):
    apps.get_model('core', 'BlogPost').objects.filter(slug__in=[w['slug'] for w in WPISY]).delete()


class Migration(migrations.Migration):
    dependencies = [('core', '0010_blog_naglowek_karty')]
    operations = [migrations.RunPython(dodaj, usun)]
