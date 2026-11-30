# pikselkraft.pl

Strona-wizytówka marki Pikselkraft (Karol Kamuda). Projekt Django, efekty: canvas 2D + GSAP/ScrollTrigger + Lenis (z CDN, bez kroku budowania).
Brief i ustalenia: `CLAUDE.md`.

## Uruchomienie lokalne

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Strona: http://localhost:8000 · panel: http://localhost:8000/admin/ (konto: `python manage.py createsuperuser`).
Zmienne środowiskowe — patrz `.env.example`. Bez `EMAIL_HOST` powiadomienia z formularza wypisują się w terminalu.

## Gdzie co jest

| Plik | Co zawiera |
|---|---|
| `templates/core/home.html` | wszystkie sekcje strony głównej (teksty) |
| `static/js/story.js` + `core/scenes.json` | historia ze scenami (rakieta, planety, flagi, baza); ustawianie: `/?edycja=1` |
| `static/js/main.js` | menu, płynne przewijanie, animacje, suwak przed/po, kalkulator |
| `core/pricing.py` | cennik kalkulatora (jedno miejsce dla strony i formularza) |
| `config/settings.py` | dane marki (`SITE_*`), e-mail, baza |

## Testy

```bash
python manage.py test
```

## Wdrożenie (Hetzner 2.28.13.47)

Pliki w `deploy/`: usługa systemd, konfiguracja nginx, skrypt aktualizacji `deploy.sh`.

## Realizacje: pełne zrzuty stron

Okno „Zobacz cały projekt” pokazuje pełne zrzuty (komputer + telefon) z `static/img/realizacje/pelne/`.
Projekty i opisy: `core/portfolio.py`. Nowe zrzuty (wymaga Chrome, Node 22+ i Pillow):

```bash
node scripts/zrzut.mjs https://szybypleszew.pl/ szyby-desktop.png 1280 800 1 0 "" full
node scripts/zrzut.mjs https://szybypleszew.pl/ szyby-mobile.png 390 844 2 0 mobile full
python scripts/potnij_zrzut.py szyby-desktop.png szyby desktop
python scripts/potnij_zrzut.py szyby-mobile.png szyby mobile
```
