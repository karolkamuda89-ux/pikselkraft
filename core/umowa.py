"""Wzor umowy o wykonanie strony internetowej – tresc w jednym miejscu.

Na jej podstawie powstaje podstrona /wzor-umowy/ (szablon core/umowa.html) oraz plik do pobrania
static/docs/wzor-umowy-pikselkraft.docx (scripts/wzor_umowy_docx.py – uruchomic po zmianie tresci).
Oparty na umowie dla restauracji Sajgon (wzor od prawnika) z poprawkami z 2026-11-21 – poprawki do przejrzenia przez prawnika.
[w nawiasach kwadratowych] = pola do uzupelnienia przy konkretnym kliencie.
"""

TITLE = 'Umowa zlecenia (wykonanie strony internetowej)'
LEAD = ('Wzór umowy, którą zawieram przy każdym projekcie. Zakres, terminy i kwoty uzupełniamy po rozmowie '
        'i wycenie – pola do uzupełnienia są w [nawiasach kwadratowych]. Umowę podpisujemy na piśmie '
        '(papierowo albo kwalifikowanym podpisem elektronicznym), bo wymaga tego przeniesienie praw autorskich.')

PARTIES = [
    'Zawarta w dniu [data] r. w [miejscowość] pomiędzy:',
    '[nazwa firmy] z siedzibą w [adres], NIP [NIP], reprezentowaną przez [imię i nazwisko], '
    'zwaną w treści umowy Zleceniodawcą,',
    'a Karolem Kamudą (Pikselkraft), [adres], zwanym w treści umowy Zleceniobiorcą,',
    'została zawarta umowa następującej treści:',
]

