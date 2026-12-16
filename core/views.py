"""Widoki strony Pikselkraft.

Dane marki (telefon, e-mail) trafiaja do kazdego szablonu automatycznie
przez context processor `core.context_processors.site_info`.
"""
import json
import logging
import re
import time

from django.conf import settings
from django.contrib import messages
from django.core.cache import cache
from django.core.mail import EmailMessage
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.templatetags.static import static

from . import portfolio, pricing, scenes
from .google_reviews import get_google_reviews
from .forms import ContactForm

logger = logging.getLogger(__name__)


def notify_by_email(msg):
    """Wysyla powiadomienie o nowej wiadomosci. Zwraca True, gdy sie udalo."""
    body = (
        f'Nowa wiadomość z formularza na stronie {settings.SITE_NAME}\n\n'
        f'Imię: {msg.name}\n'
        f'E-mail: {msg.email or "—"}\n'
        f'Telefon: {msg.phone or "—"}\n'
        f'Firma: {msg.company or "—"}\n'
        f'Pakiet i wycena: {msg.estimate or "—"}\n'
        f'Usługi dodatkowe i opieka: {msg.services or "—"}\n'
        f'Skąd przyszedł: {msg.source or "—"}\n\n'
        f'{msg.message}\n'
    )
    try:
        EmailMessage(
            subject=f'Pikselkraft – zapytanie: {msg.name}',
            body=body + '\nWszystkie wiadomości: panel strony → „Wiadomości z formularza”.\n',
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=settings.CONTACT_RECIPIENTS,
            # "Odpowiedz" w poczcie trafia od razu do klienta
            reply_to=[msg.email] if msg.email else None,
        ).send()
        return True
    except Exception as exc:  # np. zle haslo do skrzynki – wiadomosc i tak jest w bazie
        logger.error('Nie udalo sie wyslac powiadomienia e-mail: %s', exc)
        return False


# Limit wysylek formularza z jednego adresu IP
RATE_LIMIT_COUNT = 3
RATE_LIMIT_SECONDS = 10 * 60


def client_ip(request):
    """Adres IP odwiedzajacego. nginx dopisuje prawdziwy adres na KONCU naglowka X-Forwarded-For."""
    forwarded = request.META.get('HTTP_X_FORWARDED_FOR', '')
    if forwarded:
        return forwarded.split(',')[-1].strip()
    return request.META.get('REMOTE_ADDR', '')


def rate_limited(request):
    """True, gdy z tego adresu wyslano juz RATE_LIMIT_COUNT wiadomosci w ostatnich RATE_LIMIT_SECONDS."""
    key = f'kontakt-ip:{client_ip(request)}'
    now = time.time()
    recent = [t for t in cache.get(key, []) if t > now - RATE_LIMIT_SECONDS]
    if len(recent) >= RATE_LIMIT_COUNT:
        return True
    cache.set(key, recent + [now], RATE_LIMIT_SECONDS)
    return False


