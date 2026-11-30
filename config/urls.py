"""Glowna mapa adresow URL projektu.

Panel administracyjny Django jest pod /admin/, a adresy strony obsluguje aplikacja `core`.
"""
from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse
from django.urls import include, path

from core.sitemaps import sitemaps
from core.views import favicon, robots_txt

urlpatterns = [
    # Panel administracyjny Django (logowanie kontem superuzytkownika)
    path('admin/', admin.site.urls),
    # SEO: mapa strony i instrukcje dla robotow wyszukiwarek
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
    path('robots.txt', robots_txt, name='robots'),
    # Przegladarki same pytaja o /favicon.ico – przekierowujemy do ikonki w static/
    path('favicon.ico', favicon),
    # Weryfikacja wlasciciela domeny w Google Search Console (plik pobrany z Search Console, tresc 1:1)
    path('googleb6ce55e33ff219e7.html',
         lambda request: HttpResponse('google-site-verification: googleb6ce55e33ff219e7.html', content_type='text/html')),
    # Weryfikacja Bing Webmaster Tools (musi zostac na stale)
    path('BingSiteAuth.xml',
         lambda request: HttpResponse('<?xml version="1.0"?>\n<users>\n\t<user>694AED4074EB54089D5D2F9A6BEF4528</user>\n</users>\n',
                                      content_type='application/xml')),
    path('', include('core.urls')),
]

if settings.DEBUG:
    # Podglad strony bledu 404 – lokalnie Django zamiast niej pokazuje swoja strone diagnostyczna
    from django.views.defaults import page_not_found
    urlpatterns += [path('podglad-404/', lambda request: page_not_found(request, None))]
