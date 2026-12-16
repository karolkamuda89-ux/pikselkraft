"""Testy strony. Uruchomienie: python manage.py test"""
import time

from django.core import mail
from django.test import TestCase
from django.urls import reverse

from . import pricing
from .forms import make_started_token
from .models import ContactMessage


class PagesTests(TestCase):
    def test_home_page_returns_200(self):
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="tel:+48531210548"')

    def test_privacy_robots_sitemap(self):
        self.assertEqual(self.client.get(reverse('core:privacy')).status_code, 200)
        self.assertContains(self.client.get('/robots.txt'), 'Sitemap:')
        self.assertContains(self.client.get('/sitemap.xml'), '<urlset')


class ContactFormTests(TestCase):
    def setUp(self):
        from django.core.cache import cache
        cache.clear()   # limit wysylek z jednego IP nie moze przechodzic miedzy testami

    def post(self, **extra):
        data = {
            'name': 'Jan', 'email': 'jan@firma.pl', 'phone': '', 'company': '', 'message': 'Potrzebuję strony',
            'consent': 'on',
            # znacznik sprzed 10 s (czlowiek) albo z tej chwili (bot – zbyt szybka wysylka)
            'started': make_started_token(time.time() if extra.pop('fast', False) else time.time() - 10),
            'calc_base': 'firmowa', 'calc_addons': 'blog,jezyk',
        }
        headers = {k: extra.pop(k) for k in list(extra) if k.startswith('HTTP_')}   # naglowki, nie pola formularza
        data.update(extra)
        return self.client.post(reverse('core:home'), data, **headers)

    def test_valid_message_is_saved_with_server_side_estimate(self):
        response = self.post()
        self.assertRedirects(response, '/#kontakt', fetch_redirect_response=False)
        msg = ContactMessage.objects.get()
        self.assertEqual(msg.estimate, 'Strona firmowa + Druga wersja językowa + Blog / aktualności – od 1800 zł')
        self.assertEqual(len(mail.outbox), 1)

    def test_services_and_care_are_saved(self):
        self.post(extras=['przebudowa', 'seo-start'], care='opieka')
        msg = ContactMessage.objects.get()
        self.assertEqual(msg.services, 'Usługi: Przebudowa istniejącej strony, Audyt SEO i wizytówka Google; Po starcie: Opieka')
        self.assertIn('Po starcie: Opieka', mail.outbox[0].body)

    def test_source_is_described_and_in_email(self):
        self.post(source='utm_source=google&utm_medium=cpc&utm_term=ile kosztuje strona&gclid=1&landing=/cennik/')
        msg = ContactMessage.objects.get()
        self.assertEqual(msg.source, 'Reklama Google, fraza: ile kosztuje strona · pierwsza strona: /cennik/')
        self.assertIn('Skąd przyszedł: Reklama Google', mail.outbox[0].body)

    def test_source_descriptions(self):
        from .source import describe
        self.assertTrue(describe('ref=www.google.com&landing=/').startswith('Google'))
        self.assertTrue(describe('ref=l.facebook.com').startswith('Facebook'))
        self.assertTrue(describe('ref=chatgpt.com').startswith('Czat AI'))
        self.assertEqual(describe('ref=sajgonandrychow.pl'), 'Link z innej strony: sajgonandrychow.pl')
        self.assertTrue(describe('landing=/').startswith('Wejście bezpośrednie'))
        self.assertTrue(describe('').startswith('nieznane'))

    def test_message_optional_when_something_picked(self):
        self.post(message='', calc_addons='')
        self.assertEqual(ContactMessage.objects.get().estimate, 'Strona firmowa – od 1100 zł')

    def test_message_required_when_nothing_picked(self):
        response = self.post(message='', calc_base='', calc_addons='')
        self.assertEqual(response.status_code, 200)
        self.assertFalse(ContactMessage.objects.exists())

    def test_calculator_step3_in_background(self):
        # krok 3 kalkulatora: wysylka w tle -> JSON; zapis z pakietem i narzedziami, wiadomosc opcjonalna
        response = self.post(name='Jan Kowalski', message='', zrodlo='kalkulator', calc_addons='blog',
                             HTTP_X_REQUESTED_WITH='fetch')
        self.assertEqual(response.json(), {'ok': True})
        msg = ContactMessage.objects.get()
        self.assertEqual(msg.name, 'Jan Kowalski')
        self.assertEqual(msg.estimate, 'Strona firmowa + Blog / aktualności – od 1400 zł')

    def test_calculator_step3_errors_as_json(self):
        response = self.post(name='', email='', phone='', zrodlo='kalkulator', HTTP_X_REQUESTED_WITH='fetch')
        self.assertEqual(response.status_code, 400)
        self.assertIn('email', response.json()['errors'])
        self.assertIn('name', response.json()['errors'])   # imie i nazwisko wymagane takze w kalkulatorze

    def test_main_form_still_requires_name(self):
        response = self.post(name='')
        self.assertEqual(response.status_code, 200)
        self.assertFalse(ContactMessage.objects.exists())

    def test_email_or_phone_required(self):
        response = self.post(email='')
        self.assertEqual(response.status_code, 200)
        self.assertFalse(ContactMessage.objects.exists())

    def test_honeypot_is_silently_dropped(self):
        response = self.post(website='http://spam')
        self.assertEqual(response.status_code, 302)
        self.assertFalse(ContactMessage.objects.exists())

    def test_too_fast_submit_is_silently_dropped(self):
        self.post(fast=True)
        self.assertFalse(ContactMessage.objects.exists())