def home(request):
    """Strona glowna: historia (oferta, realizacje i wycena w scenach), proces, o mnie, kontakt."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        in_background = request.headers.get('X-Requested-With') == 'fetch'   # krok 3 kalkulatora (main.js)
        if form.is_valid() and rate_limited(request):
            form.add_error(None, 'Z tego urządzenia wysłano już kilka wiadomości w krótkim czasie. '
                                 f'Spróbuj za kilka minut albo zadzwoń: {settings.SITE_PHONE}.')
        elif form.is_valid():
            if not form.is_spam():
                msg = form.save()
                msg.email_sent = notify_by_email(msg)
                msg.save(update_fields=['email_sent'])
                visit = request.POST.get('visit', '')
                if VISIT_ID_RE.match(visit):   # pomiar strony glownej (HomeVisit): ta wizyta wyslala wiadomosc
                    from .models import HomeVisit
                    HomeVisit.objects.filter(visit_id=visit).update(
                        submitted='kalkulator' if in_background else 'formularz', contact_seen=True, form_started=True)
            if in_background:
                return JsonResponse({'ok': True})
            messages.success(request, 'Dzięki! Wiadomość dotarła – odezwę się najpóźniej następnego dnia roboczego.')
            # POST/redirect/GET: odswiezenie strony nie wysle formularza drugi raz
            return redirect('/#kontakt')
        if in_background:
            return JsonResponse({'ok': False, 'errors': {k: [str(e) for e in v] for k, v in form.errors.items()}}, status=400)
    else:
        form = ContactForm()

    return render(request, 'core/home.html', {
        'contact_form': form,
        'pricing': pricing.pricing_data(),
        'base_options': pricing.BASE_OPTIONS,
        'addons': pricing.ADDONS,
        'included': pricing.INCLUDED,
        'extras': pricing.EXTRAS,
        'care_plans': pricing.care_table(),
        'care_periods': pricing.CARE_PERIODS,
        'projects': portfolio.preview_data(),
        'scenes': scenes.load(),
        'google': get_google_reviews(),   # opinie z wizytowki Google (core/google_reviews.py)
        # tryb ustawiania obiektow na scenach – tylko lokalnie (DEBUG) i po dopisaniu ?edycja=1
        'story_edit': settings.DEBUG and 'edycja' in request.GET,
    })


@require_POST
def scenes_save(request):
    """Zapis scen z trybu edycji (/?edycja=1). Dziala tylko lokalnie – na serwerze (DEBUG=False) 404."""
    if not settings.DEBUG:
        raise Http404
    try:
        data = json.loads(request.body.decode('utf-8'))['scenes']
        scenes.save(data)
    except (ValueError, KeyError, TypeError) as exc:
        return JsonResponse({'ok': False, 'error': str(exc)}, status=400)
    return JsonResponse({'ok': True, 'count': len(data)})


def privacy(request):
    """Polityka prywatnosci (tresc w szablonie core/privacy.html)."""
    return render(request, 'core/privacy.html')


def _page(request, template, title_path, extra=None, schema=()):
    """Podstrona z okruszkami w danych strukturalnych (+ ewentualne dodatkowe schematy)."""
    from . import seo
    ctx = {'page_schema': seo.to_json(seo.breadcrumbs(request, title_path), *schema)}
    ctx.update(extra or {})
    return render(request, template, ctx)


def pricing_page(request):
    """Cennik stron, narzedzi i opieki – strona pod zapytania typu "ile kosztuje strona internetowa"."""
    from . import seo, seo_content
    qas = seo_content.FAQ[:5]
    return _page(request, 'core/cennik.html', [('Cennik', '/cennik/')], {
        'base_options': pricing.BASE_OPTIONS, 'addons': pricing.ADDONS, 'included': pricing.INCLUDED,
        'extras': pricing.EXTRAS, 'care_plans': pricing.care_table(), 'care_periods': pricing.CARE_PERIODS, 'faq': qas,
        'guide': seo_content.PRICE_GUIDE,
    }, [seo.faq(qas)])


def cases_page(request):
    """Realizacje z opisem – tresc dla Google (historia pokazuje je na flagach)."""
    from . import portfolio, seo_content
    cases = [{**p, **seo_content.CASES.get(p['slug'], {})} for p in portfolio.PROJECTS]
    return _page(request, 'core/realizacje.html', [('Realizacje', '/realizacje/')], {'cases': cases})


def faq_page(request):
    from . import seo, seo_content
    return _page(request, 'core/pytania.html', [('Pytania i odpowiedzi', '/pytania/')],
                 {'faq': seo_content.FAQ}, [seo.faq(seo_content.FAQ)])


def area_page(request):
    from . import seo_content
    return _page(request, 'core/obszar.html', [('Obszar działania', '/obszar-dzialania/')], {
        'cities': seo_content.CITIES, 'nearby': seo_content.NEARBY, 'gmina': seo_content.GMINA_ANDRYCHOW,
        'home_town': seo_content.HOME_TOWN,
    })


def city_page(request, city):
    """Strona miasta (tylko z listy seo_content.CITIES – kazda z wlasna, lokalna trescia)."""
    from django.http import Http404
    from . import portfolio, seo, seo_content
    c = seo_content.CITY_BY_SLUG.get(city)
    if not c:
        raise Http404
    project = next((p for p in portfolio.PROJECTS if p['slug'] == c['case']), None)
    case = {**project, **seo_content.CASES.get(project['slug'], {})} if project else None
    others = [o for o in seo_content.CITIES if o['slug'] != city]
    return _page(request, 'core/miasto.html',
                 [('Obszar działania', '/obszar-dzialania/'), (f'Strony internetowe {c["name"]}', request.path)], {
                     'city': c, 'case': case, 'others': others, 'base_options': pricing.BASE_OPTIONS,
                 }, [seo.city_service(request, c), seo.faq(c['faq'])])


def wordpress_page(request):
    """Strony i sklepy na WordPressie (dla klientow, ktorzy szukaja wlasnie WordPressa)."""
    from . import seo, seo_content
    r = seo_content.WORDPRESS
    return _page(request, 'core/wordpress.html', [('Strony na WordPressie', '/strony-wordpress/')],
                 {'r': r, 'base_options': pricing.BASE_OPTIONS}, [seo.faq(r['faq'])])


def blog_list(request):
    """Lista wpisow na blogu."""
    from .models import BlogPost
    from .blog import ROW_WEIGHTS, THEMES
    posts = list(BlogPost.visible())
    # karty wpisow w rzedach o roznych szerokosciach i kolorach (jak poradnik /wycena/)
    rows, rest, k = [], posts, 0
    while rest:
        weights = ROW_WEIGHTS[k % len(ROW_WEIGHTS)]
        row, rest = rest[:len(weights)], rest[len(weights):]
        rows.append([{'post': p, 'w': w, 'theme': THEMES[(k * 3 + i) % len(THEMES)]} for i, (p, w) in enumerate(zip(row, weights))])
        k += 1
    return _page(request, 'core/blog_list.html', [('Blog', '/blog/')], {'posts': posts, 'rows': rows})


def blog_post(request, slug):
    """Pojedynczy wpis na blogu (dane strukturalne BlogPosting dla Google)."""
    from django.shortcuts import get_object_or_404
    from . import seo
    from .models import BlogPost
    post = get_object_or_404(BlogPost.visible(), slug=slug)
    url = seo.base_url(request)
    article = {
        '@context': 'https://schema.org', '@type': 'BlogPosting',
        'headline': post.title, 'description': post.description,
        'datePublished': post.published.isoformat(), 'dateModified': post.updated_at.date().isoformat(),
        'mainEntityOfPage': f'{url}{post.get_absolute_url()}',
        'author': {'@type': 'Person', 'name': settings.SITE_OWNER, 'url': f'{url}/'},
        'publisher': {'@id': f'{url}/#firma'},
        'inLanguage': 'pl-PL',
    }
    from .blog import card_rows
    others = BlogPost.visible().exclude(pk=post.pk)[:3]
    intro, cards = post.cards
    return _page(request, 'core/blog_post.html', [('Blog', '/blog/'), (post.title, post.get_absolute_url())],
                 {'post': post, 'others': others, 'intro': intro, 'first': cards[0] if cards else None,
                  'rows': card_rows(cards)}, [article])


def shop_page(request):
    """Sklep internetowy i zamowienia online (sklepy + restauracje)."""
    from . import seo, seo_content
    r = seo_content.SHOP
    return _page(request, 'core/sklep.html', [('Sklep internetowy i zamówienia online', '/sklep-internetowy/')],
                 {'r': r}, [seo.faq(r['faq'])])


def llms_txt(request):
    """/llms.txt – krotki opis firmy i oferty dla czatow AI (nowy, nieoficjalny standard)."""
    from . import seo_content
    url = f'{request.scheme}://{request.get_host()}'
    lines = [f'# {settings.SITE_NAME}', '',
             f'> {settings.SITE_TAGLINE}. Projekt, kod i wdrożenie: {settings.SITE_OWNER}. '
             f'Okolice Andrychowa ({seo_content.HOME_TOWN}), Wadowice, Kęty, Kozy – i zdalnie cała Polska.', '',
             f'Kontakt: tel. {settings.SITE_PHONE}, {settings.SITE_EMAIL}', '', '## Pakiety']
    for o in pricing.BASE_OPTIONS:
        price = f'od {o["price"]} zł' if o['price'] else 'wycena indywidualna'
        lines.append(f'- {o["label"]} – {price}, czas realizacji: {o["time"]}. {o["for"]} {o.get("wp", "")}'.rstrip())
    lines += ['', '## Narzędzia do wyboru (do pakietu)']
    for a in pricing.ADDONS:
        lines.append(f'- {a["label"]}: {a["info"]}')
    lines += ['', '## Usługi dodatkowe']
    for e in pricing.EXTRAS:
        price = f'od {e["price"]} zł' if e['price'] else e['price_note']
        lines.append(f'- {e["label"]} ({price}): {e["info"]}')
    lines += ['', '## Po starcie']
    for c in pricing.care_table():
        lines.append(f'- {c["label"]}: od {c["price_list"][-1]["monthly"]} zł/mies. (płatne rocznie). {c["hint"]}')
    lines += ['', '## Strony', f'- [Cennik]({url}/cennik/)', f'- [Realizacje]({url}/realizacje/)',
              f'- [Pytania i odpowiedzi]({url}/pytania/)', f'- [Sklep internetowy i zamówienia online]({url}/sklep-internetowy/)', f'- [Strony na WordPressie]({url}/strony-wordpress/)', f'- [Blog]({url}/blog/)',
              f'- [Obszar działania]({url}/obszar-dzialania/)', f'- [Wzór umowy]({url}/wzor-umowy/)']
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')


def contract(request):
    """Wzor umowy o wykonanie strony (tresc w core/umowa.py, plik .docx w static/docs/)."""
    from . import umowa
    return render(request, 'core/umowa.html', {
        'title': umowa.TITLE, 'lead': umowa.LEAD, 'parties': umowa.PARTIES,
        'sections': umowa.sections(), 'note': umowa.NOTE,
    })


def robots_txt(request):
    """/robots.txt – wszystko dla wyszukiwarek oprocz panelu admina, plus adres mapy strony."""
    # boty wyszukiwarek AI wpuszczone jawnie (ChatGPT, Claude, Perplexity) – strona ma byc polecana przez czaty
    ai_bots = ['OAI-SearchBot', 'ChatGPT-User', 'GPTBot', 'ClaudeBot', 'Claude-SearchBot', 'PerplexityBot']
    # /?wybor=... to linki "Zapytaj o pakiet" (wypelniaja formularz); dla Google to duplikaty strony glownej
    blocked = ['Disallow: /admin/', 'Disallow: /*?wybor=']
    lines = ['User-agent: *', *blocked, '']
    for bot in ai_bots:
        lines += [f'User-agent: {bot}', 'Allow: /', *blocked, '']
    lines.append(f'Sitemap: {request.build_absolute_uri("/sitemap.xml")}')
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')


def favicon(request):
    """/favicon.ico -> ikonka w static/ (adres liczony przy zadaniu – na serwerze nazwa ma numer wersji)."""
    return redirect(static('img/favicon.svg'), permanent=True)


# ---------- /wycena/: poradnik w kafelkach pod ruch z reklamy + lejek (core/wycena.py, model LandingVisit) ----------

VISIT_ID_RE = re.compile(r'^[0-9a-f-]{20,40}$')
LANDING_EVENTS = {'view', 'open', 'cta', 'author', 'fstart', 'phone', 'leave'}
LANDING_DAILY_CAP = 3000   # zabezpieczenie przed zalewem zdarzen (boty): ponad to nowych wizyt nie zapisujemy


def _source_kind(text):
    for prefix, kind in (('Reklama', 'reklama'), ('Kampania', 'reklama'), ('Google', 'google'), ('Bing', 'google'),
                         ('Facebook', 'facebook'), ('Czat AI', 'ai'), ('Link', 'link'), ('Wejście', 'bezpośrednio')):
        if text.startswith(prefix):
            return kind
    return 'inne'


def price_guide(request):
    """/wycena/ – "Ile kosztuje strona internetowa?" w kafelkach. Formularz na dole: imie + telefon albo e-mail."""
    from . import wycena
    from .forms import make_started_token
    from .models import LandingVisit
    errors, values = [], {}
    if request.method == 'POST':
        contact = request.POST.get('contact', '').strip()
        data = request.POST.copy()
        data['email'], data['phone'] = (contact, '') if '@' in contact else ('', contact)
        data['message'] = data.get('message', '').strip() or '(pytanie o wycenę z poradnika /wycena/)'
        form = ContactForm(data)
        if form.is_valid() and rate_limited(request):
            errors = [f'Z tego urządzenia wysłano już kilka wiadomości. Spróbuj za kilka minut albo zadzwoń: {settings.SITE_PHONE}.']
        elif form.is_valid():
            if not form.is_spam():
                msg = form.save()
                msg.email_sent = notify_by_email(msg)
                msg.save(update_fields=['email_sent'])
                visit = request.POST.get('visit', '')
                if VISIT_ID_RE.match(visit):
                    LandingVisit.objects.filter(visit_id=visit).update(submitted=True, author_seen=True, form_started=True)
            messages.success(request, 'Dzięki! Wiadomość dotarła. Odezwę się dziś albo najpóźniej jutro rano.')
            return redirect('/wycena/#kontakt')
        else:
            errors = [e for errs in form.errors.values() for e in errs]
            if not contact:
                errors = ['Podaj telefon albo e-mail, żebym mógł odpowiedzieć.'] + [e for e in errors if 'e-mail albo telefon' not in e]
        values = {k: request.POST.get(k, '') for k in ('name', 'contact', 'message')}
        if values['message'].startswith('(pytanie o wycenę'):
            values['message'] = ''
    return render(request, 'core/wycena.html', {
        'tiles': wycena.TILES, 'feature': wycena.FEATURE, 'rows': wycena.TILE_ROWS, 'errors': errors, 'values': values, 'started': make_started_token(),
        'google': get_google_reviews(),
    })


@csrf_exempt
@require_POST
def price_guide_event(request):
    """Zdarzenie z /wycena/ (navigator.sendBeacon z static/js/wycena.js). Bez ciasteczek, wiec bez tokenu CSRF:
    przyjmujemy tylko znane zdarzenia i liczby, nic, co mogloby cos zmienic poza licznikiem."""
    from django.utils import timezone
    from .models import LandingVisit
    from .source import describe
    from .wycena import TILE_NUMS
    try:
        data = json.loads(request.body[:2000] or b'{}')
    except ValueError:
        return HttpResponse(status=400)
    vid, event = str(data.get('v', '')), data.get('e')
    if not VISIT_ID_RE.match(vid) or event not in LANDING_EVENTS:
        return HttpResponse(status=400)
    # wlasne wejscia (zalogowany do panelu albo adres z LANDING_EXCLUDE_IPS) nie trafiaja do lejka
    if (request.user.is_authenticated and request.user.is_staff) or client_ip(request) in settings.LANDING_EXCLUDE_IPS:
        return HttpResponse(status=204)

    if event == 'view':
        today = timezone.localdate()
        if LandingVisit.objects.filter(created_at__date=today).count() < LANDING_DAILY_CAP:
            text = describe(str(data.get('src', '')))
            LandingVisit.objects.get_or_create(visit_id=vid, defaults={
                'source': text, 'source_kind': _source_kind(text),
                'device': 'telefon' if data.get('d') == 'm' else 'komputer'})
        return HttpResponse(status=204)

    visit = LandingVisit.objects.filter(visit_id=vid).first()
    if not visit:
        return HttpResponse(status=204)
    if event in ('open', 'cta'):
        try:
            num = int(data.get('t'))
        except (TypeError, ValueError):
            num = None
        field = 'opened' if event == 'open' else 'cta'
        current = getattr(visit, field)
        if num in TILE_NUMS and len(current) < 36:
            setattr(visit, field, f'{current},{num}' if current else str(num))
    elif event == 'author':
        visit.author_seen = True
    elif event == 'fstart':
        visit.form_started = visit.author_seen = True
    elif event == 'phone':
        visit.phone_clicked = True
    elif event == 'leave':
        try:
            visit.seconds = max(visit.seconds, min(int(data.get('s', 0)), 3600))
        except (TypeError, ValueError):
            pass
    visit.save()
    return HttpResponse(status=204)


# ---------- strona glowna: pomiar intro, czatu i formularza (static/js/home-stats.js, model HomeVisit) ----------

HOME_EVENTS = {'view', 'scene', 'skip', 'offer', 'calc', 'chat', 'ask', 'chatcta', 'contact', 'fstart', 'phone', 'leave'}
HOME_FLAGS = {'offer': 'offer_opened', 'calc': 'calc_opened', 'chat': 'chat_seen', 'chatcta': 'chat_cta',
              'contact': 'contact_seen', 'fstart': 'form_started', 'phone': 'phone_clicked'}
CHAT_ASKS = {'proces': 'p', 'realizacje': 'r', 'cena': 'c'}


@csrf_exempt
@require_POST
def home_event(request):
    """Zdarzenie ze strony glownej (navigator.sendBeacon). Zasady jak w price_guide_event: tylko znane zdarzenia i liczby."""
    from django.utils import timezone
    from .models import HomeVisit
    from .source import describe
    try:
        data = json.loads(request.body[:2000] or b'{}')
    except ValueError:
        return HttpResponse(status=400)
    vid, event = str(data.get('v', '')), data.get('e')
    if not VISIT_ID_RE.match(vid) or event not in HOME_EVENTS:
        return HttpResponse(status=400)
    if (request.user.is_authenticated and request.user.is_staff) or client_ip(request) in settings.LANDING_EXCLUDE_IPS:
        return HttpResponse(status=204)

    if event == 'view':
        if HomeVisit.objects.filter(created_at__date=timezone.localdate()).count() < LANDING_DAILY_CAP:
            text = describe(str(data.get('src', '')))
            HomeVisit.objects.get_or_create(visit_id=vid, defaults={
                'source': text, 'source_kind': _source_kind(text),
                'device': 'telefon' if data.get('d') == 'm' else 'komputer'})
        return HttpResponse(status=204)

    visit = HomeVisit.objects.filter(visit_id=vid).first()
    if not visit:
        return HttpResponse(status=204)
    try:
        num = min(max(int(data.get('n', 0)), 0), 50)
    except (TypeError, ValueError):
        num = 0
    if event == 'scene':
        visit.scene_max = max(visit.scene_max, num)
    elif event == 'skip':
        visit.skipped_at = num or 1
    elif event == 'ask':
        letter = CHAT_ASKS.get(data.get('k'))
        if letter and letter not in visit.chat_asks:
            visit.chat_asks += letter
    elif event == 'leave':
        try:
            visit.seconds = max(visit.seconds, min(int(data.get('s', 0)), 3600))
        except (TypeError, ValueError):
            pass
    else:
        setattr(visit, HOME_FLAGS[event], True)
    visit.save()
    return HttpResponse(status=204)
