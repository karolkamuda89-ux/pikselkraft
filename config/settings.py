"""
Ustawienia projektu pikselkraft.pl (Django 6.0).

Dokumentacja: https://docs.djangoproject.com/en/6.0/topics/settings/
"""

import os
import sys
from pathlib import Path

from django.utils.csp import CSP

BASE_DIR = Path(__file__).resolve().parent.parent

# Lokalny plik .env (wzor: .env.example) z kluczami i haslami – NIE trafia do Gita (.gitignore).
# Kazda linia KLUCZ=wartosc staje sie zmienna srodowiskowa, chyba ze taka zmienna juz jest ustawiona.
_env_file = BASE_DIR / '.env'
if _env_file.exists():
    for _line in _env_file.read_text(encoding='utf-8').splitlines():
        _line = _line.strip()
        if _line and not _line.startswith('#') and '=' in _line:
            _key, _value = _line.split('=', 1)
            os.environ.setdefault(_key.strip(), _value.strip().strip('"').strip("'"))


# Klucz czytany ze zmiennej srodowiskowej; wartosc domyslna nadaje sie tylko do pracy lokalnej.
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-dev-only-change-me')

# Na serwerze ustawic DJANGO_DEBUG=False (tryb debug pokazuje szczegoly bledow kazdemu).
DEBUG = os.environ.get('DJANGO_DEBUG', 'True') == 'True'

# Domeny, pod ktorymi strona moze dzialac, oddzielone przecinkami (np. pikselkraft.pl,www.pikselkraft.pl)
ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# Adresy, z ktorych mozna wysylac formularze przez HTTPS (formularz kontaktowy, panel admina)
CSRF_TRUSTED_ORIGINS = [f'https://{host}' for host in ALLOWED_HOSTS if host not in ('localhost', '127.0.0.1')]

# Bezpieczenstwo na serwerze (tylko gdy DEBUG=False): wymuszenie HTTPS i bezpieczne ciasteczka.
if not DEBUG:
    # nginx przekazuje informacje o HTTPS w naglowku (deploy/nginx-pikselkraft.conf)
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SECURE_SSL_REDIRECT = os.environ.get('DJANGO_SSL_REDIRECT', 'True') == 'True'
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    # HSTS: przegladarka przez rok laczy sie tylko po HTTPS (HTTPS dziala od 2026-11-30; subdomen nie obejmuje)
    SECURE_HSTS_SECONDS = int(os.environ.get('DJANGO_HSTS_SECONDS', '31536000'))

# Content-Security-Policy (wbudowane w Django 6: django.middleware.csp): skad przegladarka moze ladowac zasoby.
# Skrypty BEZ 'unsafe-inline' - na stronie nie ma skryptow wpisanych w HTML ani onclick="", wszystko w static/js,
# wiec wstrzykniety <script> sie nie wykona. Style z 'unsafe-inline', bo kilka elementow ma style="..." w szablonach.
# Domeny Google: tag Google Ads (static/js/consent.js) laduje sie z googletagmanager.com i wysyla dane do tych adresow
# (*.doubleclick.net, bo Google zmienia poddomeny, np. ad.doubleclick.net wyszlo dopiero w tescie w przegladarce).
# Dodajesz nowa usluge zewnetrzna (np. mape, czat, czcionki z Google) -> dopisz jej domene tutaj, inaczej zostanie zablokowana.
_GOOGLE_ADS = [
    'https://www.googletagmanager.com', 'https://www.googleadservices.com',
    'https://*.doubleclick.net', 'https://www.google.com', 'https://www.google.pl',
]
SECURE_CSP = {
    'default-src': [CSP.SELF],
    'script-src': [CSP.SELF, *_GOOGLE_ADS],
    'style-src': [CSP.SELF, CSP.UNSAFE_INLINE],
    'img-src': [CSP.SELF, 'data:', *_GOOGLE_ADS],
    'font-src': [CSP.SELF],
    'connect-src': [CSP.SELF, *_GOOGLE_ADS, 'https://*.google-analytics.com', 'https://*.analytics.google.com'],
    'frame-src': ['https://*.doubleclick.net', 'https://www.googletagmanager.com'],
    'form-action': [CSP.SELF],
    'frame-ancestors': [CSP.NONE],
    'base-uri': [CSP.SELF],
    'object-src': [CSP.NONE],
    # tylko na serwerze: lokalnie (http://localhost) przegladarka probowalaby wszystko pobierac przez https
    'upgrade-insecure-requests': not DEBUG,
}


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Mapa strony /sitemap.xml dla Google (core/sitemaps.py)
    'django.contrib.sitemaps',
    # Strona Pikselkraft (widoki, szablony, formularz, kalkulator)
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # naglowek Content-Security-Policy z SECURE_CSP (nizej w tym pliku)
    'django.middleware.csp.ContentSecurityPolicyMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Wspolne szablony projektu (base.html, core/home.html)
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # Dane marki dostepne w kazdym szablonie, np. {{ site_phone }}
                'core.context_processors.site_info',
                'core.context_processors.seo',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# Baza danych: na serwerze PostgreSQL z DATABASE_URL, lokalnie – plik db.sqlite3.
if os.environ.get('DATABASE_URL'):
    import dj_database_url
    DATABASES = {'default': dj_database_url.parse(os.environ['DATABASE_URL'], conn_max_age=600)}
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }


AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


LANGUAGE_CODE = 'pl'
TIME_ZONE = 'Europe/Warsaw'
USE_I18N = True
USE_TZ = True


STATIC_URL = 'static/'
# Pliki CSS, JS, obrazki trzymamy w folderze static/
STATICFILES_DIRS = [BASE_DIR / 'static']
# Tu `manage.py collectstatic` zbiera pliki statyczne przed wdrozeniem na serwer
STATIC_ROOT = BASE_DIR / 'staticfiles'

STORAGES = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    # Na serwerze pliki dostaja numer wersji w nazwie – po aktualizacji przegladarki nie trzymaja starych
    'staticfiles': {
        'BACKEND': ('django.contrib.staticfiles.storage.StaticFilesStorage' if DEBUG
                    else 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'),
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ---------------------------------------------------------------------------
# Dane marki wyswietlane w szablonach (header, kontakt, stopka, dane strukturalne)
# ---------------------------------------------------------------------------
SITE_NAME = 'Pikselkraft'
SITE_TAGLINE = 'Szybkie strony internetowe dla firm'
SITE_OWNER = 'Karol Kamuda'
SITE_PHONE = '531 210 548'   # w formie do wyswietlania; link tel: z +48 tworzy sie sam
SITE_EMAIL = os.environ.get('SITE_EMAIL', 'kontakt.pikselkraft@gmail.com')   # bez skrzynki w domenie (decyzja 2026-11-30)
# Opinie z wizytowki Google Pikselkraft (core/google_reviews.py) - pobierane same przez Places API (New), cache 12 h.
# Klucz API tylko w .env na serwerze (GOOGLE_PLACES_API_KEY). Bez klucza / Place ID sekcja opinii sie nie pokazuje.
GOOGLE_PLACES_API_KEY = os.environ.get('GOOGLE_PLACES_API_KEY', '')
GOOGLE_PLACE_ID = os.environ.get('GOOGLE_PLACE_ID', '')
GOOGLE_REVIEWS_URL = os.environ.get('GOOGLE_REVIEWS_URL', '')   # link do wizytowki (zapasowy, gdy Google go nie poda)
GOOGLE_REVIEWS_CACHE_SECONDS = 12 * 60 * 60

# Lejek /wycena/: wlasnych wejsc nie liczymy. Pomijamy zalogowanych do panelu admina oraz adresy IP z listy
# (w .env, po przecinku: LANDING_EXCLUDE_IPS=adres1,adres2; adres domowy moze sie zmieniac).
LANDING_EXCLUDE_IPS = {ip.strip() for ip in os.environ.get('LANDING_EXCLUDE_IPS', '').split(',') if ip.strip()}
if 'test' in sys.argv:
    GOOGLE_PLACES_API_KEY = ''

SITE_FACEBOOK = 'https://www.facebook.com/profile.php?id=61596952387090'   # fanpage (gdy bedzie nazwa @pikselkraft – podmienic na facebook.com/pikselkraft)

# Google Ads: tag Google i konwersje (identyfikatory sa publiczne – i tak widac je w kodzie strony).
# Tag laduje sie dopiero po zgodzie w pasku cookies (static/js/consent.js). Lokalnie (DEBUG) domyslnie wylaczony.
# ADS_SEND_TO_* = wartosc 'send_to' z fragmentu kodu zdarzenia konwersji, np. 'AW-123456789/AbCdEf'; puste = nie zliczamy.
GOOGLE_TAG_ID = os.environ.get('GOOGLE_TAG_ID', '' if DEBUG else 'AW-18604971999')
ADS_SEND_TO_FORM = os.environ.get('ADS_SEND_TO_FORM', 'AW-18604971999/2b64CMXX8sIdEN-vxadF')
ADS_SEND_TO_PHONE = os.environ.get('ADS_SEND_TO_PHONE', '')

# Pamiec podreczna (limit wysylek formularza): pliki na dysku, wspolne dla procesow strony.
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.filebased.FileBasedCache',
        'LOCATION': BASE_DIR / '.cache',
    }
}
if 'test' in sys.argv:
    CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}

# ---------------------------------------------------------------------------
# E-mail: powiadomienia o wiadomosciach z formularza kontaktowego.
# Bez EMAIL_HOST e-maile sa tylko wypisywane w terminalu (wygodne lokalnie);
# wiadomosci i tak zapisuja sie w bazie i sa widoczne w panelu admina.
# ---------------------------------------------------------------------------
EMAIL_HOST = os.environ.get('EMAIL_HOST', '')
if EMAIL_HOST:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
    EMAIL_PORT = int(os.environ.get('EMAIL_PORT', '587'))
    EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', '')
    EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '')
    # Hetzner blokuje wychodzacy port 465, wiec na serwerze uzywamy 587 + STARTTLS.
    EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS', 'True') == 'True'
    EMAIL_USE_SSL = os.environ.get('EMAIL_USE_SSL', 'False') == 'True'
    EMAIL_TIMEOUT = 10
else:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL', EMAIL_HOST_USER if EMAIL_HOST else 'strona@pikselkraft.pl')
# Na te adresy przychodza powiadomienia o nowych wiadomosciach (kilka po przecinku)
CONTACT_RECIPIENTS = [a.strip() for a in os.environ.get('CONTACT_RECIPIENTS', SITE_EMAIL).split(',') if a.strip()]
