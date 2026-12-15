"""Context processor z danymi marki – dostepne w kazdym szablonie, np. {{ site_phone }}.
Same dane zmienia sie w config/settings.py."""
from django.conf import settings


def asset_version():
    """Lokalnie (DEBUG): czas ostatniej zmiany plikow CSS/JS, doklejany do adresow jako ?v=...
    Przeglądarka pobiera wtedy nowy plik po kazdej edycji, zamiast pokazywac stary z pamieci.
    Na serwerze niepotrzebne – nazwy plikow maja numer wersji (ManifestStaticFilesStorage)."""
    if not settings.DEBUG:
        return ''
    files = [p for d in settings.STATICFILES_DIRS for p in d.glob('**/*') if p.suffix in ('.css', '.js')]
    return str(int(max((p.stat().st_mtime for p in files), default=0)))


def site_info(request):
    from .promo import get_promo
    phone = settings.SITE_PHONE
    digits = phone.replace(' ', '')
    if not digits.startswith('+'):
        digits = '+48' + digits
    return {
        'site_name': settings.SITE_NAME,
        'site_tagline': settings.SITE_TAGLINE,
        'site_owner': settings.SITE_OWNER,
        'site_phone': phone,                 # do wyswietlania, np. "531 210 548"
        'site_phone_e164': digits,           # np. "+48531210548"
        'site_phone_href': 'tel:' + digits,  # do przyciskow "Zadzwon"
        'site_email': settings.SITE_EMAIL,
        'site_facebook': settings.SITE_FACEBOOK,
        'asset_v': asset_version(),
        'promo': get_promo(),   # swiateczna promocja (core/promo.py), None po jej koncu
        # tag Google Ads (None = brak tagu i paska cookies) – templates/core/_consent.html
        'google_tag': {'id': settings.GOOGLE_TAG_ID, 'form': settings.ADS_SEND_TO_FORM,
                       'phone': settings.ADS_SEND_TO_PHONE} if settings.GOOGLE_TAG_ID else None,
    }


def seo(request):
    """Dane strukturalne firmy (schema.org) do <head> kazdej strony – core/seo.py."""
    from . import seo as seo_data
    return {'schema_org': seo_data.to_json(seo_data.organization(request))}