class PricingTests(TestCase):
    def test_shop_is_individual(self):
        self.assertIn('wycena indywidualna', pricing.describe('sklep', []))

    def test_tools_have_no_limit(self):
        # kazdy pakiet przyjmuje dowolna liczbe narzedzi, a kwote liczy serwer
        ids = [a['id'] for a in pricing.ADDONS]
        counted = pricing.describe('firmowa', ids).split(' – ')[0].count(' + ')
        self.assertEqual(counted, len(ids))
        self.assertEqual(pricing.describe('landing', ['blog']), 'Strona-wizytówka + Blog / aktualności – od 1100 zł')

    def test_care_plans_have_all_periods(self):
        # kazdy plan opieki ma cene dla kazdego okresu, a dluzszy okres nie jest drozszy w przeliczeniu na miesiac
        for plan in pricing.care_table():
            monthly = [p['monthly'] for p in plan['price_list']]
            self.assertEqual(len(monthly), len(pricing.CARE_PERIODS))
            self.assertEqual(monthly, sorted(monthly, reverse=True))

    def test_unknown_base_gives_empty(self):
        self.assertEqual(pricing.describe('cos', ['blog']), '')


class ScenesTests(TestCase):
    def test_home_renders_scenes(self):
        response = self.client.get(reverse('core:home'))
        self.assertContains(response, 'data-story')
        self.assertContains(response, 'class="scene')

    def test_clean_drops_unsafe_paths_and_clamps_numbers(self):
        from .scenes import clean
        out = clean([{'title': 'a', 'objects': [
            {'src': '../settings.py', 'x': 1},
            {'src': 'img/sceny/rakieta.webp', 'x': 999, 'depth': 5, 'blend': 'zle', 'role': 'rocket'},
        ]}])
        self.assertEqual(len(out[0]['objects']), 1)
        obj = out[0]['objects'][0]
        self.assertEqual((obj['x'], obj['depth'], obj['blend'], obj['role']), (200, 1, '', 'rocket'))

    def test_offer_and_project_only_from_known_ids(self):
        from .scenes import clean
        out = clean([{'title': 'a', 'intro': 'arrive', 'outro': 'depart', 'objects': [
            {'src': 'img/a.webp', 'offer': 'landing', 'project': 'nieznany'},
            {'src': 'img/b.webp', 'offer': 'nieznany', 'project': 'sole'},
        ]}])
        a, b = out[0]['objects']
        self.assertEqual((a['offer'], a['project'], b['offer'], b['project']), ('landing', '', '', 'sole'))
        self.assertEqual((out[0]['intro'], out[0]['outro']), ('arrive', 'depart'))

    def test_home_shows_prices_from_pricing(self):
        # ceny na ksiezycach pochodza z cennika, nie z pliku scen
        from .pricing import BASE_OPTIONS
        html = self.client.get(reverse('core:home')).content.decode()
        self.assertIn(f"od {BASE_OPTIONS[0]['price']} zł", html)
        self.assertIn('data-project="sole"', html)

    def test_contract_page_and_footer_link(self):
        # wzor umowy: podstrona z paragrafami i link w stopce kazdej strony
        html = self.client.get(reverse('core:contract')).content.decode()
        self.assertIn('Prawa autorskie', html)
        self.assertIn('wzor-umowy-pikselkraft.docx', html)
        self.assertIn(reverse('core:contract'), self.client.get(reverse('core:home')).content.decode())

    def test_mobile_cards_for_offer_and_projects(self):
        # sceny z pakietami i realizacjami maja karty dla telefonu
        html = self.client.get(reverse('core:home')).content.decode()
        self.assertIn('data-cards="offer"', html)
        self.assertIn('data-cards="projects"', html)
        self.assertIn('data-offer-open="landing"', html)

    def test_save_endpoint_disabled_without_debug(self):
        # testy dzialaja z DEBUG=False – tak jak serwer produkcyjny
        response = self.client.post(reverse('core:scenes_save'), '{"scenes": []}', content_type='application/json')
        self.assertEqual(response.status_code, 404)


