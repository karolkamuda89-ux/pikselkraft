# Plan SEO – pikselkraft.pl

Spisane 2026-11-21. Uzupełnia [widocznosc-w-ai.md](widocznosc-w-ai.md) (czaty AI) – tu: Google i Bing.
**Nie obiecujemy klientom ani sobie konkretnych pozycji** – robimy to, co realnie zwiększa szanse.

## Co pokazał research

- **Lokalnie konkurencja jest słaba.** Na „strony internetowe Andrychów” nie wychodzi żadne lokalne studio –
  głównie katalogi (Oferteo) i jedno zewnętrzne studio, które wymienia Andrychów w obszarze działania.
  W Wadowicach, Kętach i Kozach pojedyncze firmy, też głównie w katalogach (Oferteo, Useme, Clutch).
- **Podstrony miast: tylko z własną treścią.** Szablon z podmienioną nazwą miasta Google traktuje jak spam
  („doorway pages”). Bezpieczny model: kilka mocnych stron z lokalną treścią (realizacje, typy firm, lokalne pytania)
  + jedna strona „Obszar działania” dla reszty miejscowości.
- **Wizytówka Google bez adresu** jest standardem dla firm, które dojeżdżają do klienta: adres ukryty,
  obszar działania do 20 miejscowości.

## Mapa fraz → strony (zrobione w kodzie)

| Fraza (intencja) | Strona |
|---|---|
| strony internetowe Andrychów / tworzenie stron Andrychów | `/strony-internetowe-andrychow/` (Sajgon jako lokalna realizacja, Inwałd, wsie gminy) |
| strony internetowe Wadowice | `/strony-internetowe-wadowice/` (noclegi, gastronomia, wersja językowa) |
| strony internetowe Kęty | `/strony-internetowe-kety/` (firmy B2B, katalog produktów) |
| strony internetowe Kozy | `/strony-internetowe-kozy/` (fachowcy, wizytówka, galeria) |
| strony internetowe Bielsko-Biała / Oświęcim / Zator / Kalwaria… | `/obszar-dzialania/` (bez osobnych podstron – za mało unikalnej treści) |
| ile kosztuje strona internetowa / cennik stron | `/cennik/` (pakiety, narzędzia, hosting i opieka, FAQ o cenie) |
| strona dla restauracji z zamówieniami online | `/strona-dla-restauracji/` (realna realizacja: Sajgon) |
| pytania: ile trwa, kiedy płacę, do kogo należy strona… | `/pytania/` (FAQ – też dla czatów AI) |
| realizacje / portfolio | `/realizacje/` (opisy 4 projektów) |
| marka: Pikselkraft, Karol Kamuda | strona główna |

## Technicznie (zrobione)

- Tytuły i opisy każdej strony z usługą i miejscowością; jeden `h1` na stronę.
- Dane strukturalne (schema.org): firma (`ProfessionalService`) z obszarem działania, pakietami i cenami
  na każdej stronie; na podstronach okruszki (`BreadcrumbList`), FAQ (`FAQPage`), na stronach miast usługa w mieście (`Service`).
- `sitemap.xml` ze wszystkimi stronami, `robots.txt` z wpuszczonymi botami AI (OAI-SearchBot, GPTBot, ClaudeBot, PerplexityBot),
  `llms.txt` z opisem oferty.
- Linkowanie wewnętrzne: stopka (Oferta / Okolica / Kontakt), „O mnie” na stronie głównej linkuje do miast,
  strony miast linkują do siebie nawzajem, cennika i realizacji.
- Szybkość, wersja na telefon i treść w HTML (bez JavaScriptu) – zrobione wcześniej.

## Do zrobienia przez Ciebie (poza stroną) – to daje najwięcej lokalnie

