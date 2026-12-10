"""Formularz kontaktowy.

Ochrona przed spamem (bez CAPTCHA), jak w projekcie Auto Szyby:
  1. pulapka (honeypot) – ukryte pole "website", ktore wypelniaja tylko boty,
  2. podpisany znacznik czasu – formularz wyslany szybciej niz MIN_SECONDS od otwarcia strony to bot,
  3. limit wysylek z jednego adresu IP – w widoku (core/views.py).
Boty z punktow 1–2 dostaja komunikat "wyslano", ale nic sie nie zapisuje.
"""
import time

from django import forms
from django.core import signing

from . import pricing
from .models import ContactMessage
from .source import describe as describe_source

TOKEN_SALT = 'formularz-kontaktowy'
MIN_SECONDS = 3            # czlowiek nie wypelni formularza szybciej
MAX_AGE = 4 * 60 * 60      # znacznik wazny 4 godziny


def make_started_token(timestamp=None):
    """Podpisany znacznik czasu otwarcia formularza (ukryte pole "started")."""
    return signing.dumps(timestamp if timestamp is not None else time.time(), salt=TOKEN_SALT)


class ContactForm(forms.ModelForm):
    consent = forms.BooleanField(
        required=True,
        label='Wyrażam zgodę na przetwarzanie moich danych w celu odpowiedzi na zapytanie.',
        error_messages={'required': 'Zaznacz zgodę, żebym mógł odpowiedzieć.'})
    # Pulapka na boty: pole ukryte w CSS, czlowiek zostawia je puste
    website = forms.CharField(required=False, label='Strona WWW')
    # Formularz zaczyna sie od wyboru: pakiet, uslugi dodatkowe, plan po starcie. Klikniecia na stronie (kafelki, cennik,
    # kalkulator) zaznaczaja te pola (static/js/main.js). Narzedzia z kalkulatora ida ukrytym polem calc_addons;
    # kwote liczy serwer w pricing.describe().
    calc_base = forms.ChoiceField(
        required=False, label='Pakiet', widget=forms.RadioSelect,
        choices=[(b['id'], f'{b["label"]} · ' + (f'od {b["price"]} zł' if b['price'] else 'wycena indywidualna'))
                 for b in pricing.BASE_OPTIONS] + [('', 'Jeszcze nie wiem')])
    calc_addons = forms.CharField(required=False, widget=forms.HiddenInput)
    # skad przyszedl klient – wypelnia main.js (sekcja 5), opis sklada core/source.py
    source = forms.CharField(required=False, widget=forms.HiddenInput)
    extras = forms.MultipleChoiceField(
        required=False, label='Usługi dodatkowe', widget=forms.CheckboxSelectMultiple,
        choices=[(e['id'], e['label']) for e in pricing.EXTRAS])
    care = forms.ChoiceField(
        required=False, label='Po starcie', widget=forms.RadioSelect,
        choices=[(c['id'], c['label']) for c in pricing.CARE_PLANS] + [('', 'Zdecyduję później')])

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'company', 'message']
        labels = {
            'name': 'Imię i nazwisko',
            'email': 'E-mail',
            'phone': 'Telefon',
            'company': 'Firma / branża (opcjonalnie)',
            'message': 'Wiadomość',
        }
        widgets = {
            'name': forms.TextInput(attrs={'autocomplete': 'name', 'placeholder': 'Jan Kowalski'}),
            'email': forms.EmailInput(attrs={'autocomplete': 'email', 'placeholder': 'jan@firma.pl'}),
            'phone': forms.TextInput(attrs={'autocomplete': 'tel', 'inputmode': 'tel', 'placeholder': '600 000 000'}),
            'company': forms.TextInput(attrs={'placeholder': 'np. warsztat samochodowy, Pleszew'}),
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Czym się zajmujesz i czego potrzebujesz? Masz już stronę albo domenę?'}),
        }
        error_messages = {
            'name': {'required': 'Podaj imię i nazwisko.'},
            'email': {'invalid': 'Sprawdź adres e-mail.'},
            'message': {'required': 'Napisz kilka słów o projekcie.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.is_bot = False
        # wiadomosc nieobowiazkowa, gdy klient cos zaznaczyl (sprawdzane w clean)
        self.fields['message'].required = False

        self.fields['message'].widget.attrs['placeholder'] = 'Opisz krótko firmę i czego potrzebujesz. Masz już stronę albo domenę?'

    @property
    def started_token(self):
        """Swiezy znacznik do szablonu – takze przy ponownym wyswietleniu formularza z bledami."""
        return make_started_token()

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        if phone and len([c for c in phone if c.isdigit()]) < 9:
            raise forms.ValidationError('Numer telefonu powinien mieć co najmniej 9 cyfr.')
        return phone

    def clean(self):
        cleaned = super().clean()
        # Potrzebny choc jeden sposob kontaktu
        if not cleaned.get('email') and not cleaned.get('phone') and 'email' not in self.errors:
            self.add_error('email', 'Podaj e-mail albo telefon, żebym mógł odpowiedzieć.')
        picked = cleaned.get('calc_base') or cleaned.get('extras') or cleaned.get('care')
        if not (cleaned.get('message') or '').strip() and not picked:
            self.add_error('message', 'Wybierz pakiet albo usługę powyżej albo napisz kilka słów o projekcie.')

        token = self.data.get('started', '')
        expired_msg = 'Formularz był otwarty bardzo długo. Sprawdź dane i kliknij „Wyślij” jeszcze raz.'
        try:
            started = float(signing.loads(token, salt=TOKEN_SALT, max_age=MAX_AGE))
        except signing.SignatureExpired:
            raise forms.ValidationError(expired_msg)
        except (signing.BadSignature, TypeError, ValueError):
            # Brak albo podrobiony znacznik: wysylka z pominieciem strony – bot
            self.is_bot = True
            return cleaned
        elapsed = time.time() - started
        if elapsed > MAX_AGE:
            raise forms.ValidationError(expired_msg)
        if elapsed < MIN_SECONDS:
            self.is_bot = True
        return cleaned

    def is_spam(self):
        return self.is_bot or bool(self.cleaned_data.get('website'))

    def save(self, commit=True):
        msg = super().save(commit=False)
        addons = [a for a in self.cleaned_data.get('calc_addons', '').split(',') if a]
        msg.estimate = pricing.describe(self.cleaned_data.get('calc_base', ''), addons)
        parts = []
        extras = [e['label'] for e in pricing.EXTRAS if e['id'] in self.cleaned_data.get('extras', [])]
        if extras:
            parts.append('Usługi: ' + ', '.join(extras))
        care = next((c['label'] for c in pricing.CARE_PLANS if c['id'] == self.cleaned_data.get('care')), '')
        if care:
            parts.append('Po starcie: ' + care)
        msg.services = '; '.join(parts)
        msg.source = describe_source(self.cleaned_data.get('source', ''))
        msg.message = (msg.message or '').strip() or '(bez wiadomości – wybór z formularza)'
        if not (msg.name or '').strip():
            msg.name = f'Z kalkulatora: {msg.email or msg.phone}'
        if commit:
            msg.save()
        return msg