class SeoTests(TestCase):
    def test_seo_pages_render_with_h1(self):
        for name, args in [('core:pricing', []), ('core:cases', []), ('core:faq', []), ('core:area', []),
                           ('core:shop', []), ('core:city', ['andrychow']), ('core:city', ['kety'])]:
            html = self.client.get(reverse(name, args=args)).content.decode()
            self.assertIn('<h1>', html, name)
            self.assertIn('application/ld+json', html, name)

    def test_city_pages_are_unique_and_unknown_city_404(self):
        a = self.client.get(reverse('core:city', args=['andrychow'])).content.decode()
        w = self.client.get(reverse('core:city', args=['wadowice'])).content.decode()
        self.assertIn('Strony internetowe Andrychów', a)
        self.assertIn('Sajgon', a)
        self.assertNotIn('Sajgon przy ul. Krakowskiej', w)      # tresc miast nie jest kopia z podmieniona nazwa
        self.assertEqual(self.client.get('/strony-internetowe-warszawa/').status_code, 404)

    def test_structured_data_is_valid_json(self):
        import json, re
        html = self.client.get(reverse('core:city', args=['wadowice'])).content.decode()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
        types = [json.loads(b)['@type'] for b in blocks]
        self.assertIn('ProfessionalService', types)
        self.assertIn('FAQPage', types)
        self.assertIn('BreadcrumbList', types)

    def test_robots_llms_and_sitemap(self):
        robots = self.client.get('/robots.txt').content.decode()
        self.assertIn('OAI-SearchBot', robots)
        self.assertIn('Disallow: /*?wybor=', robots)
        self.assertIn('Sitemap:', robots)
        self.assertIn('od 800 zł', self.client.get('/llms.txt').content.decode())
        sitemap = self.client.get('/sitemap.xml').content.decode()
        self.assertIn('/strony-internetowe-kozy/', sitemap)
        self.assertIn('/cennik/', sitemap)


class BlogTests(TestCase):
    def test_lista_i_wpis(self):
        from .models import BlogPost
        r = self.client.get('/blog/')
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Ile kosztuje strona internetowa')   # wpisy z migracji 0004
        r = self.client.get('/blog/ile-kosztuje-strona-internetowa/')
        self.assertContains(r, '<h2 class="k-title">Od czego zależy cena</h2>', html=True)   # srodtytul = karta
        self.assertContains(r, 'data-tile="5"')
        self.assertContains(r, 'BlogPosting')
        # ukryty wpis -> 404
        BlogPost.objects.filter(slug='ile-kosztuje-strona-internetowa').update(is_published=False)
        self.assertEqual(self.client.get('/blog/ile-kosztuje-strona-internetowa/').status_code, 404)

    def test_wpis_z_przyszla_data_czeka(self):
        import datetime
        from django.utils import timezone
        from .models import BlogPost
        BlogPost.objects.create(title='Przyszly', slug='przyszly', description='d', lead='l', body='## A tekst',
                                published=timezone.localdate() + datetime.timedelta(days=3))
        self.assertEqual(self.client.get('/blog/przyszly/').status_code, 404)
        self.assertNotContains(self.client.get('/blog/'), 'Przyszly')
        self.assertNotContains(self.client.get('/sitemap.xml'), '/blog/przyszly/')

    def test_tresc_jest_ekranowana(self):
        from .blog import render
        html = render('<script>alert(1)</script>\n\n[link](javascript:alert(1)) i [ok](/cennik/)')
        self.assertNotIn('<script>', html)
        self.assertNotIn('href="javascript', html)
        self.assertIn('<a href="/cennik/">ok</a>', html)


