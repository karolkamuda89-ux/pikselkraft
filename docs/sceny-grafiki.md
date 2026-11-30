# Historia „Rakieta” – lista grafik i prompty

Pięć przystanków podróży rakiety. Rakieta to **aktor** (jeden plik we wszystkich scenach), reszta to **scenografia** (osobna dla każdej sceny).
Gotowe pliki wrzucasz do `static/img/sceny/` i układasz w trybie edycji: `http://127.0.0.1:8000/?edycja=1`.

## Zasady spójności (najważniejsze)

1. **Światło zawsze z lewej u góry**, ciepłe, pomarańczowe (kolor marki), cienie chłodne, prawie czarne.
2. **Ta sama „kamera”**: widok lekko z dołu, obiektyw jak w filmie (35 mm), dużo czerni i przestrzeni.
3. **Rakietę generujesz raz** i wybierasz najlepszą wersję. W pozostałych scenach jej nie generujemy.
4. **Każdą warstwę generujesz osobno**: obiekty (rakieta, platforma, flaga, księżyce) na jednolitym tle → wycięcie do PNG; tła mogą zostać prostokątne.
5. Gdy pierwszy obraz Ci się spodoba, **użyj go jako referencji stylu** dla kolejnych:
   - Midjourney: dopisz na końcu `--sref <link do tego obrazu>`,
   - ChatGPT: wgraj obraz i napisz „w dokładnie takim samym stylu, świetle i kolorystyce”.

### Wspólna końcówka promptu (doklejasz do każdego)

```
cinematic photorealistic, deep space darkness, warm orange rim light from the upper left (#ff9d42), cool near-black shadows, subtle film grain, low camera angle, 35mm lens, high detail
```

### Obiekty do wycięcia (rakieta, platforma, flaga, księżyce…)

- **ChatGPT**: dopisz `transparent background, PNG` – często od razu daje przezroczyste tło.
- **Midjourney**: dopisz `isolated on a plain solid white background, no shadow on the ground` i wytnij tło w **remove.bg** albo **Photopea** (darmowe).
- Format: PNG, min. **2000 px** w dłuższym boku, obiekt cały, nieucięty, z marginesem.

### Tła

- Format: JPG lub WebP, **3840 × 2160** (albo min. 2560 × 1440), proporcje 16:9.
- Midjourney: `--ar 16:9 --style raw`.
- Zostaw **pustą przestrzeń po lewej stronie** – tam stoi duży napis.

---

## Aktor: rakieta (wspólna dla wszystkich scen)

Rakieta musi mieć **wyraźne części**, bo po najechaniu na nie pojawiają się opisy (scena 2).

| Plik | Co to | Prompt (+ wspólna końcówka) |
|---|---|---|
| `rakieta.png` | rakieta stojąca, pionowo, bez płomienia | `a sleek modern rocket standing upright on four landing legs, white and graphite hull with warm orange accent stripes, a round glowing cockpit window near the top, a small antenna dish below the nose cone, two side fuel tanks with visible panel seams, three engine nozzles at the bottom, full rocket visible, side view slightly from below` |
| `plomien.png` | płomień z dysz (osobno, dokładamy w locie) | `bright rocket engine exhaust flame pointing straight down, white-hot core fading to orange and transparent edges, isolated, no rocket` |

Części rakiety = części strony (opisy po najechaniu):

| Część rakiety | Część strony |
|---|---|
| czubek | pierwsze wrażenie: projekt i nagłówek |
| okienko kokpitu | panel do samodzielnej edycji treści |
| zbiorniki paliwa | baza danych: oferty, zdjęcia, wiadomości z formularza |
| silniki | szybkość: serwer i optymalizacja |
| antena | Google: SEO i wizytówka |
| poszycie | wersja na telefon i bezpieczeństwo (HTTPS) |

---

## Scena 1 – Start z Ziemi: „wystrzel zasięg swojej firmy”

| Plik | Co to | Prompt |
|---|---|---|
| `s1-tlo.jpg` | niebo o zmierzchu nad horyzontem Ziemi | `wide view of Earth horizon at dusk seen from a desert launch site, deep blue to orange sky gradient, first stars appearing, empty space on the left side` |
| `s1-platforma.png` | wieża startowa (wycięta) | `rocket launch tower and steel launch platform, industrial, empty, no rocket, side view` |
| `s1-dym.png` | kłęby dymu przy starcie (wycięte) | `huge billowing white and grey rocket launch smoke clouds spreading sideways at ground level, lit warm orange from below` |

## Scena 2 – Pierwsza planeta: „zbudowana jak dobra strona”

| Plik | Co to | Prompt |
|---|---|---|
| `s2-tlo.jpg` | niebo obcej planety | `alien planet sky, dark space with a huge ringed planet low on the horizon, faint nebula, empty space on the left side` |
| `s2-grunt.png` | powierzchnia (wycięty górny brzeg) | `rocky rust-orange alien ground, foreground terrain strip with small rocks and craters, wide panoramic, flat horizon line` |

Rakieta: `rakieta.png` stoi na gruncie. Opisy części pokazujemy kodem po najechaniu.

## Scena 3 – Planeta z księżycami: „każda misja ma inny cel”

