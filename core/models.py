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
    body = models.TextField('Treść', help_text='## śródtytuł, - punkt listy, **pogrubienie**, [tekst](/adres/), pusta linia = nowy akapit.')
    published = models.DateField('Data publikacji')
    is_published = models.BooleanField('Opublikowany', default=True, help_text='Odznacz, żeby ukryć wpis na stronie.')
    updated_at = models.DateTimeField('Ostatnia zmiana', auto_now=True)

    class Meta:
        ordering = ['-published', '-id']
        verbose_name = 'wpis na blogu'
        verbose_name_plural = 'Blog'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('core:blog_post', args=[self.slug])

    @property
    def body_html(self):
        from .blog import render
        return render(self.body)

    @property
    def minutes(self):
        """Szacowany czas czytania (ok. 200 slow na minute)."""
        return max(1, round(len(f'{self.lead} {self.body}'.split()) / 200))