class GoogleReviewsTests(TestCase):
    def test_bez_klucza_sekcja_sie_nie_pokazuje(self):
        r = self.client.get('/')
        self.assertNotContains(r, 'id="opinie"')

    def test_parsowanie_odpowiedzi(self):
        from .google_reviews import _parse
        data = {'rating': 5, 'userRatingCount': 3, 'googleMapsUri': 'https://maps.google.com/?cid=1', 'reviews': [
            {'rating': 5, 'text': {'text': 'Super strona'}, 'authorAttribution': {'displayName': 'Jan'}, 'relativePublishTimeDescription': 'tydzień temu'},
            {'rating': 2, 'text': {'text': 'Slabo'}, 'authorAttribution': {'displayName': 'X'}},
            {'rating': 5, 'text': {'text': ''}, 'authorAttribution': {'displayName': 'Y'}},
        ]}
        out = _parse(data)
        self.assertEqual(out['count'], 3)
        self.assertEqual([r['author'] for r in out['reviews']], ['Jan'])   # slaba i pusta pominiete
        self.assertEqual(out['reviews'][0]['initial'], 'J')


class PriceGuideTests(TestCase):
    """/wycena/: poradnik w kafelkach, formularz (telefon albo e-mail w jednym polu) i lejek."""
    def setUp(self):
        from django.core.cache import cache
        cache.clear()

    def event(self, **data):
        import json
        return self.client.post('/wycena/e/', json.dumps(data), content_type='application/json')

    def test_page_is_noindex_and_has_tiles(self):
        r = self.client.get('/wycena/')
        self.assertContains(r, 'noindex')
        self.assertContains(r, 'Ta sama strona może kosztować 800 albo 15 000 zł.')
        self.assertContains(r, 'Właśnie tak pracuję')
        self.assertContains(r, 'data-tile="8"')

    def test_funnel_events_and_submit(self):
        from .models import LandingVisit
        vid = '0f8c2a6e-1111-4222-8333-944455556666'
        self.assertEqual(self.event(v=vid, e='view', src='utm_source=google&utm_medium=cpc&gclid=1', d='m').status_code, 204)
        self.event(v=vid, e='open', t=5)
        self.event(v=vid, e='open', t=99)          # nieznany kafelek – pomijany
        self.event(v=vid, e='cta', t=5)
        self.event(v=vid, e='leave', s=42)
        self.assertEqual(self.event(v='zly id!', e='view').status_code, 400)
        self.assertEqual(self.event(v=vid, e='hack').status_code, 400)
        r = self.client.post('/wycena/', {'name': 'Ola', 'contact': '600 100 200', 'message': '', 'consent': 'on',
                                           'started': make_started_token(time.time() - 10), 'visit': vid})
        self.assertRedirects(r, '/wycena/#kontakt', fetch_redirect_response=False)
        visit = LandingVisit.objects.get()
        self.assertEqual((visit.source_kind, visit.device, visit.opened, visit.seconds, visit.submitted),
                         ('reklama', 'telefon', '5', 42, True))
        msg = ContactMessage.objects.get()
        self.assertEqual(msg.phone, '600 100 200')
        self.assertIn('/wycena/', msg.message)
        self.assertEqual(visit.cta, '5')

    def test_email_in_contact_field_and_missing_contact(self):
        token = make_started_token(time.time() - 10)
        self.client.post('/wycena/', {'name': 'Ola', 'contact': 'ola@firma.pl', 'consent': 'on', 'started': token})
        self.assertEqual(ContactMessage.objects.get().email, 'ola@firma.pl')
        r = self.client.post('/wycena/', {'name': 'Ola', 'contact': '', 'consent': 'on', 'started': token})
        self.assertContains(r, 'Podaj telefon albo e-mail')

    def test_admin_funnel_summary(self):
        from django.contrib.auth.models import User
        from .models import LandingVisit
        LandingVisit.objects.create(visit_id='a' * 36, source_kind='reklama', opened='2,5', submitted=True)
        LandingVisit.objects.create(visit_id='b' * 36, source_kind='google', opened='3')
        self.client.force_login(User.objects.create_superuser('admin', 'a@a.pl', 'x'))
        r = self.client.get('/admin/core/landingvisit/')
        self.assertContains(r, 'Lejek (2 wejść')
        self.assertContains(r, 'Na czym firmy najczęściej tracą pieniądze')

    def test_own_visits_are_not_counted(self):
        from django.contrib.auth.models import User
        from django.test import override_settings
        from .models import LandingVisit
        with override_settings(LANDING_EXCLUDE_IPS={'1.2.3.4'}):
            self.client.post('/wycena/e/', '{"v":"%s","e":"view"}' % ('c' * 36), content_type='application/json', REMOTE_ADDR='1.2.3.4')
        self.client.force_login(User.objects.create_superuser('admin2', 'b@b.pl', 'x'))
        self.event(v='d' * 36, e='view')
        self.assertEqual(LandingVisit.objects.count(), 0)


