"""Plakietki na kartach wpisow (2026-12-14): zamiast numeru karty krotka nazwa tematu.
Do kazdego srodtytulu "## Tytul | napis" dopisujemy trzecia czesc: " | Plakietka" (core/blog.py: sections)."""
from django.db import migrations

PLAKIETKI = {
    'ile-kosztuje-strona-internetowa': {
        'Kreator, freelancer czy agencja?': 'Kto robi stronę',
        'Od czego zależy cena': 'Cena',
        'Koszty po uruchomieniu strony': 'Koszty po starcie',
        'Jak porównywać oferty': 'Porównanie ofert',
        'Moje ceny': 'Pikselkraft',
    },
    'wordpress-czy-strona-od-zera': {
        'Czym się różnią': 'Różnice',
        'Kiedy WordPress': 'WordPress',
        'Kiedy strona pisana od zera': 'Kod od zera',
        'A cena?': 'Cena',
        'Moja rada': 'Rada',
    },
    'ile-trwa-zrobienie-strony': {
        'Ile to trwa': 'Czas',
        'Jak wygląda współpraca': 'Współpraca',
        'Co przygotować': 'Materiały',
        'Co najczęściej opóźnia start': 'Opóźnienia',
        'Masz mało czasu?': 'Szybki start',
    },
    'wizytowka-google-i-strona-internetowa': {
        'Wizytówka Google: od tego zacznij': 'Wizytówka',
        'Opinie klientów': 'Opinie',
        'Co strona robi dla lokalnego SEO': 'SEO lokalne',
        'Podepnij Google Search Console': 'Search Console',
        'Czego się spodziewać': 'Efekty',
    },
}


def plakietki(apps, schema_editor):
    BlogPost = apps.get_model('core', 'BlogPost')
    for slug, mapa in PLAKIETKI.items():
        post = BlogPost.objects.filter(slug=slug).first()
        if not post:
            continue
        lines = []
        for line in post.body.replace('\r\n', '\n').split('\n'):
            if line.startswith('## '):
                parts = line[3:].split(' | ')
                label = mapa.get(parts[0].strip())
                if label and len(parts) == 2:   # tylko "## Tytul | napis" bez plakietki
                    line = f'{line} | {label}'
            lines.append(line)
        post.body = '\n'.join(lines)
        post.save(update_fields=['body'])


class Migration(migrations.Migration):
    dependencies = [('core', '0008_blog_karty')]
    operations = [migrations.RunPython(plakietki, migrations.RunPython.noop)]
