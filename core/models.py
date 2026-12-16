"""Modele bazy danych: wiadomosci z formularza kontaktowego i wpisy na blogu."""
from django.db import models


class ContactMessage(models.Model):
    """Wiadomosc wyslana formularzem kontaktowym. Zapisywana zawsze – nawet gdy e-mail nie dojdzie."""

    name = models.CharField('Imię', max_length=100)
    email = models.EmailField('E-mail', blank=True)
    phone = models.CharField('Telefon', max_length=30, blank=True)
    company = models.CharField('Firma / branża', max_length=150, blank=True)
    message = models.TextField('Wiadomość')
    estimate = models.CharField(
        'Wycena z kalkulatora', max_length=400, blank=True,
        help_text='Pakiet i narzędzia wybrane w formularzu albo kalkulatorze.')
    services = models.CharField(
        'Usługi dodatkowe i opieka', max_length=400, blank=True,
        help_text='Usługi dodatkowe i plan po starcie (Hosting / Opieka) zaznaczone w formularzu.')
    source = models.CharField(
        'Skąd przyszedł', max_length=300, blank=True,
        help_text='Reklama Google (z frazą), wyszukiwarka, Facebook, link z innej strony albo wejście bezpośrednie.')
    created_at = models.DateTimeField('Wysłano', auto_now_add=True)
    is_read = models.BooleanField('Przeczytana', default=False)
    email_sent = models.BooleanField('Powiadomienie e-mail wysłane', default=False, editable=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'wiadomość z formularza'
        verbose_name_plural = 'Wiadomości z formularza'

    def __str__(self):
        return f'{self.name} – {self.created_at:%d.%m.%Y %H:%M}'


class BlogPost(models.Model):
    """Wpis na blogu (/blog/). Tresc piszesz zwyklym tekstem – formatowanie opisane w core/blog.py."""

    title = models.CharField('Tytuł', max_length=150)
    slug = models.SlugField('Adres (część po /blog/)', max_length=160, unique=True,
                            help_text='Np. ile-kosztuje-strona-internetowa. Bez polskich znaków i spacji.')
    description = models.CharField('Opis dla Google', max_length=160,
                                   help_text='Do 160 znaków. Pokazuje się pod tytułem w wynikach wyszukiwania.')
    lead = models.TextField('Wstęp', help_text='1–3 zdania na początek wpisu i na liście wpisów.')
    body = models.TextField('Treść', help_text='Każdy „## śródtytuł” to osobna karta. „## Tytuł | 4 / błędy” = duży napis na karcie, '
                                               'pierwsza linia „> zdanie” = zapowiedź karty. Dalej: - punkt listy, **pogrubienie**, '
                                               '[tekst](/adres/), pusta linia = nowy akapit.')
    card_visual = models.CharField('Nagłówek na karcie (lista bloga)', max_length=80, blank=True,
                                   help_text='Krótko, tak jak ludzie wpisują w Google, np. „Ile trwa zrobienie strony?”. Puste = tytuł wpisu.')
    published = models.DateField('Data publikacji')
    is_published = models.BooleanField('Opublikowany', default=True, help_text='Odznacz, żeby ukryć wpis na stronie.')
    updated_at = models.DateTimeField('Ostatnia zmiana', auto_now=True)

    class Meta:
        ordering = ['-published', '-id']
        verbose_name = 'wpis na blogu'
        verbose_name_plural = 'Blog'

    def __str__(self):
        return self.title

    @classmethod
    def visible(cls):
        """Wpisy widoczne na stronie: opublikowane i z data publikacji nie pozniejsza niz dzis.
        Wpis z data w przyszlosci pojawia sie sam tego dnia (lista, wpis, mapa strony)."""
        from django.utils import timezone
        return cls.objects.filter(is_published=True, published__lte=timezone.localdate())

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('core:blog_post', args=[self.slug])

    @property
    def body_html(self):
        from .blog import render
        return render(self.body)

    @property
    def cards(self):
        """(wstep_html, karty) – wpis podzielony na karty-rozdzialy (core/blog.py: sections)."""
        from .blog import sections
        return sections(self.body)

    @property
    def minutes(self):
        """Szacowany czas czytania (ok. 200 slow na minute)."""
        return max(1, round(len(f'{self.lead} {self.body}'.split()) / 200))


class LandingVisit(models.Model):
    """Jedna wizyta na stronie /wycena/ – do sprawdzenia, gdzie klient sie gubi (lejek w panelu admina).

    Bez cookies i bez danych osobowych: identyfikator wizyty losuje przegladarka przy kazdym wczytaniu strony
    i nie jest nigdzie zapisywany; nie zapisujemy adresu IP. Wiadomosc z formularza nie jest z wizyta powiazana,
    zaznaczamy tylko, ze formularz zostal wyslany."""

    visit_id = models.CharField(max_length=40, unique=True, editable=False)
    page = models.CharField('Strona', max_length=30, default='wycena')
    created_at = models.DateTimeField('Wejście', auto_now_add=True)
    source = models.CharField('Skąd przyszedł', max_length=300, blank=True)
    source_kind = models.CharField('Źródło', max_length=20, blank=True)
    device = models.CharField('Urządzenie', max_length=10, blank=True)
    opened = models.CharField('Otwarte kafelki (po kolei)', max_length=80, blank=True)
    cta = models.CharField('Kliknięte „Wycena” (z kafelka)', max_length=40, blank=True)
    author_seen = models.BooleanField('Doszedł do formularza', default=False)
    form_started = models.BooleanField('Zaczął wypełniać', default=False)
    phone_clicked = models.BooleanField('Kliknął telefon', default=False)
    submitted = models.BooleanField('Wysłał formularz', default=False)
    seconds = models.PositiveIntegerField('Czas na stronie (s)', default=0)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'wizyta na /wycena/'
        verbose_name_plural = 'Lejek /wycena/'

    def __str__(self):
        return f'{self.created_at:%d.%m %H:%M} · {self.source_kind or "?"} · {self.opened or "—"}'

    @property
    def opened_list(self):
        return [int(n) for n in self.opened.split(',') if n.isdigit()]


class HomeVisit(models.Model):
    """Jedna wizyta na stronie glownej – czy intro pomaga, czy odstrasza (lejek w panelu admina).
    Zasady jak w LandingVisit: bez cookies, bez adresu IP, identyfikator wizyty losowany przy kazdym wczytaniu."""

    visit_id = models.CharField(max_length=40, unique=True, editable=False)
    created_at = models.DateTimeField('Wejście', auto_now_add=True)
    source = models.CharField('Skąd przyszedł', max_length=300, blank=True)
    source_kind = models.CharField('Źródło', max_length=20, blank=True)
    device = models.CharField('Urządzenie', max_length=10, blank=True)
    scene_max = models.PositiveSmallIntegerField('Najdalsza scena intro', default=1)
    skipped_at = models.PositiveSmallIntegerField('„Pomiń intro” na scenie', null=True, blank=True)
    offer_opened = models.BooleanField('Otworzył ofertę w intro', default=False)
    calc_opened = models.BooleanField('Otworzył wycenę w intro', default=False)
    chat_seen = models.BooleanField('Doszedł do czatu', default=False)
    chat_asks = models.CharField('Pytania w czacie (p/r/c)', max_length=10, blank=True)
    chat_cta = models.BooleanField('„Napisz do mnie” w czacie', default=False)
    contact_seen = models.BooleanField('Doszedł do formularza', default=False)
    form_started = models.BooleanField('Zaczął wypełniać', default=False)
    phone_clicked = models.BooleanField('Kliknął telefon', default=False)
    submitted = models.CharField('Wysłał wiadomość', max_length=12, blank=True)   # "formularz" albo "kalkulator"
    seconds = models.PositiveIntegerField('Czas na stronie (s)', default=0)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'wizyta na stronie głównej'
        verbose_name_plural = 'Lejek strony głównej'

    def __str__(self):
        return f'{self.created_at:%d.%m %H:%M} · {self.source_kind or "?"} · scena {self.scene_max}'
