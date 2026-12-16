"""Adresy URL strony Pikselkraft."""
from django.urls import path
from django.views.generic import RedirectView

from . import views

# Przestrzen nazw – w szablonach odwolujemy sie do adresow jako 'core:home'
app_name = 'core'

urlpatterns = [
    # Strona glowna w stylu one page (historia ze scenami: oferta, realizacje, wycena; proces, o mnie, kontakt)
    path('', views.home, name='home'),
    # Polityka prywatnosci (link w stopce i przy zgodzie w formularzu)
    path('polityka-prywatnosci/', views.privacy, name='privacy'),
    # Wzor umowy o wykonanie strony (link w stopce), tresc w core/umowa.py
    path('wzor-umowy/', views.contract, name='contract'),
    # SEO: strony ogolnopolskie i lokalne (tresci w core/seo_content.py, plan w docs/seo-plan.md)
    path('cennik/', views.pricing_page, name='pricing'),
    path('wycena/', views.price_guide, name='price_guide'),   # pod reklame (noindex), lejek w panelu
    path('wycena/e/', views.price_guide_event, name='price_guide_event'),
    path('e/', views.home_event, name='home_event'),   # pomiar strony glownej (static/js/home-stats.js)
    path('realizacje/', views.cases_page, name='cases'),
    path('pytania/', views.faq_page, name='faq'),
    path('obszar-dzialania/', views.area_page, name='area'),
    path('strony-internetowe-<slug:city>/', views.city_page, name='city'),
    path('sklep-internetowy/', views.shop_page, name='shop'),
    path('strony-wordpress/', views.wordpress_page, name='wordpress'),
    path('blog/', views.blog_list, name='blog'),
    path('blog/<slug:slug>/', views.blog_post, name='blog_post'),
    # dawny adres (strona tylko dla restauracji) – stale przekierowanie, zeby linki i Google trafialy w nowe miejsce
    path('strona-dla-restauracji/', RedirectView.as_view(url='/sklep-internetowy/', permanent=True)),
    path('llms.txt', views.llms_txt, name='llms'),
    # zapis scen z trybu edycji (tylko lokalnie, DEBUG=True)
    path('sceny/zapisz/', views.scenes_save, name='scenes_save'),
]