1. **Wizytówka Google** (najważniejsze): kategoria „Projektant stron internetowych”, adres ukryty, obszar:
   Andrychów, Wadowice, Kęty, Kozy, Bielsko-Biała, Oświęcim, Kalwaria Zebrzydowska, Zator, Porąbka, Wieprz
   (+ wsie gminy Andrychów). Opis z usługami, godziny, zdjęcia realizacji, link do strony, co jakiś czas wpis (np. nowa realizacja).
2. **Opinie Google** od Sajgonu, Szyb, sole.pl, Chaty – najlepiej z konkretem („zamówienia online dla restauracji”).
3. **Stopki stron klientów**: „Projekt i wykonanie: Pikselkraft” z linkiem – Sajgon do `/strony-internetowe-andrychow/`,
   pozostałe do strony głównej. To najcenniejsze lokalne linki, jakie możesz mieć.
4. **Bing Places** (import z Google) i **Bing Webmaster Tools** – z Binga korzysta ChatGPT.
5. **Google Search Console**: dodać domenę, wysłać `/sitemap.xml`, sprawdzać, na jakie frazy strona się wyświetla.
6. **Katalogi** z identycznymi danymi (nazwa, telefon, e-mail, miejscowość): Panorama Firm, pkt.pl, Oferteo, Useme, Facebook.
7. **Zdjęcie do udostępniania** `static/img/og-image.jpg` (1200×630) – podgląd linku na Facebooku/Messengerze.

## Treści na później (co 1–2 miesiące jedna – tylko z realnej wiedzy)

- Studium przypadku Sajgonu: jak restauracja przeszła na własne zamówienia online (bez liczb, których nie mamy).
- „Strona-wizytówka czy strona firmowa – co wybrać” (porównanie pakietów na przykładach).
- „Ile kosztuje utrzymanie strony” (domena, hosting, opieka – liczby z cennika).
- Nowa podstrona miasta **tylko**, gdy będzie stamtąd realizacja lub klient (np. Bielsko-Biała po pierwszym projekcie).

## Pomiar

- Search Console / Bing Webmaster: wyświetlenia i kliknięcia na frazy z tabeli wyżej – raz w miesiącu.
- Ręcznie: wyszukać „strony internetowe Andrychów / Wadowice / Kęty / Kozy” w trybie incognito.
- Czaty AI: raz w miesiącu te same pytania (lista w widocznosc-w-ai.md).

## Źródła researchu
- Lokalne wyniki: [Oferteo – projektowanie stron Bielsko-Biała](https://www.oferteo.pl/projektowanie-stron-internetowych/bielsko-biala), [Oferteo – Oświęcim](https://www.oferteo.pl/projektowanie-stron-internetowych/oswiecim), [NevStudio (Wadowice) w Oferteo](https://www.oferteo.pl/nevstudio/firma/3561132), [Exponet (Kozy) w Clutch](https://clutch.co/profile/exponet), [wykonawca z Kęt w Useme](https://useme.com/pl/roles/contractor/codetail,412246/)
- Strony miast vs doorway pages: [richwoodmarketing.com](https://richwoodmarketing.com/blog/doorway-pages-vs-location-pages/), [webolific.co.uk](https://webolific.co.uk/guides/do-i-need-location-pages-for-seo/), [flento.io](https://www.flento.io/blog/location-pages-local-seo), [localseobot.com](https://www.localseobot.com/blog/location-page-template/), [blckalpaca.at – lokalne landing page](https://blckalpaca.at/pl/baza-wiedzy/seo-geo/pozycjonowanie-lokalne-podstawy-i-czynniki-rankingowe/lokalne-landing-page-jak-tworzyc-strony-lokalizacji), [ranktracker.com – duplikaty w lokalnym SEO](https://www.ranktracker.com/pl/blog/when-is-duplicate-content-acceptable-for-local-seo-google-explanation/)
- Wizytówka bez adresu: [dreamhost.com – lokalne SEO bez fizycznego adresu](https://www.dreamhost.com/blog/pl/sukces-lokalnego-seo-dla-firm-bez-fizycznego-adresu-ostateczny-plan-dziaania-pl/)
