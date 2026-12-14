"""Karta wpisu na liscie bloga: zamiast napisu-grafiki ("Mapy", "3–28") naglowek w formie pytania, ktore ludzie
wpisuja w Google (2026-12-14). Pole card_visual dluzsze (80 znakow)."""
from django.db import migrations, models

NAGLOWKI = {
    'ile-kosztuje-strona-internetowa': 'Ile kosztuje strona internetowa?',
    'wordpress-czy-strona-od-zera': 'WordPress: wady i zalety',
    'ile-trwa-zrobienie-strony': 'Ile trwa zrobienie strony?',
    'wizytowka-google-i-strona-internetowa': 'Jak zdobywać klientów z okolicy?',
}


def naglowki(apps, schema_editor):
    BlogPost = apps.get_model('core', 'BlogPost')
    for slug, tekst in NAGLOWKI.items():
        BlogPost.objects.filter(slug=slug).update(card_visual=tekst)


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0009_blog_plakietki'),
    ]

    operations = [
        migrations.AlterField(
            model_name='blogpost',
            name='card_visual',
            field=models.CharField(blank=True, help_text='Krótko, tak jak ludzie wpisują w Google, np. „Ile trwa zrobienie strony?”. Puste = tytuł wpisu.', max_length=80, verbose_name='Nagłówek na karcie (lista bloga)'),
        ),
        migrations.RunPython(naglowki, migrations.RunPython.noop),
    ]
