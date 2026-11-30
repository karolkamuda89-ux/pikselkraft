# Warunki współpracy – research rynku i propozycja dla Pikselkraft

Spisane 2026-11-21 na podstawie przeglądu polskich ofert, wzorów umów i regulaminów (źródła na końcu).
Większość źródeł to strony firm sprzedających te usługi – traktuj kwoty orientacyjnie.
**To nie jest porada prawna.** Gotową umowę / regulamin warto dać raz do przejrzenia prawnikowi (koszt jednorazowy, a potem używasz latami).

---

## 1. Ceny – jak wypadasz na tle rynku

### Wykonanie strony

| | Rynek: freelancer | Rynek: agencja | Pikselkraft |
|---|---|---|---|
| Strona-wizytówka | ok. 1 000–4 000 zł | 3 000–7 000 zł | **od 800 zł** |
| Strona firmowa (do ~10 podstron) | ok. 3 000–8 000 zł | 7 000–15 000 zł | **od 1 100 zł** |
| Strona z pełnym panelem | (zwykle wyceniana jak firmowa+) | | **od 1 700 zł** |
| Sklep / projekt indywidualny | 8 000–50 000 zł | | wycena indywidualna |
| Stawka godzinowa | 60–150 zł/h | 150–400 zł/h | – |

**Wniosek:** jesteś wyraźnie poniżej rynku – 2–4 razy taniej niż typowy freelancer, przy indywidualnym projekcie
(a nie gotowym szablonie), z panelem w Django i dobrą wydajnością. To mocny argument „na wejście”, ale:
- przy stałych klientach i portfolio (Sajgon, sole.pl, Szyby) masz podstawę, żeby **podnosić ceny co kilka projektów**,
- „od” w cenie jest ważne – realna wycena po rozmowie zwykle wyjdzie wyżej, i dobrze.

### Hosting i opieka (po starcie)

| | Rynek | Pikselkraft |
|---|---|---|
| Hosting małej strony | ok. 17–50 zł/mies. (często promocja w 1. roku, potem drożej); zwykły hosting rzadko uruchomi Django | **Hosting 35 / 32 / 30 zł/mies.** (mies. / pół roku / rok) |
| Domena .pl (odnowienie) | ok. 50–180 zł/rok (OVH ok. 59 zł netto) | w cenie Opieki |
| Opieka (kopie, monitoring, drobne zmiany) | agencje zwykle 150–400 zł/mies., najtańsze od 149–199 zł netto | **Opieka 90 / 85 / 80 zł/mies.** (rocznie 960 zł) |
| Rabat za rok z góry | ok. 15% | ok. 11–14% |

**Wniosek:** hosting w normie rynkowej, opieka mniej więcej o połowę tańsza niż u agencji – uczciwie i konkurencyjnie.

---

## 2. Jak inni układają warunki (co jest standardem)

### Wykonanie strony
- **Zaliczka przed startem** – standard. Spotykane schematy: 30% po podpisaniu → 40% po akceptacji projektu graficznego → 30% po odbiorze; albo 50% / 50%.
- **Limit poprawek** – w umowie zapisana liczba rund poprawek w cenie (zwykle 2–3) i stawka za kolejne / za nowe funkcje.
- **Odbiór** – termin na sprawdzenie strony (np. 7 dni); po jego upływie bez uwag strona jest uznana za odebraną
  (tzw. odbiór milczący – musi być jasno zapisany). Czasem odbiór „z drobnymi poprawkami do wykonania w X dni”.
- **Prawa autorskie** – przeniesienie majątkowych praw autorskich wymaga **formy pisemnej pod rygorem nieważności**
  (papier albo kwalifikowany podpis elektroniczny – zwykły mail czy „akceptuję” na stronie nie wystarczy).
  Umowa musi wymieniać **pola eksploatacji**; prawa przechodzą zwykle **dopiero po pełnej zapłacie**.
  Gotowe biblioteki / open source (u Ciebie Django, GSAP, czcionki) zostają na swoich licencjach – klient może z nich legalnie korzystać, ale ich nie „dostaje na własność”.
