"""Widoki strony Pikselkraft.

Dane marki (telefon, e-mail) trafiaja do kazdego szablonu automatycznie
przez context processor `core.context_processors.site_info`.
"""
import json
import logging
import time

from django.conf import settings
from django.contrib import messages
from django.core.cache import cache
from django.core.mail import EmailMessage
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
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
    posts = BlogPost.objects.filter(is_published=True)
    return _page(request, 'core/blog_list.html', [('Blog', '/blog/')], {'posts': posts})


def blog_post(request, slug):
    """Pojedynczy wpis na blogu (dane strukturalne BlogPosting dla Google)."""
    from django.shortcuts import get_object_or_404
    from . import seo
    from .models import BlogPost
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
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
    others = BlogPost.objects.filter(is_published=True).exclude(pk=post.pk)[:3]
    return _page(request, 'core/blog_post.html', [('Blog', '/blog/'), (post.title, post.get_absolute_url())],
                 {'post': post, 'others': others}, [article])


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
