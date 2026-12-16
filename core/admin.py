"""Panel administracyjny (/admin/): wiadomosci z formularza kontaktowego i blog."""
from django.contrib import admin

from .models import BlogPost, ContactMessage, HomeVisit, LandingVisit

admin.site.site_header = 'Pikselkraft – panel'
admin.site.site_title = 'Pikselkraft'
admin.site.index_title = 'Zarządzanie stroną'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'estimate', 'source', 'created_at', 'is_read', 'email_sent']
    list_filter = ['is_read', 'created_at']
    list_editable = ['is_read']
    search_fields = ['name', 'email', 'phone', 'company', 'message']
    readonly_fields = ['name', 'email', 'phone', 'company', 'message', 'estimate', 'services', 'source', 'created_at', 'email_sent']

    def has_add_permission(self, request):
        # Wiadomosci przychodza tylko z formularza na stronie
        return False


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'published', 'is_published', 'updated_at']
    list_filter = ['is_published']
    list_editable = ['is_published']
    search_fields = ['title', 'lead', 'body']
    prepopulated_fields = {'slug': ['title']}
    fields = ['title', 'slug', 'published', 'is_published', 'description', 'lead', 'card_visual', 'body']


@admin.register(LandingVisit)
class LandingVisitAdmin(admin.ModelAdmin):
    """Lejek strony /wycena/: nad lista podsumowanie (wejscia -> kafelki -> formularz) dla wybranych filtrow."""
    list_display = ['created_at', 'source_kind', 'device', 'opened', 'cta', 'author_seen', 'form_started', 'submitted', 'phone_clicked', 'seconds']
    list_filter = ['source_kind', 'device', 'submitted', 'created_at']
    readonly_fields = [f.name for f in LandingVisit._meta.fields]
    change_list_template = 'admin/core/landingvisit/change_list.html'

    def has_add_permission(self, request):
        return False

    def changelist_view(self, request, extra_context=None):
        from .wycena import TILES
        response = super().changelist_view(request, extra_context)
        try:
            visits = list(response.context_data['cl'].queryset)
        except (AttributeError, KeyError):
            return response
        total = len(visits)
        pct = lambda n, of=total: round(100 * n / of) if of else 0
        sent = [v for v in visits if v.submitted]
        rest = [v for v in visits if not v.submitted]
        steps = [('Wejścia', total)] + [
            (label, sum(1 for v in visits if test(v))) for label, test in (
                ('Otworzył co najmniej 1 kafelek', lambda v: v.opened),
                ('Kliknął „Wycena” na karcie', lambda v: v.cta),
                ('Doszedł do formularza', lambda v: v.author_seen),
                ('Zaczął wypełniać', lambda v: v.form_started),
                ('Wysłał formularz', lambda v: v.submitted),
                ('Kliknął telefon', lambda v: v.phone_clicked))]
        tiles = []
        for t in TILES[1:]:   # kafelek 1 jest otwarty od startu
            opened = lambda v: t['num'] in v.opened_list
            tiles.append({'num': t['num'], 'title': t['title'], 'all': pct(sum(1 for v in visits if opened(v))),
                          'sent': pct(sum(1 for v in sent if opened(v)), len(sent)),
                          'rest': pct(sum(1 for v in rest if opened(v)), len(rest)),
                          'first': sum(1 for v in visits if v.opened_list[:1] == [t['num']]),
                          'cta': sum(1 for v in visits if str(t['num']) in v.cta.split(','))})
        cta_feature = sum(1 for v in visits if '1' in v.cta.split(','))
        response.context_data['funnel'] = {
            'steps': [{'label': label, 'n': n, 'pct': pct(n)} for label, n in steps],
            'tiles': tiles, 'sent': len(sent), 'total': total, 'cta_feature': cta_feature,
            'avg_seconds': round(sum(v.seconds for v in visits) / total) if total else 0,
        }
        return response


@admin.register(HomeVisit)
class HomeVisitAdmin(admin.ModelAdmin):
    """Lejek strony glownej: nad lista podsumowanie (intro -> czat -> formularz) dla wybranych filtrow."""
    list_display = ['created_at', 'source_kind', 'device', 'scene_max', 'skipped_at', 'offer_opened', 'calc_opened',
                    'chat_seen', 'chat_asks', 'contact_seen', 'form_started', 'submitted', 'phone_clicked', 'seconds']
    list_filter = ['source_kind', 'device', 'submitted', 'created_at']
    readonly_fields = [f.name for f in HomeVisit._meta.fields]
    change_list_template = 'admin/core/homevisit/change_list.html'

    def has_add_permission(self, request):
        return False

    def changelist_view(self, request, extra_context=None):
        response = super().changelist_view(request, extra_context)
        try:
            visits = list(response.context_data['cl'].queryset)
        except (AttributeError, KeyError):
            return response
        total = len(visits)
        pct = lambda n, of=total: round(100 * n / of) if of else 0
        count = lambda test, of=visits: sum(1 for v in of if test(v))
        steps = [('Wejścia', total)] + [(label, count(test)) for label, test in (
            ('Przeszedł dalej niż 1. scena intro', lambda v: v.scene_max > 1),
            ('Kliknął „Pomiń intro”', lambda v: v.skipped_at),
            ('Otworzył ofertę w intro', lambda v: v.offer_opened),
            ('Otworzył wycenę w intro', lambda v: v.calc_opened),
            ('Doszedł do czatu', lambda v: v.chat_seen),
            ('Zadał pytanie w czacie', lambda v: v.chat_asks),
            ('Doszedł do formularza', lambda v: v.contact_seen),
            ('Zaczął wypełniać', lambda v: v.form_started),
            ('Wysłał wiadomość', lambda v: v.submitted),
            ('Kliknął telefon', lambda v: v.phone_clicked))]
        # czy intro odstrasza: ci, ktorzy je pomineli, i reszta – ilu z nich doszlo do czatu i formularza
        groups = []
        for label, test in (('Pominęli intro', lambda v: v.skipped_at), ('Nie pominęli', lambda v: not v.skipped_at)):
            g = [v for v in visits if test(v)]
            groups.append({'label': label, 'n': len(g), 'chat': pct(count(lambda v: v.chat_seen, g), len(g)),
                           'contact': pct(count(lambda v: v.contact_seen, g), len(g)), 'sent': count(lambda v: v.submitted, g)})
        scenes, skips = {}, {}
        for v in visits:
            scenes[v.scene_max] = scenes.get(v.scene_max, 0) + 1
            if v.skipped_at:
                skips[v.skipped_at] = skips.get(v.skipped_at, 0) + 1
        asks = [(name, count(lambda v, l=letter: l in v.chat_asks)) for name, letter in
                (('Jak wygląda współpraca?', 'p'), ('Co już zrobiłeś?', 'r'), ('Ile to kosztuje?', 'c'))]
        response.context_data['funnel'] = {
            'steps': [{'label': label, 'n': n, 'pct': pct(n)} for label, n in steps],
            'groups': groups, 'total': total,
            'scenes': [{'n': n, 'count': c, 'pct': pct(c)} for n, c in sorted(scenes.items())],
            'skips': ', '.join(f'scena {n}: {c}' for n, c in sorted(skips.items())),
            'asks': [{'label': label, 'n': n} for label, n in asks],
            'chat_cta': count(lambda v: v.chat_cta),
            'avg_seconds': round(sum(v.seconds for v in visits) / total) if total else 0,
        }
        return response
