"""Strona /wycena/ – poradnik "Ile kosztuje strona internetowa?" w kafelkach, pod ruch z reklamy (grupa "Cena").

Kafelek: num (kolejnosc i id), title (naglowek z haczykiem), teaser (1 zdanie zapowiedzi), body (HTML – tekst
pisany tutaj, nie przez uzytkownika, wiec bezpieczny), w (waga szerokosci na komputerze: wieksza = szerszy kafelek),
next (numer kafelka, do ktorego prowadzi "Dalej").
Kafelek 1 jest otwarty od startu: ktos przyszedl z pytaniem o cene, wiec liczby musza byc widoczne od razu.
Statystyki odwiedzin (ktore kafelki, w jakiej kolejnosci, formularz) – model LandingVisit, panel admina.
"""

TILES = [
    {'num': 1, 'w': 3, 'next': None,
     'title': 'Ta sama strona może kosztować 800 albo 15 000 zł.',
     'teaser': 'Różnica zależy głównie od tego, kto ją robi. Porównaj trzy drogi:',
     # karta 1 ma osobny uklad (templates/core/_wycena_tile.html, feature): haczyk na gorze, ponizej porownanie czytane
     # od lewej do prawej, a na koncu "Wlasnie tak pracuje" z moimi cenami jako wniosek z porownania
     'body': '''
<ul class="g-prices">
  <li class="is-muted"><b>Kreator (np. Wix)</b><span>kilkaset zł co roku</span><small>Abonament, dopóki strona działa. Gotowy szablon bez planu, jak klient ma dojść do telefonu, a składasz go sam.</small></li>
  <li class="is-muted"><b>Agencja</b><span>3000–15 000 zł</span><small>Zespół i opiekun projektu. Ma sens przy dużych projektach, a za małą stronę zapłacisz więcej.</small></li>
  <li class="is-pick"><em>Najczęściej najlepszy wybór</em><b>Freelancer</b><span>800–4000 zł, płacisz raz</span>
    <ul class="checks"><li>strona pod Twoją firmę, a nie szablon</li><li>rozmawiasz z osobą, która ją robi</li><li>w cenie nie ma kosztów biura i opiekunów</li></ul></li>
  <li class="is-me"><em>Pikselkraft</em><b>Właśnie tak pracuję</b><span>od 800 zł</span><small>Wizytówka od 800 zł, firmowa od 1100 zł, pełny panel od 1700 zł. Płacisz po akceptacji projektu.</small>
    <a href="#kontakt" class="k-btn" data-cta="1">Policz moją stronę</a></li>
</ul>'''},

    {'num': 2, 'w': 1.25, 'next': 3,
     'title': 'Skąd różnica między 800 a 8000 zł?',
     'teaser': 'Większa część różnicy w cenie nie dotyczy wyglądu, tylko tego, co strona robi.',
     'body': '''
<p>Najwięcej zmieniają cztery rzeczy:</p>
<ul>
  <li><b>Liczba podstron.</b> Jedna strona z kontaktem to inna praca niż osobna podstrona dla każdej usługi.</li>
  <li><b>Panel do edycji.</b> Jeśli chcesz sam zmieniać cennik i zdjęcia, ktoś musi ten panel przygotować.</li>
  <li><b>Funkcje.</b> Zamówienia, rezerwacje terminów i płatności online to osobne systemy.</li>
  <li><b>Teksty i zdjęcia.</b> Gdy masz własne, płacisz mniej.</li>
</ul>
<p>Droższa strona nie musi być lepsza. Warto płacić za to, czego naprawdę będziesz używać.</p>'''},

    {'num': 3, 'w': 1, 'next': 4,
     'title': 'Za co płacisz co roku, gdy strona już działa',
     'teaser': 'Cena strony to nie wszystko. Policz też stałe opłaty.',
     'body': '''
<ul>
  <li><b>Domena</b> (adres strony): zwykle 50–150 zł rocznie. Pierwszy rok bywa tańszy, odnowienie droższe.</li>
  <li><b>Hosting</b> (serwer): dla małej strony zwykle 100–400 zł rocznie.</li>
  <li><b>Aktualizacje:</b> WordPress, motyw i wtyczki trzeba regularnie aktualizować, samemu albo w abonamencie opieki.</li>
  <li><b>Zmiany treści:</b> sam w panelu albo zlecane wykonawcy.</li>
</ul>
<p>Zanim podpiszesz umowę, zapytaj wprost, ile to wszystko kosztuje miesięcznie. U mnie hosting zaczyna się od 30 zł, a opieka razem z domeną od 80 zł miesięcznie.</p>'''},

    {'num': 4, 'w': 1.1, 'next': 5,
     'title': 'Kreator, WordPress czy kod od zera?',
     'teaser': 'Każde z tych rozwiązań jest dobre, tylko dla kogoś innego.',
     'body': '''
<ul>
  <li><b>Kreator</b> (np. Wix): najtaniej na start, ale abonament płacisz co miesiąc, a przeniesienie strony gdzie indziej jest trudne.</li>
  <li><b>WordPress:</b> dużo możliwości i łatwo znaleźć kogoś do pomocy. Wymaga aktualizacji.</li>
  <li><b>Kod od zera:</b> najszybsza strona, bez wtyczek do pilnowania. Dobry wybór przy nietypowych funkcjach, np. zamówieniach.</li>
</ul>
<p>Robię strony w obu ostatnich technologiach, więc żadnej nie muszę wciskać. Dłuższe porównanie: <a href="/blog/wordpress-czy-strona-od-zera/">WordPress czy strona od zera</a>.</p>'''},

    {'num': 5, 'w': 1.3, 'next': 6,
     'title': 'Na czym firmy najczęściej tracą pieniądze',
     'teaser': 'Cztery błędy, które zwykle wychodzą na jaw dopiero po kilku miesiącach.',
     'body': '''
<ul>
  <li><b>Domena zapisana na wykonawcę.</b> Przy rozstaniu trudno ją odzyskać, a razem z nią adres, który znają klienci.</li>
  <li><b>Cała kwota z góry,</b> zanim zobaczysz choćby projekt strony głównej.</li>
  <li><b>Brak panelu.</b> Każda zmiana ceny oznacza maila do wykonawcy i kolejną fakturę.</li>
  <li><b>Strona, której nie ma w Google,</b> bo nikt nie podpiął wizytówki ani Search Console.</li>
</ul>
<p>Dlatego u mnie domena jest zawsze na klienta, a pierwszą część płacisz dopiero po akceptacji projektu.</p>'''},

    {'num': 6, 'w': 1, 'next': 7,
     'title': '6 pytań, które warto zadać przed podpisaniem umowy',
     'teaser': 'Krótka lista, dzięki której unikniesz przykrych niespodzianek.',
     'body': '''
<ol>
  <li>Na kogo będzie zarejestrowana domena?</li>
  <li>Co dokładnie zmienię sam w panelu?</li>
  <li>Czy strona będzie dobrze działać na telefonie?</li>
  <li>Co wchodzi w podstawowe SEO?</li>
  <li>Ile kosztuje utrzymanie strony po pierwszym roku?</li>
  <li>Kiedy płacę i co się stanie, jeśli projekt mi się nie spodoba?</li>
</ol>
<p>Jeśli chcesz sprawdzić, jak takie zapisy wyglądają w praktyce, zajrzyj do mojego <a href="/wzor-umowy/">wzoru umowy</a>.</p>'''},

    {'num': 7, 'w': 1, 'next': 8,
     'title': 'Ile to trwa i co przygotować',
     'teaser': 'Samo kodowanie zajmuje najmniej czasu. Najdłużej czeka się na teksty.',
     'body': '''
<p>Licząc od otrzymania materiałów: wizytówka 3–7 dni, strona firmowa 7–14 dni, strona z pełnym panelem 14–28 dni.</p>
<p>Przygotuj:</p>
<ul>
  <li>logo, najlepiej w pliku SVG albo PNG,</li>
  <li>teksty o firmie i usługach (nie muszą być idealne),</li>
  <li>własne zdjęcia, bo działają lepiej niż zdjęcia z banków,</li>
  <li>dostęp do domeny, jeśli już ją masz,</li>
  <li>2–3 strony, które Ci się podobają, nawet z innej branży.</li>
</ul>'''},

    {'num': 8, 'w': 1.3, 'next': None,
     'title': 'Tak to wygląda u lokalnych firm',
     'teaser': 'Prawdziwe strony firm z okolicy, a nie szablony z katalogu.',
     'body': '''
<div class="g-cases">
  <a href="https://sajgonandrychow.pl/" target="_blank" rel="noopener"><img src="/static/img/realizacje/sajgon.webp" alt="Strona restauracji Sajgon Andrychów" loading="lazy" width="320" height="200"><span><b>Sajgon Andrychów</b> menu i zamówienia online</span></a>
  <a href="https://szybypleszew.pl/" target="_blank" rel="noopener"><img src="/static/img/realizacje/szyby-po.webp" alt="Strona firmy Auto Szyby Pleszew" loading="lazy" width="320" height="200"><span><b>Auto Szyby Pleszew</b> usługi, formularz, opinie z Google</span></a>
  <a href="https://sole.pl/" target="_blank" rel="noopener"><img src="/static/img/realizacje/sole.webp" alt="Strona sole.pl" loading="lazy" width="320" height="200"><span><b>sole.pl</b> strona z panelem</span></a>
</div>
<p>Wszystkie zrobiłem od zera, z wersją na telefon i podpiętą wizytówką Google. Więcej opisów znajdziesz w <a href="/realizacje/">realizacjach</a>.</p>'''},
]