# Kazdy paragraf: tytul + lista ustepow; ustep to tekst albo (tekst, [punkty])
SECTIONS = [
    ('§ 1. Przedmiot umowy', [
        ('Zleceniobiorca zobowiązuje się do wykonania strony internetowej Zleceniodawcy w pakiecie [nazwa pakietu], zawierającej:', [
            '[elementy strony wg wyceny, np. podstrony, galeria, formularz kontaktowy, panel do edycji];',
            '[narzędzia wybrane w wycenie, np. blog, opinie Google, rezerwacje];',
            'wdrożenie strony na serwer wskazany w umowie.',
        ]),
        ('Jeżeli Strony uzgodnią opiekę nad stroną, Zleceniobiorca zobowiązuje się do opieki przez okres [12] miesięcy '
         'od dnia uruchomienia strony internetowej, obejmującej:', [
            'serwer i certyfikat SSL;',
            'domenę – zarejestrowaną na Zleceniodawcę (w pakiecie „Opieka”);',
            'codzienne kopie zapasowe strony i bazy danych;',
            'aktualizacje bezpieczeństwa;',
            'naprawę błędów strony;',
            'drobne zmiany w treści do [30 minut] miesięcznie (niewykorzystany czas nie przechodzi na kolejny miesiąc).',
        ]),
        ('W okresie opieki Zleceniobiorca zobowiązuje się do prowadzenia prac serwisowych i usuwania awarii, w tym do:', [
            'usunięcia awarii uniemożliwiającej działanie strony w jak najkrótszym terminie, nie dłużej niż w ciągu [24] godzin;',
            'wykonania zmian, o których mowa w ust. 2, w ciągu [3] dni roboczych od zgłoszenia.',
        ]),
        'Zleceniobiorca nie odpowiada za przerwy w działaniu strony wynikające z awarii usług podmiotów trzecich '
        '(w szczególności dostawcy serwera, rejestratora domeny, operatora płatności), zobowiązuje się jednak '
        'niezwłocznie podjąć działania w celu przywrócenia działania strony.',
        'Po zakończeniu okresu opieki, na wniosek Zleceniodawcy, Zleceniobiorca w terminie 7 dni przekaże Zleceniodawcy '
        'kopię strony i bazy danych oraz kod umożliwiający przeniesienie domeny do innego operatora (AuthInfo). '
        'Dalsza opieka może być świadczona na podstawie odrębnej umowy.',
    ]),
    ('§ 2. Obowiązki Zleceniodawcy', [
        ('Zleceniodawca zobowiązuje się do:', [
            'dostarczenia materiałów graficznych, tekstów i treści niezbędnych do wykonania zlecenia;',
            'założenia i prowadzenia kont w usługach zewnętrznych potrzebnych stronie (np. operatora płatności), '
            'przy czym związane z nimi formalności i opłaty leżą po stronie Zleceniodawcy;',
            'współpracy ze Zleceniobiorcą i dokonywania niezbędnych ustaleń dotyczących przedmiotu zlecenia.',
        ]),
        'Zleceniodawca zobowiązuje się do przekazania materiałów w terminie określonym w § 4 ust. 2.',
        'Zleceniodawca zobowiązuje się do odbioru przedmiotu zlecenia lub zgłoszenia poprawek w terminie 5 dni roboczych '
        'od dnia przekazania informacji o wykonaniu przedmiotu zlecenia. Brak zgłoszenia poprawek w tym terminie oznacza '
        'odbiór przedmiotu zlecenia. W ramach wynagrodzenia Zleceniobiorca uwzględni dwie rundy poprawek; zmiany '
        'wykraczające poza zakres określony w § 1 ust. 1 wymagają odrębnego uzgodnienia.',
    ]),
    ('§ 3. Prawa autorskie', [
        'Zleceniobiorca oświadcza, że przysługują mu autorskie prawa majątkowe i osobiste do strony internetowej '
        '(dalej: „Utwór”) oraz uprawnienie do wykonywania praw zależnych.',
        ('Zleceniobiorca przenosi na Zleceniodawcę autorskie prawa majątkowe do Utworu i jego części na wszystkich '
         'znanych w chwili zawarcia umowy polach eksploatacji, w szczególności:', [
            'utrwalanie i zwielokrotnianie Utworu dowolną techniką, w tym cyfrową;',
            'obrót oryginałem albo egzemplarzami, na których Utwór utrwalono;',
            'publiczne udostępnianie Utworu w taki sposób, aby każdy mógł mieć do niego dostęp w miejscu i czasie '
            'przez siebie wybranym, w tym w sieci Internet;',
            'wprowadzanie do pamięci komputera, sieci komputerowych i baz danych;',
            'wykorzystanie do tworzenia innych utworów oraz opracowań na potrzeby działań informacyjnych, '
            'reklamowych i marketingowych Zleceniodawcy.',
        ]),
        'Przeniesienie następuje bez ograniczeń czasowych i terytorialnych, w zakresie dozwolonym przepisami prawa, '
        'z chwilą zapłaty wynagrodzenia określonego w § 6 ust. 3.',
        'Po przeniesieniu praw Zleceniodawca może przenosić je na inne podmioty lub udzielać licencji bez zgody '
        'Zleceniobiorcy, w tym w zakresie praw zależnych.',
        'Przeniesienie nie obejmuje ogólnodostępnych bibliotek i narzędzi programistycznych udostępnianych na licencjach '
        'otwartych (np. Django), z których korzysta strona; Zleceniodawca może z nich korzystać na zasadach tych licencji.',
        'Zleceniobiorca ma prawo zamieścić informację o wykonaniu strony w swoim portfolio oraz w stopce strony '
        '(np. „Projekt i wykonanie: Pikselkraft”).',
    ]),
    ('§ 4. Terminy', [
        'Zlecenie będzie wykonywane od dnia [data].',
        'Zleceniodawca zobowiązuje się do przekazania niezbędnych materiałów i informacji w terminie 14 dni od dnia '
        'podpisania umowy.',
        'Zleceniobiorca zobowiązuje się do przekazania przedmiotu umowy w terminie [liczba] dni od dnia przekazania '
        'kompletnych materiałów.',
        'Opieka, o której mowa w § 1 ust. 2 i 3, będzie wykonywana przez okres [12] miesięcy od dnia uruchomienia '
        'strony internetowej.',
    ]),
    ('§ 5. Ustalenia', [
        'Szczegółowe zasady wykonywania zlecenia Strony uzgadniają ustnie lub drogą elektroniczną (na adresy e-mail '
        'wskazane w § 7).',
    ]),
    ('§ 6. Wynagrodzenie', [
        'Za wykonanie strony, o której mowa w § 1 ust. 1, Zleceniodawca zapłaci wynagrodzenie ryczałtowe w kwocie [kwota] zł.',
        'Za opiekę, o której mowa w § 1 ust. 2 i 3, Zleceniodawca zapłaci wynagrodzenie w kwocie [kwota] zł za [okres].',
        'Za przeniesienie autorskich praw majątkowych Zleceniodawca zapłaci wynagrodzenie w kwocie [kwota] zł.',
        'Wynagrodzenie jest płatne w terminie [15] dni od dnia akceptacji przedmiotu umowy, przelewem na rachunek '
        'bankowy Zleceniobiorcy wskazany w umowie.',
    ]),
    ('§ 7. Kontakt', [
        'Korespondencja elektroniczna do Zleceniodawcy będzie kierowana na adres e-mail: [e-mail]; osobą odpowiedzialną '
        'za wykonanie umowy ze strony Zleceniodawcy jest [imię i nazwisko], tel. [telefon].',
        'Korespondencja elektroniczna do Zleceniobiorcy będzie kierowana na adres e-mail: [e-mail]; osobą odpowiedzialną '
        'za wykonanie umowy ze strony Zleceniobiorcy jest Karol Kamuda, tel. [telefon].',
    ]),
    ('§ 8. Poufność i dane osobowe', [
        'Zleceniobiorca zobowiązuje się do zachowania w tajemnicy informacji o działaniach podejmowanych w ramach umowy.',
        'Dane osobowe Stron są przetwarzane w celu realizacji umowy, zgodnie z obowiązującymi przepisami.',
        'Jeżeli strona internetowa przetwarza dane osobowe (np. formularz kontaktowy, konta klientów, zamówienia), '
        'a Zleceniobiorca utrzymuje ją na swoim serwerze, Strony zawierają odrębną umowę powierzenia przetwarzania '
        'danych osobowych, o której mowa w art. 28 RODO.',
    ]),
    ('§ 9. Podwykonawcy', [
        'Zleceniobiorca nie może powierzyć wykonania czynności objętych umową osobom trzecim bez pisemnej zgody '
        'Zleceniodawcy. Nie stanowi powierzenia korzystanie z usług dostawców serwera, kopii zapasowych i domeny, '
        'niezbędnych do utrzymania strony.',
    ]),
    ('§ 10. Postanowienia końcowe', [
        'Zleceniobiorca wykonuje zlecenie samodzielnie, z należytą starannością, bez bezpośredniego nadzoru Zleceniodawcy.',
        'Umowa nie rodzi skutków w zakresie uprawnień pracowniczych wynikających ze stosunku pracy.',
        'Umowę sporządzono w dwóch jednobrzmiących egzemplarzach, po jednym dla każdej ze Stron.',
    ]),
]



def sections():
    """Paragrafy w postaci wygodnej dla szablonu i generatora .docx: [(tytul, [{'text', 'points'}])]."""
    return [(title, [{'text': it[0], 'points': it[1]} if isinstance(it, tuple) else {'text': it, 'points': []}
                     for it in items]) for title, items in SECTIONS]


NOTE = ('Wzór ma charakter informacyjny i nie stanowi oferty. Ostateczną treść umowy ustalamy indywidualnie '
        'dla każdego projektu.')