- **Odstąpienie / przerwanie współpracy** – na piśmie; umowa mówi, co dzieje się z wykonaną już pracą (płaci się za wykonaną część).

### Hosting i opieka
- **Czas nieokreślony + wypowiedzenie miesięczne** (najczęstsze), czasem minimum 3 miesiące; przy abonamencie rocznym – wypowiedzenie ze skutkiem na koniec opłaconego okresu.
- **Czas reakcji (SLA)** rozdzielony na awarie i zwykłe zmiany, np. awaria krytyczna do 8 h, średnia do 24 h, zmiany do 48 h (dni robocze).
- **Limit godzin pracy w miesiącu**, który **nie przechodzi** na kolejne miesiące; praca ponad limit płatna osobno.
- **Brak płatności** – opóźnienie nie rozwiązuje umowy, ale pozwala **zawiesić usługę** do zapłaty (często po przypomnieniu, np. 7 dni na dopłatę i odblokowanie).
- **Domena i dostępy** – kto jest abonentem domeny, kto ma dostęp do panelu i serwera; co klient dostaje po zakończeniu współpracy
  (kod Authinfo do przeniesienia domeny, kopia strony i bazy).
- **Dane osobowe (RODO)** – jeśli na Twoim serwerze są dane osób (formularz kontaktowy, konta klientów, zamówienia – jak w Sajgonie),
  Ty jesteś **podmiotem przetwarzającym**, a klient administratorem → potrzebna **umowa powierzenia przetwarzania danych (art. 28 RODO)**.
  Hostingodawcy i platformy (np. Shoper) dają taką umowę jako załącznik do regulaminu.

### Klienci jako „przedsiębiorcy na prawach konsumenta”
Jednoosobowa firma (JDG), która zamawia coś niezwiązanego zawodowo ze swoją działalnością (fryzjer zamawiający stronę),
może mieć część praw konsumenta. Przy umowie **zawartej na odległość** (mail, formularz, telefon) przysługuje wtedy
**14 dni na odstąpienie bez podania przyczyny** – chyba że klient **wyraźnie poprosił o start przed upływem 14 dni**
i potwierdził, że wie o utracie prawa po pełnym wykonaniu usługi. Przy odstąpieniu w trakcie płaci za wykonaną część.
→ Przy każdym zleceniu z JDG warto mieć od klienta mailowe potwierdzenie startu przed upływem 14 dni (formułka niżej).

---

## 3. Propozycja warunków Pikselkraft

### A. Wykonanie strony

| Temat | Propozycja | Dlaczego |
|---|---|---|
| Płatność | **30% zaliczki po akceptacji pierwszej wersji projektu, 70% przy odbiorze** | Zostawia Twój wyróżnik („płacisz dopiero, gdy zobaczysz projekt”), ale nie robisz całej strony bez grosza. Dziś na stronie jest „dwie części, pierwsza po akceptacji projektu” – do doprecyzowania kwot. |
| Projekt przed zapłatą | 1 wersja projektu strony głównej (makieta) bez zaliczki | Klient nic nie ryzykuje; Ty ryzykujesz najwyżej czas jednej makiety. |
| Poprawki | **2 rundy poprawek** projektu i **1 runda** po wdrożeniu w cenie; kolejne / nowe funkcje – wg stawki godzinowej (np. 100 zł/h) | Bez limitu poprawki potrafią ciągnąć się tygodniami. |
| Odbiór | Klient ma **7 dni** na sprawdzenie; brak uwag w tym czasie = odbiór | Termin realizacji (3–7 / 7–14 / 14–28 dni) liczy się od otrzymania materiałów. |
| Materiały | Teksty, zdjęcia, logo dostarcza klient (albo dokupuje „pomoc w tekstach”); termin realizacji biegnie od ich dostarczenia | Najczęstsza przyczyna opóźnień to brak materiałów od klienta. |
| Prawa autorskie | Przeniesienie majątkowych praw do projektu graficznego i kodu strony **po pełnej zapłacie**, umową na piśmie, z polami eksploatacji; biblioteki open source na ich licencjach | Wymóg prawa + Twoje zabezpieczenie przed brakiem zapłaty. |
| Portfolio | Prawo do pokazania strony w portfolio i dopisku „Projekt i wykonanie: Pikselkraft” w stopce (z linkiem) | Darmowa reklama + wzmianki, które widzą Google i czaty AI. |
| 30 dni poprawek | Błędy działania naprawiane bezpłatnie 30 dni od odbioru (to nie obejmuje nowych funkcji ani zmian treści) | Jasna granica między „błędem” a „nową prośbą”. |