# Wyglad kart (inspiracja: Project Scroll / Griflan Labs na awwwards): kolorowe karty-plakaty w rzedach o roznych
# szerokosciach, duza typografia zamiast zdjec, "zgiecie kartki" przy przewijaniu (CSS w templates/core/wycena.html).
# label = plakietka w rogu (nazwa tematu), theme = klasa koloru karty, visual = duzy napis/obraz (dekoracja, aria-hidden),
# w = szerokosc w rzedzie.
LOOK = {
    1: {'label': 'Ceny', 'theme': 'cream', 'visual': ''},
    2: {'label': 'Skąd różnice', 'theme': 'ember', 'w': 1.5, 'visual': '<span class="v-row"><small>800</small><i>→</i>8000</span><span class="v-cap">zł</span>'},
    3: {'label': 'Koszty po starcie', 'theme': 'green', 'w': 1, 'visual': '<span class="v-big">365</span><span class="v-cap">dni opłat</span>'},
    4: {'label': 'Technologia', 'theme': 'slate', 'w': 1, 'visual': '<span class="v-chips"><b>Wix</b><b>WordPress</b><b>&lt;/&gt;</b></span>'},
    5: {'label': 'Błędy', 'theme': 'lime', 'w': 1, 'visual': '<span class="v-big">4</span><span class="v-cap">błędy</span>'},
    6: {'label': 'Umowa', 'theme': 'cream', 'w': 1.6, 'visual': '<span class="v-big">6?</span><span class="v-cap">pytań przed umową</span>'},
    7: {'label': 'Czas', 'theme': 'ink', 'w': 1.5, 'visual': '<span class="v-big">3–28</span><span class="v-cap">dni</span>'},
    8: {'label': 'Realizacje', 'theme': 'photo', 'w': 1, 'visual': '<img src="/static/img/realizacje/hero/sajgon-d.webp" alt="" loading="lazy" width="640" height="400">'},
}
ROWS = [[2, 3, 4], [5, 6], [7, 8]]   # kafelek 1 (ceny) stoi nad rzedami na cala szerokosc
for _t in TILES:
    _t.update(LOOK[_t['num']])

TILE_NUMS = [t['num'] for t in TILES]
_titles = {t['num']: t['title'] for t in TILES}
for _t in TILES:
    _t['next_title'] = _titles.get(_t['next'], '')
_by_num = {t['num']: t for t in TILES}
FEATURE = _by_num[1]
TILE_ROWS = [[_by_num[n] for n in row] for row in ROWS]
