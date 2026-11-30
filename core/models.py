"""Modele bazy danych: wiadomosci z formularza kontaktowego."""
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
    created_at = models.DateTimeField('Wysłano', auto_now_add=True)
    is_read = models.BooleanField('Przeczytana', default=False)
    email_sent = models.BooleanField('Powiadomienie e-mail wysłane', default=False, editable=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'wiadomość z formularza'
        verbose_name_plural = 'Wiadomości z formularza'

    def __str__(self):
        return f'{self.name} – {self.created_at:%d.%m.%Y %H:%M}'