**Formułka do maila przy kliencie JDG / zamówieniu zdalnym:**
> „Proszę o rozpoczęcie prac przed upływem 14 dni od zawarcia umowy. Wiem, że po pełnym wykonaniu usługi utracę prawo do odstąpienia od umowy.”

### B. Hosting i Opieka

| Temat | Propozycja |
|---|---|
| Okres | Abonament miesięczny, półroczny albo roczny, płatny z góry; przedłuża się automatycznie |
| Rezygnacja | W każdej chwili, **ze skutkiem na koniec opłaconego okresu** (bez zwrotu za niewykorzystane miesiące); przy płatności miesięcznej – wypowiedzenie miesięczne |
| Kopie zapasowe | Codziennie, przechowywane 30 dni (Cloudflare R2), w obu pakietach – **nie sprzedajemy hostingu bez kopii** |
| Czas reakcji | Awaria (strona nie działa): **do 8 h w dni robocze**; zmiany w Opiece: **do 2 dni roboczych** |
| Zmiany w Opiece | Do **30 min / mies.**, nie przechodzą na kolejne miesiące; więcej – wg stawki godzinowej |
| Domena | **Zawsze na dane klienta** (klient jest abonentem); w Opiece odnawiasz ją za niego |
| Brak płatności | Przypomnienie → po **14 dniach** od terminu zawieszenie strony (pokazuje komunikat), dane zostają; po **60 dniach** usunięcie (z wcześniejszym uprzedzeniem) |
| Koniec współpracy | Klient dostaje **kopię strony i bazy danych** oraz **kod Authinfo** do przeniesienia domeny – bezpłatnie, w ciągu 7 dni |
| RODO | Umowa powierzenia przetwarzania danych jako załącznik (gdy strona zbiera dane: formularz, konta, zamówienia) |
| Odpowiedzialność | Ograniczona do wysokości opłat za ostatnie 12 miesięcy; bez odpowiedzialności za awarie dostawców (Hetzner, Cloudflare, rejestrator domeny) poza Twoją kontrolą |
| Zmiana ceny | Z uprzedzeniem min. 30 dni, nie w trakcie opłaconego okresu |

### C. Do ustalenia przez Ciebie (zanim wpiszesz na stronę)
- [ ] **Brutto czy netto?** Czy jesteś płatnikiem VAT (albo działalność nierejestrowana / zwolnienie)? Na stronie musi być jasno, czy ceny zawierają VAT.
- [ ] Zaliczka: 30% po akceptacji projektu – czy inna proporcja?
- [ ] Stawka godzinowa za pracę ponad pakiet (propozycja: 100 zł/h).
- [ ] Liczba rund poprawek (propozycja: 2 projekt + 1 wdrożenie).
- [ ] Czy chcesz minimalny okres przy płatności miesięcznej (np. 3 miesiące)?

---

