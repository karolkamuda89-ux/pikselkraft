"""11 wpisow pod zapytania z intencja zakupu (branze, pozycjonowanie, przebudowa, SSL), teksty po humanizerze (2026-12-14).
Publikacja rozlozona w czasie: 2 wpisy tygodniowo od 17.12.2026 (BlogPost.visible() pokazuje wpis dopiero od jego daty),
zeby Google widzial naturalne tempo zamiast kilkudziesieciu tekstow naraz."""
import datetime

from django.db import migrations

D = datetime.date

WPISY = [
    {
        'published': D(2026, 12, 17),
        'slug': 'ile-kosztuje-pozycjonowanie-strony',
        'title': 'Ile kosztuje pozycjonowanie strony lokalnej firmy?',
        'card_visual': 'Ile kosztuje pozycjonowanie strony?',
        'description': 'Ile kosztuje pozycjonowanie strony w Google dla lokalnej firmy: abonament agencji, jednorazowy audyt, co robisz sam i na co uważać w umowie.',
        'lead': 'Oferty pozycjonowania różnią się od kilkuset złotych do kilku tysięcy miesięcznie. Wyjaśniam, za co się płaci i kiedy lokalnej firmie wystarczy dużo mniej.',
        'body': """## Abonament w agencji | co miesiąc / umowa | Abonament
> Najczęstszy model to stała opłata miesięczna i umowa na kilka miesięcy.
Agencje biorą zwykle od kilkuset do kilku tysięcy złotych miesięcznie, zależnie od konkurencji i liczby fraz. Przy lokalnej firmie z małą konkurencją taka kwota bywa zawyżona, bo dużo pracy robi się raz, na początku.

## Jednorazowy audyt | 1x / zamiast co miesiąc | Audyt
> Często wystarczy raz porządnie przygotować stronę i wizytówkę.
Audyt sprawdza stronę i wizytówkę Google, a potem poprawia tytuły, opisy, treści, szybkość i dane firmy w katalogach. Dla wielu lokalnych firm to większość efektu. U mnie to usługa „Audyt SEO i wizytówka Google”, opisana w [cenniku](/cennik/).

## Co zrobisz sam | 0 zł / Twój czas | Samodzielnie
> Opinie, wpisy w wizytówce i katalogi możesz robić bez agencji.
Proś klientów o opinie, dodawaj zdjęcia i wpisy w wizytówce, uzupełnij katalogi firm. To darmowe i dużo daje w Mapach. Lista kroków jest we wpisie [jak być wyżej w Google za darmo](/blog/jak-byc-wyzej-w-google-za-darmo/).

## Uważaj na gwarancje | 1. / miejsce gwarantowane? | Gwarancje
> Nikt uczciwy nie zagwarantuje pierwszego miejsca w Google.
Pozycja zależy od konkurencji i od algorytmu, którego nikt poza Google nie kontroluje. Obietnica „pierwsze miejsce w miesiąc” to sygnał ostrzegawczy. Zapytaj raczej, co konkretnie będzie robione co miesiąc i jak zobaczysz efekty.

## Na co patrzeć w umowie | 3 / pytania | Umowa
> Okres wypowiedzenia, raport i to, co zostaje po zakończeniu.
- Jak długi jest okres wypowiedzenia i czy są kary za rezygnację?
- Czy co miesiąc dostaniesz raport z pozycjami i wejściami?
- Czy zmiany na stronie i treści zostają, gdy skończysz współpracę?""",
    },
    {
        'published': D(2026, 12, 21),
        'slug': 'strona-niezabezpieczona-certyfikat-ssl',
        'title': 'Strona „niezabezpieczona” w przeglądarce? Co to znaczy i jak to naprawić',
        'card_visual': 'Dlaczego strona jest „niezabezpieczona”?',
        'description': 'Przeglądarka pokazuje „Niezabezpieczona” przy Twojej stronie? Wyjaśniam, czym jest certyfikat SSL i HTTPS, ile kosztuje i jak go włączyć.',
        'lead': 'Napis „Niezabezpieczona” obok adresu odstrasza klientów, zanim przeczytają cokolwiek na stronie. Zwykle naprawa jest prosta i darmowa.',
        'body': """## Co znaczy ten napis | http / zamiast https | Znaczenie
> Strona działa bez szyfrowania, czyli bez certyfikatu SSL.
Gdy adres zaczyna się od http, a nie https, dane między przeglądarką a serwerem nie są szyfrowane. Chrome i inne przeglądarki oznaczają takie strony jako „Niezabezpieczone”. Przy formularzu kontaktowym to realny problem, bo wpisane dane mogą zostać podejrzane.

## Czy to wpływa na Google | https / standard | Google
> Google od lat traktuje HTTPS jako standard.
Strona bez HTTPS ma minus w ocenie Google i gorzej wygląda w oczach klientów. Dziś praktycznie każda nowa strona ma certyfikat od pierwszego dnia.

## Ile kosztuje certyfikat | 0 zł / Let’s Encrypt | Koszt
> Podstawowy certyfikat jest darmowy.
Darmowy certyfikat Let’s Encrypt w zupełności wystarcza firmowej stronie i sklepowi. Większość firm hostingowych włącza go jednym kliknięciem w panelu. Płatne certyfikaty mają sens głównie w dużych firmach i bankach.

## Jak to naprawić | 3 / kroki | Naprawa
> Włącz certyfikat, przekieruj http na https i sprawdź stronę.
1. Włącz certyfikat SSL w panelu hostingu albo poproś o to firmę, która go prowadzi.
2. Ustaw przekierowanie wszystkich adresów http na https.
3. Sprawdź, czy na stronie nie zostały obrazki albo skrypty ładowane przez http, bo wtedy przeglądarka dalej pokazuje ostrzeżenie.

## Stara strona bez HTTPS | stara / strona | Przebudowa
> Brak certyfikatu często oznacza, że cała strona jest dawno nieaktualizowana.
Jeśli strona ma kilkanaście lat, nie działa dobrze na telefonie i nie ma HTTPS, czasem taniej jest ją odświeżyć niż łatać. Przebudowa istniejącej strony to jedna z usług w [cenniku](/cennik/).""",
    },
    {
        'published': D(2026, 12, 24),
        'slug': 'kiedy-przebudowac-stara-strone',
        'title': 'Kiedy przebudować starą stronę internetową? 6 sygnałów',
        'card_visual': 'Kiedy przebudować starą stronę?',
        'description': 'Po czym poznać, że strona firmy wymaga przebudowy: telefon, szybkość, brak HTTPS, nieaktualne treści, brak zapytań. Odświeżenie czy nowa strona?',
        'lead': 'Strona sprzed kilku lat może dalej działać, a jednocześnie po cichu odstraszać klientów. Oto sygnały, że czas na zmianę.',
        'body': """## Źle wygląda na telefonie | 📱 / większość wejść | Telefon
> Jeśli trzeba powiększać tekst palcami, klient szybko wychodzi.
Większość klientów lokalnych firm wchodzi na stronę z telefonu. Gdy tekst jest mikroskopijny, menu się nie mieści, a przycisk telefonu trudno trafić, strona traci klientów każdego dnia.

## Wolno się ładuje | 3 s+ / to za długo | Szybkość
> Każda sekunda czekania to część ludzi, która rezygnuje.
Sprawdź stronę w PageSpeed Insights. Wynik dla telefonu poniżej 50 punktów zwykle oznacza, że strona jest przestarzała technicznie. Więcej we wpisie [jak sprawdzić szybkość strony](/blog/jak-sprawdzic-szybkosc-strony/).

## Brak HTTPS i stary system | http / bez kłódki | Bezpieczeństwo
> Napis „Niezabezpieczona” i stary, nieaktualizowany system to ryzyko.
Strona bez certyfikatu albo na starym WordPressie bez aktualizacji jest łatwym celem dla włamań. Szczegóły w [poradniku o stronie niezabezpieczonej](/blog/strona-niezabezpieczona-certyfikat-ssl/).

## Nieaktualne treści | 2019 / ostatnia zmiana | Treści
> Stare ceny, nieaktualne usługi i zdjęcia sprzed lat budzą wątpliwości.
Jeśli na stronie są usługi, których już nie robisz, albo ceny sprzed kilku lat, klient zastanawia się, czy firma w ogóle działa. Brak panelu do zmian zwykle sprawia, że nikt tego nie poprawia.

## Brak zapytań ze strony | 0 / telefonów | Efekty
> Strona jest, ale nikt przez nią nie dzwoni ani nie pisze.
Sprawdź w Search Console, czy ludzie w ogóle trafiają na stronę z Google, a w skrzynce, czy przychodzą wiadomości z formularza. Jeśli wejścia są, a zapytań nie ma, problem leży zwykle w treści i układzie strony.

## Odświeżenie czy nowa strona | 2 / drogi | Decyzja
> Czasem wystarczą poprawki, czasem taniej zbudować od nowa.
Gdy strona jest w miarę nowa, wystarczy odświeżyć teksty, zdjęcia i szybkość. Gdy jest kilkunastoletnia, bez wersji na telefon i bez HTTPS, nowa strona zwykle wychodzi taniej niż łatanie. Przebudowa istniejącej strony to jedna z usług w [cenniku](/cennik/).""",
    },
    {
        'published': D(2026, 12, 28),
        'slug': 'jak-odzyskac-strone-od-poprzedniego-wykonawcy',
        'title': 'Jak odzyskać stronę i domenę od poprzedniego wykonawcy?',
        'card_visual': 'Jak odzyskać stronę od poprzedniego wykonawcy?',
        'description': 'Poprzedni wykonawca nie odpowiada, a domena i strona są na jego koncie? Sprawdź, na kogo jest domena, jak odzyskać dostępy i jak tego uniknąć w przyszłości.',
        'lead': 'Kolega, który robił stronę, nie odbiera, a domena jest na jego koncie. To częstsza sytuacja, niż się wydaje. Zwykle da się ją rozwiązać.',
        'body': """## Sprawdź, na kogo jest domena | WHOIS / kto jest abonentem | Domena
> Najpierw ustal, kto jest abonentem domeny i u jakiego rejestratora.
Przy domenach .pl dane osób prywatnych w wyszukiwarce WHOIS są ukryte, ale zobaczysz, u którego rejestratora jest domena. Jeśli fakturę za domenę płacisz Ty albo Twoja firma, masz mocny argument, że to Twoja domena.

## Poproś o kod AuthInfo | AuthInfo / kod transferu | Transfer
> Kod AuthInfo pozwala przenieść domenę do innego rejestratora.
Jeśli domena jest na Ciebie, kod transferu wygenerujesz w panelu rejestratora albo dostaniesz go od jego obsługi. Jeśli jest na wykonawcę, musi on wyrazić zgodę na zmianę abonenta. Warto mieć z nim pisemny ślad rozmowy.

## Hosting i pliki strony | FTP / dostępy | Pliki
> Oprócz domeny potrzebujesz dostępu do serwera i bazy danych.
Poproś o dostęp do panelu hostingu, FTP i bazy danych albo o kopię zapasową strony. Przy stronie z kreatora (np. Wix) plików zwykle nie da się przenieść, wtedy zostaje budowa od nowa.

## Gdy wykonawca nie odpowiada | rejestrator / pomoże | Problem
> Rejestrator i dokumenty potwierdzające płatności pomagają odzyskać domenę.
Skontaktuj się z obsługą rejestratora i opisz sytuację, dołącz faktury za domenę. Każdy rejestrator ma swoją procedurę. W trudnych przypadkach decyduje umowa i to, kto płacił za domenę.

## Na przyszłość | Ty / jesteś abonentem | Zasada
> Domena zawsze na Ciebie, dostępy zawsze u Ciebie.
Przy nowej stronie pilnuj, żeby domena była zarejestrowana na Twoją firmę, a hasła do panelu hostingu i domeny były zapisane u Ciebie. Tak pracuję z każdym klientem. Jeśli potrzebujesz pomocy z odzyskaniem strony, [napisz do mnie](/#kontakt).""",
    },
    {
        'published': D(2026, 12, 31),
        'slug': 'strona-internetowa-dla-mechanika',
        'title': 'Strona internetowa dla mechanika i warsztatu samochodowego',
        'card_visual': 'Jaka strona dla mechanika?',
        'description': 'Co powinna mieć strona warsztatu samochodowego: usługi, cennik orientacyjny, zapisy na termin, opinie i dojazd. Jak przyciągnąć klientów z Google.',
        'lead': 'Klient z zepsutym autem szuka mechanika w telefonie, często na szybko. Strona warsztatu ma mu w kilka sekund powiedzieć, czy pomożesz i jak się umówić.',
        'body': """## Telefon na wierzchu | 1 / kliknięcie | Kontakt
> Kierowca w potrzebie chce od razu zadzwonić.
Numer telefonu powinien być widoczny od razu i dać się kliknąć na komórce. Obok godziny otwarcia i informacja, czy przyjmujesz auta bez umówienia.

## Lista usług | usługi / z opisem | Usługi
> Klient szuka konkretnej usługi, np. „wymiana rozrządu Kęty”.
Wypisz usługi, które naprawdę robisz: mechanika, diagnostyka komputerowa, klimatyzacja, wymiana opon, przeglądy. Ważniejsze usługi mogą mieć osobne podstrony, wtedy łatwiej pokazać się w Google na konkretne hasła.

## Cennik orientacyjny | od / ile mniej więcej | Ceny
> Widełki cen budują zaufanie, nawet jeśli każdy przypadek wyceniasz osobno.
Napisz choćby „wymiana oleju od…”, „diagnostyka od…”. Klient wie wtedy, czego się spodziewać, i chętniej zadzwoni do Ciebie niż do warsztatu bez żadnych cen.

## Zapisy na termin | sezon / opon i przeglądów | Zapisy
> W sezonie opon zapisy online odciążają telefon.
Prosty formularz albo kalendarz z wolnymi terminami sprawia, że klienci zapisują się sami, a Ty nie odbierasz telefonów, leżąc pod autem. Przykład strony, którą zrobiłem dla firmy motoryzacyjnej: [szybypleszew.pl](https://szybypleszew.pl/).

## Opinie i dojazd | ★★★★★ / opinie z Google | Zaufanie
> Mechanikowi trzeba zaufać, a opinie robią to najszybciej.
Pokaż opinie z Google na stronie i mapę dojazdu. Jeśli możesz, dodaj zdjęcia warsztatu i zespołu, bo klient chętniej oddaje auto ludziom, których widział. Jeśli prowadzisz warsztat w okolicy Andrychowa, [napisz do mnie](/#kontakt).""",
    },
    {
        'published': D(2027, 1, 4),
        'slug': 'strona-internetowa-dla-firmy-budowlanej',
        'title': 'Strona internetowa dla firmy budowlanej i remontowej',
        'card_visual': 'Jaka strona dla firmy budowlanej?',
        'description': 'Co powinna mieć strona firmy budowlanej i remontowej: galeria realizacji, zakres usług, obszar działania, formularz wyceny ze zdjęciami i opinie.',
        'lead': 'Remont czy budowa to zlecenia warte kilkanaście albo kilkadziesiąt tysięcy złotych. Klient długo wybiera ekipę i ogląda wtedy przede wszystkim zdjęcia.',
        'body': """## Galeria realizacji | przed / i po | Realizacje
> Zdjęcia prawdziwych prac sprzedają lepiej niż jakikolwiek opis.
Pokaż realizacje z podpisem: co było do zrobienia, ile trwało, gdzie. Zdjęcia „przed i po” działają najlepiej. Wystarczą zdjęcia z telefonu, byle ostre i jasne.

## Zakres usług | usługi / osobno | Usługi
> Osobne opisy usług pomagają w Google i klientowi.
Remonty łazienek, wykończenia, elewacje, dachy: każda główna usługa może mieć krótki opis, a ważniejsze także własną podstronę. Klient od razu widzi, czy robisz to, czego szuka.

## Obszar działania | 30 km / od bazy | Obszar
> Napisz wprost, gdzie pracujesz.
Wymień miejscowości, w których przyjmujesz zlecenia. Dzięki temu Google łatwiej pokaże Cię osobom z tych okolic, a klient z dalszej miejscowości nie straci czasu na telefon.

## Formularz wyceny | zdjęcia / i wymiary | Wycena
> Formularz ze zdjęciami oszczędza Ci jazdy na oględziny.
Pozwól klientowi dołączyć zdjęcia i wymiary. Zapytania przychodzą na maila także wtedy, gdy jesteś na budowie i nie odbierasz telefonu. Łatwiej też od razu odrzucić zlecenia, które Ci nie pasują.

## Opinie i dane firmy | ★★★★★ / i NIP | Zaufanie
> Przy dużych kwotach klient sprawdza, z kim ma do czynienia.
Pokaż opinie z Google, nazwę firmy, NIP i dane kontaktowe. Przy zleceniach za kilkadziesiąt tysięcy złotych to podstawa zaufania. Jedno zlecenie ze strony zwykle pokrywa jej koszt wielokrotnie, ceny znajdziesz w [cenniku](/cennik/).""",
    },
    {
        'published': D(2027, 1, 7),
        'slug': 'strona-internetowa-dla-salonu-kosmetycznego',
        'title': 'Strona internetowa dla salonu kosmetycznego i fryzjera',
        'card_visual': 'Czy salon z Booksy potrzebuje strony?',
        'description': 'Czy salon kosmetyczny albo fryzjer z kontem w Booksy potrzebuje własnej strony? Co dodać: cennik, metamorfozy, bony podarunkowe i rezerwację.',
        'lead': 'Wiele salonów ma Booksy i Instagram, więc strona wydaje się zbędna. Klientka, która szuka salonu w Google, trafia jednak najpierw na strony i wizytówki.',
        'body': """## Booksy i strona razem | Booksy / + strona | Rezerwacje
> Booksy świetnie obsługuje rezerwacje, a strona przyprowadza nowe klientki.
Nie musisz rezygnować z Booksy. Strona może mieć przycisk „Umów wizytę”, który prowadzi do Twojego kalendarza. Strona pokazuje się w Google na hasła typu „przedłużanie rzęs Wadowice”, a profil w aplikacji rzadziej.

## Cennik zabiegów | od / ceny zabiegów | Cennik
> Przejrzysty cennik oszczędza Ci wiadomości „ile kosztuje…”.
Podziel zabiegi na kategorie i podaj ceny albo widełki. Pod każdą kategorią możesz dodać krótki opis, dla kogo jest zabieg i ile trwa.

## Metamorfozy | przed / i po | Zdjęcia
> Zdjęcia efektów przekonują bardziej niż opisy.
Galeria metamorfoz, koloryzacji czy stylizacji paznokci to najmocniejszy argument. Zdjęcia z Instagrama możesz pokazywać na stronie automatycznie albo wybrać najlepsze ręcznie.

## Bony podarunkowe | prezent / online | Bony
> Przed świętami i Dniem Matki bony sprzedają się same.
Strona może sprzedawać bony podarunkowe online, z płatnością BLIK albo kartą. To dodatkowy przychód, którego nie da Ci ani Instagram, ani sama aplikacja do rezerwacji.

## Zespół i atmosfera | ludzie / i miejsce | Zespół
> Klientki wybierają też osobę, do której przyjdą.
Pokaż zespół ze zdjęciami i krótkim opisem specjalizacji, a także wnętrze salonu. Dzięki temu nowa klientka czuje się pewniej przed pierwszą wizytą. Jeśli prowadzisz salon w okolicy Andrychowa, Wadowic albo Kęt, [napisz do mnie](/#kontakt).""",
    },
    {
        'published': D(2027, 1, 11),
        'slug': 'strona-internetowa-dla-gabinetu-fizjoterapii',
        'title': 'Strona internetowa dla gabinetu fizjoterapii i gabinetu medycznego',
        'card_visual': 'Jaka strona dla gabinetu fizjoterapii?',
        'description': 'Co powinna mieć strona gabinetu fizjoterapii albo gabinetu medycznego: opis zabiegów, cennik, rezerwacja, zespół. I na co uważać przy zawodach medycznych.',
        'lead': 'Pacjent z bólem pleców szuka pomocy w Google i chce szybko wiedzieć, czy dany gabinet mu pomoże i kiedy jest wolny termin.',
        'body': """## Opis zabiegów | zabiegi / prostym językiem | Zabiegi
> Pacjent szuka objawu albo zabiegu, a nie nazwy metody.
Opisz zabiegi tak, jak mówią pacjenci, np. „rehabilitacja po urazie kolana”, „fizjoterapia uroginekologiczna”. Przy każdym napisz, dla kogo jest i jak wygląda pierwsza wizyta.

## Cennik i czas wizyty | ile / i jak długo | Cennik
> Cena i długość wizyty to pierwsze pytania pacjenta.
Podaj ceny zabiegów i czas trwania wizyt. Napisz też, czy przyjmujesz w ramach NFZ, prywatnie, czy na oba sposoby.

## Rezerwacja online | 24/7 / zapisy | Rezerwacje
> Pacjent może umówić się wieczorem, gdy gabinet jest zamknięty.
Formularz albo kalendarz rezerwacji przyjmuje zapisy całą dobę. Mniej telefonów w trakcie pracy z pacjentem to spokojniejsza praca.

## Informować, nie reklamować | uwaga / zawody medyczne | Przepisy
> Zawody medyczne mają ograniczenia w reklamie.
Lekarze i inne zawody medyczne podlegają przepisom i kodeksom etyki, które ograniczają reklamę. Strona powinna rzeczowo informować o usługach, kwalifikacjach, godzinach i cenach, bez obietnic efektów leczenia i bez porównań z konkurencją. W razie wątpliwości warto sprawdzić zasady swojego samorządu zawodowego.

## Zespół i kwalifikacje | dyplomy / i kursy | Zespół
> Pacjent chce wiedzieć, kto go będzie leczył.
Przedstaw zespół ze zdjęciami, wykształceniem i ukończonymi kursami. Rzeczowa informacja o kwalifikacjach to dozwolony i skuteczny sposób na zaufanie. Jeśli prowadzisz gabinet w okolicy, [napisz do mnie](/#kontakt).""",
    },
    {
        'published': D(2027, 1, 14),
        'slug': 'strona-internetowa-dla-sali-weselnej',
        'title': 'Strona internetowa dla sali weselnej i domu przyjęć',
        'card_visual': 'Jaka strona dla sali weselnej?',
        'description': 'Co powinna mieć strona sali weselnej i domu przyjęć: wolne terminy, pakiety i ceny za osobę, przykładowe menu, galeria sali i formularz zapytania.',
        'lead': 'Para młoda wybiera salę rok albo dwa lata wcześniej i porównuje kilka miejsc. Wygrywa sala, o której najszybciej dowie się najwięcej.',
        'body': """## Wolne terminy | 2027 / wolne soboty | Terminy
> Pierwsze pytanie pary młodej brzmi: czy termin jest wolny?
Lista wolnych sobót albo kalendarz, który sam aktualizujesz w panelu, oszczędza Ci dziesiątek telefonów. Para od razu widzi, czy w ogóle warto pytać dalej.

## Pakiety i cena za osobę | od / zł za osobę | Pakiety
> Widełki cenowe pomagają parze zmieścić się w budżecie.
Pokaż pakiety na wesele, komunię i chrzciny z ceną „od … zł za osobę” i opisem, co zawierają. Nie musisz publikować pełnego cennika, ale brak jakiejkolwiek kwoty sprawia, że część par wybiera sale z cenami.

## Menu i galeria | foto / sala i dania | Galeria
> Zdjęcia sali, stołów i dań sprzedają przyjęcie.
Galeria podzielona na salę, ogród, dekoracje i jedzenie pozwala parze wyobrazić sobie swoje wesele. Dodaj przykładowe menu, nawet jeśli każde ustalasz indywidualnie.

## Formularz zapytania | data / liczba gości | Zapytania
> Data, liczba gości i rodzaj przyjęcia w jednym formularzu.
Krótki formularz z datą, liczbą gości i telefonem daje Ci gotowe zapytania zamiast pytań na Messengerze. Dodaj przycisk „Umów oglądanie sali”, bo większość par i tak chce przyjechać na miejsce.

## Opinie i zaufani podwykonawcy | ★★★★★ / opinie par | Zaufanie
> Opinie innych par i polecani fotografowie czy orkiestry budują zaufanie.
Pokaż opinie z Google i listę sprawdzonych podwykonawców: orkiestry, fotografów, cukierni. Para docenia, że pomagasz jej zorganizować całość. Wesele to przychód rzędu kilkudziesięciu tysięcy złotych, więc jedna para ze strony zwraca jej koszt wielokrotnie.""",
    },
    {
        'published': D(2027, 1, 18),
        'slug': 'co-to-jest-landing-page',
        'title': 'Co to jest landing page i kiedy warto go zrobić?',
        'card_visual': 'Co to jest landing page?',
        'description': 'Landing page: co to jest, czym różni się od zwykłej strony, kiedy warto go zrobić (reklamy, nowa usługa) i co powinien zawierać, żeby przynosił zapytania.',
        'lead': 'Landing page to strona z jednym celem: żeby odwiedzający zrobił jedną konkretną rzecz. Najczęściej używa się go z reklamami.',
        'body': """## Jedna strona, jeden cel | 1 / cel | Definicja
> Landing page prowadzi do jednego działania: telefonu, zapytania, zapisu.
Zwykła strona firmowa ma menu, wiele podstron i sporo tematów. Landing page ma jeden temat i jedno wezwanie do działania. Nic nie odciąga uwagi od tego celu.

## Kiedy warto | reklama / Google Ads | Kiedy
> Najczęściej pod kampanię reklamową albo nową usługę.
Gdy płacisz za kliknięcia w reklamę, osoba powinna trafić na stronę, która odpowiada dokładnie na to, czego szukała. Odesłanie jej na stronę główną z rozbudowanym menu zwykle obniża liczbę zapytań.

## Zgodność z reklamą | to samo / hasło | Dopasowanie
> Nagłówek strony ma powtarzać obietnicę z reklamy.
Jeśli reklama mówi „Ile kosztuje strona internetowa?”, strona powinna od razu na to odpowiadać. Taki landing page zrobiłem dla siebie: [poradnik o cenach stron](/wycena/).

## Co musi zawierać | 4 / elementy | Elementy
> Nagłówek, korzyść, dowody i prosty formularz.
- Nagłówek, który odpowiada na pytanie z reklamy.
- Krótko, co klient zyskuje.
- Dowody: opinie, realizacje, liczby.
- Formularz z 2–3 polami albo przycisk telefonu.

## Mierz i poprawiaj | lejek / co tydzień | Pomiar
> Landing page warto mierzyć krok po kroku.
Sprawdzaj, ile osób wchodzi, ile przewija, ile zaczyna wypełniać formularz i ile go wysyła. Wtedy widać, który element poprawić. Jeśli planujesz reklamy i potrzebujesz takiej strony, [napisz do mnie](/#kontakt).""",
    },
    {
        'published': D(2027, 1, 21),
        'slug': 'strona-one-page-czy-podstrony',
        'title': 'Strona one page czy kilka podstron? Co lepsze dla firmy',
        'card_visual': 'One page czy kilka podstron?',
        'description': 'Strona jednostronicowa (one page) czy strona z podstronami: plusy i minusy dla klienta i dla Google, kiedy wybrać którą i ile kosztują.',
        'lead': 'Strona na jednym ekranie przewijanym w dół jest tańsza i szybsza do zrobienia. Nie zawsze jednak wystarczy, szczególnie gdy liczysz na Google.',
        'body': """## Co to jest one page | 1 / strona | Definicja
> Cała treść na jednej stronie, a menu przewija do sekcji.
Strona one page ma wszystko jedno pod drugim: o firmie, usługi, realizacje, kontakt. Menu nie otwiera nowych stron, tylko przewija do odpowiedniego miejsca.

## Plusy one page | 800 zł / szybki start | Plusy
> Taniej, szybciej i prosto dla klienta.
One page jest najtańszy i najszybszy do zrobienia. Sprawdza się przy małej ofercie, np. jednej usłudze, wydarzeniu albo nowej firmie, która chce szybko wystartować. U mnie to pakiet strona-wizytówka od 800 zł.

## Minusy dla Google | 1 / temat na stronę | Google
> Jedna strona trudniej pokazuje się na wiele różnych haseł.
Google najlepiej dopasowuje strony do konkretnych zapytań. Jeśli robisz remonty łazienek, elewacje i dachy, osobna podstrona dla każdej usługi ma większą szansę pokazać się na „remont łazienki Wadowice” niż jedna wspólna strona.

## Kiedy podstrony | 3+ / usługi | Podstrony
> Gdy masz kilka usług, działasz w kilku miastach albo chcesz bloga.
Podstrony mają sens, gdy oferujesz kilka różnych usług, chcesz pokazać się w kilku miejscowościach albo planujesz poradniki na blogu. To pakiet strona firmowa, u mnie od 1100 zł.

## Można zacząć od jednej | start / i rozbudowa | Rozwój
> One page na start, a podstrony dochodzą z czasem.
Dobrze zrobioną stronę jednostronicową da się później rozbudować o podstrony usług i bloga, bez budowania od nowa. Porównanie pakietów znajdziesz w [cenniku](/cennik/).""",
    },
]


def dodaj(apps, schema_editor):
    BlogPost = apps.get_model('core', 'BlogPost')
    for w in WPISY:
        BlogPost.objects.update_or_create(slug=w['slug'], defaults={**w, 'is_published': True})


def usun(apps, schema_editor):
    apps.get_model('core', 'BlogPost').objects.filter(slug__in=[w['slug'] for w in WPISY]).delete()


class Migration(migrations.Migration):
    dependencies = [('core', '0011_blog_14_wpisow')]
    operations = [migrations.RunPython(dodaj, usun)]
