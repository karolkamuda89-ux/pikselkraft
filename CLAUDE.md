# Pikselkraft – strona-wizytówka Karola (kontekst projektu)

## Kim jest klient (to strona Karola)
Karol Kamuda – student, freelancer, robi strony internetowe dla małych firm. Marka: **Pikselkraft**, domena
**pikselkraft.pl** (OVH). W sekcji "O mnie" przedstawia się jako Karol Kamuda. Tel. 531 210 548.
Rozmowa, teksty na stronie i komentarze w kodzie po polsku.

## Cel strony
Interaktywna strona z efektem "wow", która pokazuje umiejętności Karola i prowadzi do kontaktu.
Klienci docelowi: lokalne małe firmy (warsztaty, usługi, nieruchomości, gabinety) – często wchodzą z telefonu.

## Wybrana koncepcja: A – "Pikselowa kuźnia"
- **Hero (zrealizowane inaczej):** zamiast pikseli układających się w napis jest historia w 5 scenach
  (rakieta -> budowa strony -> planety = pakiety -> flagi = realizacje -> baza z kontaktem): `static/js/story.js`,
  dane scen w `core/scenes.json`. Wersja z pikselami (hero.js + prototyp) przeniesiona do
  `projekty/_archiwum/pikselkraft-rozsypanka/` – nie wracać do niej bez prośby Karola.
- **Portfolio:** Auto Szyby Pleszew z suwakiem "przed / po" (stara strona vs nowa, przeciągany);
  makiety telefonu/laptopa obracające się w 3D przy przewijaniu.
- **Interaktywny kalkulator wyceny:** klient zaznacza potrzeby (panel CMS, języki, sklep…), cena "od"
  zmienia się na żywo, wynik idzie do formularza kontaktowego.
- **Przejścia między sekcjami:** "pikselowe rozpuszczanie".

## Zasady (ważne)
1. Efekty opowiadają historię marki (piksele + rzemiosło), nie są ozdobnikami.
2. Szybkość i telefon: płynnie na zwykłym telefonie; na słabych urządzeniach i przy
   `prefers-reduced-motion` strona się upraszcza. Bez ciężkich bibliotek 3D (bez Three.js).
3. Każdy efekt prowadzi do kontaktu (CTA "Napisz do mnie" / kalkulator -> formularz).

## Technologia
- **Django** (jak w projekcie Auto Szyby: C:\Users\karol\Desktop\projekty\szybypleszew – formularz z ochroną
  antyspamową, wysyłka maili SMTP z portem 587/STARTTLS bo Hetzner blokuje 465, deploy, sitemap) –
  formularz kontaktowy, kalkulator, blog w przyszłości.
- **GSAP + ScrollTrigger** (animacje sterowane przewijaniem) + płynne przewijanie (np. Lenis).
- Efekt pikseli: własny kod na canvas 2D.
- Hosting: serwer Hetzner 2.28.13.47 (Ubuntu 24.04, ARM; `ssh -i ~/.ssh/fbbot_ed25519 root@2.28.13.47`),
  nginx + certbot już są (działa tam szybypleszew.pl oraz api.pikselkraft.pl dla bota).
  DNS pikselkraft.pl, www i api -> 2.28.13.47 ustawione w OVH. HTTPS dla pikselkraft.pl i www jeszcze nie.

## Ustalenia domyślne
- Ceny "od" widoczne: landing od 800 zł, strona firmowa od 1100 zł, strona z panelem CMS od 1700 zł (podniesione o 100 zł 2026-11-30),
  sklep – wycena indywidualna. Każdy projekt: indywidualny projekt graficzny, responsywność, podstawowe SEO,
  pomoc przy wdrożeniu, 30 dni poprawek; płatność w 2 częściach, pierwsza dopiero po akceptacji pierwszej wersji.
- Portfolio: Auto Szyby Pleszew (szybypleszew.pl, przed/po: stara strona szybypleszew.pl sprzed przebudowy –
  bardzo stara, bez wersji mobilnej i HTTPS), sole.pl (biuro nieruchomości Teneryfa/Polska, panel do ofert),
  Chata Górska (obiekt noclegowy, tylko zrzuty – strona offline; kod github.com/karolkamuda89-ux/chatagorska.pl),
  miejsce na przyszły sklep demo (Karol nie ma jeszcze sklepu w portfolio – nie twierdzić, że ma).
- E-mail: kontakt.pikselkraft@gmail.com (skrzynki w domenie pikselkraft.pl nie ma – nie podawać kontakt@pikselkraft.pl).
- Nigdy nie obiecywać pozycji w Google.

## Plan pracy
1. ~~Prototyp hero~~ – zastąpiony historią ze scenami (zrobione).
2. Treści (o mnie, oferta, proces, realizacje) – propozycje do poprawienia przez Karola.
3. Wszystkie sekcje i animacje.
4. Wdrożenie na pikselkraft.pl (certbot dla pikselkraft.pl + www), testy na telefonie, optymalizacja.