| Plik | Co to | Prompt |
|---|---|---|
| `s3-tlo.jpg` | gwiazdy i mgławica | `deep space starfield with a soft dark orange nebula, empty space on the left side` |
| `s3-planeta.png` | duży gazowy olbrzym (wycięty) | `giant gas planet with swirling amber and dark brown bands, isolated, full sphere` |
| `s3-ksiezyc-1.png`, `-2`, `-3` | trzy różne księżyce (wycięte) | `small rocky moon, grey with craters` / `small icy moon, pale blue-white` / `small volcanic moon with glowing orange cracks` |

Księżyce = pakiety (wizytówka / strona firmowa / strona z panelem). Po najechaniu: co zawiera pakiet i cena.

## Scena 4 – Planeta z flagami: „tu już wylądowaliśmy”

| Plik | Co to | Prompt |
|---|---|---|
| `s4-tlo.jpg` | niebo z Ziemią w oddali | `lunar landscape sky, small blue Earth visible in the distance, black space, empty space on the left side` |
| `s4-grunt.png` | szara, księżycowa powierzchnia (wycięty górny brzeg) | `grey lunar regolith ground with footprints and small craters, wide panoramic foreground strip` |
| `flaga.png` | jedna flaga na maszcie (wycięta, gładki materiał) | `a single flag on a metal pole planted in the ground, plain blank off-white fabric slightly waving, no logo, no text` |

Na flagach kodem wypiszemy nazwy realizacji (Auto Szyby, sole.pl, Chata Górska); kliknięcie otwiera podgląd projektu.

## Scena 5 – Baza: „gotowy do startu?”

| Plik | Co to | Prompt |
|---|---|---|
| `s5-tlo.jpg` | baza na planecie nocą | `night view of a small futuristic launch base on an alien planet, warm work lights, starry sky, empty space on the left side` |
| `s5-wieza.png` | wieża tankowania z wężem (wycięta) | `fueling tower with a flexible fuel hose and service arm, industrial, lit by warm orange lamps, side view` |

Rakieta stoi przy wieży, odliczanie i przycisk „Odpal misję” robimy kodem.

---

## Kolejność pracy

1. **Najpierw rakieta** (`rakieta.png`) – od niej zależy wszystko. Wygeneruj kilka wersji, wybierz najlepszą i pokaż ją, zanim zrobisz resztę.
2. Potem **jedno tło** (np. `s2-tlo.jpg`) jako wzór stylu dla pozostałych (`--sref`).
3. Reszta warstw scena po scenie.
4. Wycięcie obiektów (remove.bg / Photopea) → PNG z przezroczystością.
5. Pliki do `static/img/sceny/` → ułożenie w trybie edycji.

---

## Obróbka grafik (zrobione 2026-11-17)

Skrypt: `scripts/obrobka_grafik.py` (wymaga: `pip install "rembg[cpu]" pillow numpy scipy`; poza `requirements.txt` strony).

- **Real-ESRGAN** (model `realesrgan-x4plus`, 4×) dla: rakieta, s1-platforma, flaga, s5-wieza, s3-planeta, s3-ksiezyc-1/2/3, s2-grunt
  – twarde krawędzie i faktury wychodzą ostrzej.
- **Lanczos + wyostrzenie** dla: wszystkich teł (s1–s5), s1-dym, plomien
  – ESRGAN usuwał drobne gwiazdy jako szum, mgławicę robił „malowaną”, a w dym wstawiał skalistą fakturę.

```bash
# 1) powiększenie 4x (Real-ESRGAN ncnn-vulkan, z folderu programu):
projekty/narzedzia/realesrgan/realesrgan-ncnn-vulkan.exe -i grafiki-surowe -o x4 -n realesrgan-x4plus -f png
# 2) obróbka z plików 4x (obiekty):
SKALA=4 python scripts/obrobka_grafik.py x4 static/img/sceny rakieta s1-platforma flaga s5-wieza s3-planeta s3-ksiezyc-1 s3-ksiezyc-2 s3-ksiezyc-3 s2-grunt
# 3) obróbka z surowych (tła, dym, płomień):
python scripts/obrobka_grafik.py pikselkraft_zdjecia/grafiki-surowe static/img/sceny s1-tlo s2-tlo s3-tlo s4-tlo s5-tlo s1-dym plomien
# podgląd wyników na szachownicy:
python scripts/podglad_grafik.py static/img/sceny podglad.png
```

### Dodane później (2026-11-18)
- `s2-astronauta.webp` – ze źródła `pikselkraft_zdjecia/grafiki-surowe/astronauta-zrodlo.webp` (szachownica wtopiona w obraz, nie prawdziwa przezroczystość):
  wycięcie `cut()` + `trim()` z `obrobka_grafik.py`, potem ocieplenie i przygaszenie kolorów (R×0,93 G×0,86 B×0,78), żeby biały kombinezon pasował do światła planety.
- `s2-mgla.webp`, `s2-mgla-ciemna.webp` – kopie `s1-dym-a(-ciemny).webp` w rdzawym odcieniu (R×1,04 G×0,88 B×0,72) i gęstsze (alfa ×1,45).
- Uwaga: `obrobka_grafik.py` przy imporcie od razu przetwarza cały folder (czyta argumenty) – do pojedynczych funkcji ustaw `sys.argv` albo uruchamiaj go z listą plików.
