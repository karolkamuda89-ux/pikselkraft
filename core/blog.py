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
