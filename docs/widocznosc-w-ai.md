# Widoczność w Google i czatach AI – lista kontrolna

Do odhaczania przy każdej stronie klienta (i przy własnej). Spisane 2026-11-18.

## Jak to działa (w skrócie)

Czaty (ChatGPT, Gemini, Perplexity, Claude) nie mają własnej listy polecanych firm – gdy klient pyta
„kto zrobi mi stronę w Pleszewie?”, czat **przeszukuje internet** i streszcza to, co znalazł:

- **ChatGPT** – głównie indeks **Binga**,
- **Gemini** – **Google** (także Mapy i wizytówki),
- **Perplexity** – własny indeks + Bing/Google.

Polecany jest ten, o kim **wiele niezależnych źródeł mówi to samo, konkretnie** (nazwa, miasto, czym się zajmuje, ceny, opinie).
Nikt nie może zagwarantować, że czat poleci daną firmę – można tylko mocno zwiększyć szanse. **Nie obiecujemy klientom miejsc w Google ani w czatach.**

Pewność:
- **pewne** – czaty korzystają z wyszukiwarek; wizytówka Google, opinie i spójne dane firmy działają (podstawa lokalnego SEO od lat),
- **mocne obserwacje** – konkretne odpowiedzi z liczbami i wzmianki w wielu miejscach zwiększają szansę na polecenie (firmy AI nie publikują dokładnych zasad),
- **eksperyment** – `llms.txt` (nie wiadomo, czy ktoś go czyta; kosztuje 5 minut).

---

## 1. Poza stroną (największy efekt – w dużej części robi klient)

- [ ] **Wizytówka Google** założona i zweryfikowana: kategoria, godziny, zdjęcia, opis z miastem i usługami, link do strony.
- [ ] **Opinie Google** – poprosić pierwszych klientów; najlepiej z konkretem („zamówienia online”, „szybka strona na telefon”). Odpowiadać na każdą.
- [ ] **Bing Places** (wizytówka w Bingu – z niej korzysta ChatGPT); da się zaimportować z Google.
- [ ] **Spójne dane (NAP)** wszędzie identyczne: nazwa, adres / miasto, telefon, e-mail, jedno zdanie „czym się zajmujemy”.
- [ ] **Katalogi firm**: Panorama Firm, pkt.pl, Oferteo / Fixly (usługi), branżowe katalogi klienta.
- [ ] **Media społecznościowe** (Facebook, Instagram, LinkedIn) z tymi samymi danymi i linkiem do strony.
- [ ] **Wzmianki z kontekstem**: lokalne portale, grupy, partnerzy, artykuły – nazwa firmy + miasto + usługa.

## 2. Treść na stronie

- [ ] **Jasno, kim jest firma i gdzie działa** – w zwykłym tekście (nie tylko na grafice / w animacji): nazwa, miasto, obszar.
- [ ] **Konkretne odpowiedzi na pytania klientów**, jedno–dwa zdania z liczbami: ile kosztuje, ile trwa, co jest w cenie, jak zamówić.
- [ ] **Ceny „od”** (jeśli klient się zgadza) – czat ma co zacytować; „wycena indywidualna” niczego nie mówi.
- [ ] **FAQ** – 8–10 prawdziwych pytań (te, które klient naprawdę słyszy przez telefon).
- [ ] **Podstrony lokalne** tylko z prawdziwą treścią (np. „Strony internetowe Kalisz” z realizacją z Kalisza) – bez kopiowania tego samego tekstu.
- [ ] **Realizacje / opinie** na stronie, z nazwą klienta i miastem.
- [ ] **Treść w HTML bez JavaScriptu** – część botów nie uruchamia skryptów (sprawdzić: podgląd źródła strony albo wyłączony JS).

## 3. Technicznie

- [ ] **Dane strukturalne (schema.org, JSON-LD)**: `LocalBusiness` / `ProfessionalService` / `Restaurant`… z adresem, telefonem,
      godzinami, `areaServed` (konkretne miasta), `priceRange`, ofertą (`OfferCatalog`), opiniami; `FAQPage` przy FAQ.
      Sprawdzić: https://validator.schema.org i Test wyników z elementami rozszerzonymi Google.
- [ ] **robots.txt** nie blokuje botów wyszukiwarek i AI: Googlebot, Bingbot, `OAI-SearchBot`, `GPTBot`, `ChatGPT-User`,
      `ClaudeBot`, `PerplexityBot` (chyba że klient świadomie nie chce trenowania modeli – wtedy blokujemy `GPTBot`,
      ale zostawiamy `OAI-SearchBot`, inaczej ChatGPT nie pokaże strony w wynikach).
- [ ] **sitemap.xml** + **Google Search Console** + **Bing Webmaster Tools** (zgłoszona mapa strony w obu).
- [ ] **llms.txt** w głównym katalogu: kilka linijek – kim jest firma, oferta z cenami, kontakt, najważniejsze podstrony.
- [ ] **Szybkość**: PageSpeed na telefonie (cel: zielone Core Web Vitals), HTTPS, wersja mobilna.
- [ ] **Tytuły i opisy** podstron z usługą i miastem; jeden `h1` na stronę.

## 4. Pomiar

- [ ] Raz w miesiącu te same pytania w ChatGPT, Perplexity, Gemini (np. „kto robi strony internetowe dla firm w Pleszewie?”,
      „[usługa klienta] [miasto]”) – zapisać, czy firma się pojawia i z jakiego źródła czat ją wziął.
- [ ] W statystykach strony: wejścia z `chatgpt.com`, `perplexity.ai`, `gemini.google.com`.
- [ ] Search Console / Bing Webmaster: na jakie zapytania strona się wyświetla.

## Argument sprzedażowy

„Robię stronę, którą znajdą nie tylko w Google, ale też czaty AI, w których klienci coraz częściej pytają o usługi:
dane strukturalne, odpowiedzi na pytania klientów, wizytówka i spójne dane firmy w sieci.”
(Bez obiecywania konkretnych pozycji.)