class HomeStatsTests(TestCase):
    """Pomiar strony glownej (static/js/home-stats.js -> /e/ -> HomeVisit)."""
    vid = '1a2b3c4d-1111-4222-8333-944455556666'

    def setUp(self):
        from django.core.cache import cache
        cache.clear()

    def event(self, **data):
        import json
        return self.client.post('/e/', json.dumps(data), content_type='application/json')

    def test_events_and_submit(self):
        from .models import HomeVisit
        vid = self.vid
        self.assertEqual(self.event(v=vid, e='view', src='ref=www.google.com', d='d').status_code, 204)
        self.event(v=vid, e='scene', n=3)
        self.event(v=vid, e='scene', n=2)           # cofniecie nie zmniejsza najdalszej sceny
        self.event(v=vid, e='skip', n=3)
        self.event(v=vid, e='chat')
        self.event(v=vid, e='ask', k='cena')
        self.event(v=vid, e='ask', k='cena')        # drugi raz tego samego pytania nie dopisujemy
        self.event(v=vid, e='ask', k='hack')
        self.event(v=vid, e='leave', s=75)
        self.assertEqual(self.event(v=vid, e='hack').status_code, 400)
        r = self.client.post('/', {'name': 'Jan', 'email': 'jan@firma.pl', 'message': 'Potrzebuję strony', 'consent': 'on',
                                   'started': make_started_token(time.time() - 10), 'visit': vid})
        self.assertRedirects(r, '/#kontakt', fetch_redirect_response=False)
        v = HomeVisit.objects.get()
        self.assertEqual((v.source_kind, v.device, v.scene_max, v.skipped_at, v.chat_seen, v.chat_asks, v.seconds, v.submitted),
                         ('google', 'komputer', 3, 3, True, 'c', 75, 'formularz'))

    def test_page_loads_script_and_admin_summary(self):
        from django.contrib.auth.models import User
        from .models import HomeVisit
        self.assertContains(self.client.get('/'), 'home-stats')
        HomeVisit.objects.create(visit_id='a' * 36, scene_max=4, skipped_at=2, chat_seen=True, submitted='formularz')
        HomeVisit.objects.create(visit_id='b' * 36, chat_asks='pr')
        self.client.force_login(User.objects.create_superuser('admin', 'a@a.pl', 'x'))
        r = self.client.get('/admin/core/homevisit/')
        self.assertContains(r, 'Strona główna (2 wejść')
        self.assertContains(r, 'scena 2: 1')
        # zalogowany do panelu: wlasne wejscia sie nie licza
        self.event(v='c' * 36, e='view')
        self.assertEqual(HomeVisit.objects.count(), 2)


class TemplateCommentsTests(TestCase):
    def test_no_django_comments_leak_to_pages(self):
        # wieloliniowe {# ... #} Django wypisuje jako tekst – w szablonach uzywamy {% comment %}
        for url in ['/', '/blog/', '/wycena/', '/cennik/', '/blog/ile-kosztuje-strona-internetowa/']:
            self.assertNotContains(self.client.get(url), '{#')


class PromoTests(TestCase):
    def test_promo_visible_then_disappears(self):
        import datetime
        from unittest import mock
        from . import promo
        with mock.patch.dict(promo.PROMO, {'until': datetime.date(2100, 1, 1)}):
            r = self.client.get('/cennik/')
            self.assertContains(r, 'id="promocja"')
            self.assertContains(r, 'od 680 zł')
        with mock.patch.dict(promo.PROMO, {'until': datetime.date(2000, 1, 1)}):
            r = self.client.get('/cennik/')
            self.assertNotContains(r, 'id="promocja"')
            self.assertNotContains(r, 'promo-bar')