## 4. Co z tego wdrożyć na stronie (mogę zrobić)
1. Krótka sekcja „Jak współpracujemy” w oknie oferty: zaliczka, poprawki, odbiór, prawa autorskie, domena na klienta, co dostajesz przy rezygnacji.
2. Podstrona **„Warunki współpracy”** (regulamin usług) – link w stopce i przy formularzu kontaktowym.
3. Wzór **umowy o wykonanie strony** i **umowy powierzenia danych** jako dokumenty (do podpisu kwalifikowanym podpisem albo na papierze).

---

## Źródła
- Umowy o wykonanie strony: [creativa.legal](https://creativa.legal/umowa-o-wykonanie-strony-internetowej/), [STGU – umowa na stronę www](https://stgu.pl/dzieje-sie/art-umowa-na-strone-www.html), [prawodlabiznesu.eu](https://prawodlabiznesu.eu/umowa-na-wykonanie-strony-internetowej-co-musi-zawierac-i-jak-zabezpieczyc-swoje-interesy/), [rpms.pl](https://rpms.pl/umowa-na-wykonanie-strony-internetowej-co-powinna-zawierac/), [vsx.pl](https://vsx.pl/umowa-na-wykonanie-strony-internetowej-wazne-zapisy/), [wste.pl](https://wste.pl/umowa-na-wykonanie-strony-internetowej-co-powinien-zawierac-kontrakt/)
- Opieka i regulaminy: [zaopiekowanastrona.pl – regulamin](https://zaopiekowanastrona.pl/regulamin.html), [protectwp.pl – regulamin](https://protectwp.pl/regulamin/), [websimply.pl](https://websimply.pl/blog/opieka-nad-strona-abonament), [invisio.digital](https://invisio.digital/uslugi/opieka-utrzymanie/), [thenewlook.pl – SLA](https://thenewlook.pl/co-to-jest-sla-service-level-agreement/), [webmaker.com.pl](https://www.webmaker.com.pl/blog/ile-kosztuje-opieka-techniczna-strony-internetowej/), [bestproject.pl](https://www.bestproject.pl/uslugi/obsluga-stron-internetowych/), [noril.pl](https://noril.pl/blog/opieka-nad-strona-www-poradnik-2026)
- Hosting i domeny: [cyber_Folks – regulamin hostingu](https://cyberfolks.pl/wp-content/uploads/2024/06/regulamin-uslug-hostingowych-od-16_01_2024.pdf), [cyber_Folks – regulamin domen](https://cyberfolks.pl/wp-content/uploads/2025/01/regulamin-swiadczenia-uslug-rejestracji-i-utrzymania-domen-internetowych-od-09_01_2025.pdf), [WaWMedia – regulamin hostingu](https://www.lawinsider.com/pl/contracts/8HTGpRJ5mAx), [OVHcloud – domeny .pl](https://www.ovhcloud.com/pl/domains/tld/pl/), [hostingi.net](https://www.hostingi.net/ile-kosztuje-utrzymanie-strony/)
- Ceny stron: [snsolutions.pl](https://snsolutions.pl/blog/strony/ile-kosztuje-strona-internetowa-w-2026-kompletny-cennik-i-przewodnik), [robienastronie.pl](https://robienastronie.pl/blog/ile-kosztuje-strona-internetowa/), [seomantyczny.pl](https://seomantyczny.pl/ile-kosztuje-strona-internetowa-ceny-2026/), [iguanastudio.pl](https://iguanastudio.pl/blog/ile-kosztuje-strona-internetowa)
- Prawa konsumenta i RODO: [lejdis-marketing.pl – przedsiębiorca na prawach konsumenta](https://lejdis-marketing.pl/blog/przedsiebiorca-na-prawach-konsumenta-zwrot/), [peaceandlaw.pl](https://peaceandlaw.pl/odstapienie-od-umowy-przy-produktach-cyfrowych-poradnik/), [Shoper – umowa powierzenia](https://www.shoper.pl/umowa-powierzenia-przetwarzania-danych-osobowych), [gov.pl – wzór umowy powierzenia](https://www.gov.pl/attachment/546c574b-af4c-458f-8877-8d0b2a0a3eda)
