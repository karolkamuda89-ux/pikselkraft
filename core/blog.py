"""Blog: zamiana prostego tekstu wpisu na HTML.

Wpis w panelu piszesz zwyklym tekstem:
  ## Srodtytul           -> <h2>
  ### Mniejszy srodtytul  -> <h3>
  - punkt listy          -> lista punktowana
  1. punkt               -> lista numerowana
  **pogrubienie**        -> <strong>
  [tekst](/adres/)       -> link
  pusta linia            -> nowy akapit
Tekst jest najpierw ekranowany (html.escape), wiec wpis nie moze wstrzyknac na strone wlasnego HTML ani skryptow.
"""
import html
import re

from django.utils.safestring import mark_safe

_LINK = re.compile(r'\[([^\]]+)\]\(((?:https?://|/)[^)\s]*)\)')
_BOLD = re.compile(r'\*\*(.+?)\*\*')


def _inline(text):
    text = html.escape(text, quote=False)
    text = _BOLD.sub(r'<strong>\1</strong>', text)

    def link(m):
        url = m.group(2).replace('"', '%22')
        ext = url.startswith('http') and 'pikselkraft.pl' not in url
        attrs = ' target="_blank" rel="noopener"' if ext else ''
        return f'<a href="{url}"{attrs}>{m.group(1)}</a>'
    return _LINK.sub(link, text)


def render(body):
    """Tekst wpisu -> bezpieczny HTML."""
    out, para, lst, lst_tag = [], [], [], None

    def flush_para():
        if para:
            out.append('<p>' + ' '.join(_inline(p) for p in para) + '</p>')
            para.clear()

    def flush_list():
        nonlocal lst_tag
        if lst:
            out.append(f'<{lst_tag}>' + ''.join(f'<li>{_inline(i)}</li>' for i in lst) + f'</{lst_tag}>')
            lst.clear()
        lst_tag = None

    for raw in (body or '').replace('\r\n', '\n').split('\n'):
        line = raw.strip()
        num = re.match(r'^\d+[.)]\s+(.*)', line)
        if not line:
            flush_para(); flush_list()
        elif line.startswith('### '):
            flush_para(); flush_list(); out.append(f'<h3>{_inline(line[4:])}</h3>')
        elif line.startswith('## '):
            flush_para(); flush_list(); out.append(f'<h2>{_inline(line[3:])}</h2>')
        elif line.startswith('- ') or num:
            flush_para()
            tag = 'ol' if num else 'ul'
            if lst_tag and lst_tag != tag:
                flush_list()
            lst_tag = tag
            lst.append(num.group(1) if num else line[2:])
        else:
            flush_list(); para.append(line)
    flush_para(); flush_list()
    return mark_safe('\n'.join(out))


# ---------- wpis jako karty-rozdzialy (templates/core/blog_post.html, styl jak /wycena/) ----------
# Kazdy srodtytul "## " to osobna karta. Dodatkowo (opcjonalnie):
#   ## Tytul karty | 800 → 8000      -> duzy napis na karcie ("|" oddziela tytul od napisu)
#   ## Tytul karty | 4 / błędy       -> duzy napis "4" i podpis "błędy"
#   ## Tytul karty | 4 / błędy | Błędy  -> trzecia czesc: plakietka w rogu karty (bez niej: numer karty)
#   > Jedno zdanie zapowiedzi          -> pierwsza linia sekcji: zapowiedz na zamknietej karcie
# Bez napisu karta pokazuje swoj numer, bez zapowiedzi – pierwsze zdanie tekstu.
THEMES = ['ember', 'green', 'slate', 'lime', 'cream', 'ink']
ROW_WEIGHTS = [[1.5, 1, 1], [1, 1.6], [1, 1, 1.5], [1.6, 1]]
_TAGS = re.compile(r'\*\*|\[([^\]]+)\]\([^)]*\)')


def _plain(text):
    return _TAGS.sub(lambda m: m.group(1) or '', text).strip()


def _visual(text):
    big, _, cap = (p.strip() for p in text.partition(' / '))
    if not big:
        return ''
    size = 'v-big' if len(big) <= 5 else 'v-mid'
    out = f'<span class="{size}">{html.escape(big)}</span>'
    if cap:
        out += f'<span class="v-cap">{html.escape(cap)}</span>'
    return out


def sections(body):
    """Tekst wpisu -> (wstep_html, [karty]). Karta: num, title, visual, teaser, body, theme, w, next, next_title."""
    intro, cards, current = [], [], None
    for raw in (body or '').replace('\r\n', '\n').split('\n'):
        line = raw.strip()
        if line.startswith('## '):
            parts = [x.strip() for x in line[3:].split(' | ')] + ['', '']
            current = {'title': _plain(parts[0]), 'visual_text': parts[1], 'label': _plain(parts[2]), 'teaser': '', 'lines': []}
            cards.append(current)
        elif current is None:
            intro.append(raw)
        elif line.startswith('> ') and not current['lines'] and not current['teaser']:
            current['teaser'] = _plain(line[2:])
        else:
            current['lines'].append(raw)

    for i, c in enumerate(cards):
        text = '\n'.join(c.pop('lines')).strip()
        if not c['teaser']:
            first = next((l.strip() for l in text.split('\n') if l.strip() and not l.strip().startswith(('#', '-', '1.'))), '')
            sentence = re.split(r'(?<=[.!?])\s', _plain(first), maxsplit=1)[0]
            c['teaser'] = sentence if len(sentence) <= 150 else sentence[:147].rsplit(' ', 1)[0] + '…'
        c['num'] = i + 1
        c['body'] = render(text)
        c['visual'] = _visual(c.pop('visual_text')) or f'<span class="v-big">{i + 1:02d}</span>'
        c['theme'] = THEMES[i % len(THEMES)]
    for i, c in enumerate(cards):
        nxt = cards[i + 1] if i + 1 < len(cards) else None
        c['next'], c['next_title'] = (nxt['num'], nxt['title']) if nxt else (None, '')
    return render('\n'.join(intro)), cards


def card_rows(cards):
    """Karty -> rzedy o roznych szerokosciach (pierwsza karta osobno, na cala szerokosc i otwarta)."""
    rows, rest, k = [], list(cards[1:]), 0
    while rest:
        weights = ROW_WEIGHTS[k % len(ROW_WEIGHTS)]
        row, rest = rest[:len(weights)], rest[len(weights):]
        for card, w in zip(row, weights):
            card['w'] = w
        rows.append(row)
        k += 1
    return rows
