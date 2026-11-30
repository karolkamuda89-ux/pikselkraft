"""Generuje plik static/docs/wzor-umowy-pikselkraft.docx z tresci w core/umowa.py.

Uruchomic po kazdej zmianie tresci wzoru (python-docx potrzebny tylko tutaj – strona go nie uzywa):
    pip install python-docx
    python scripts/wzor_umowy_docx.py
"""
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core import umowa  # noqa: E402

OUT = ROOT / 'static' / 'docs' / 'wzor-umowy-pikselkraft.docx'


def main():
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)          # A4
    for side in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(sec, side, Cm(2.2))
    base = doc.styles['Normal']
    base.font.name, base.font.size = 'Calibri', Pt(11)
    base.paragraph_format.space_after = Pt(4)

    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run(umowa.TITLE)
    r.bold, r.font.size = True, Pt(15)
    note = doc.add_paragraph(umowa.NOTE)
    note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    note.runs[0].italic, note.runs[0].font.size = True, Pt(9)

    for line in umowa.PARTIES:
        doc.add_paragraph(line)

    for title, items in umowa.sections():
        h = doc.add_paragraph()
        h.paragraph_format.space_before, h.paragraph_format.keep_with_next = Pt(12), True
        h.add_run(title).bold = True
        for n, item in enumerate(items, 1):
            p = doc.add_paragraph(f'{n}. {item["text"]}')
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(0.6), Cm(-0.6)
            for k, point in enumerate(item['points']):
                q = doc.add_paragraph(f'{chr(97 + k)}) {point}')
                q.paragraph_format.left_indent, q.paragraph_format.first_line_indent = Cm(1.3), Cm(-0.6)
                q.paragraph_format.space_after = Pt(2)

    sign = doc.add_paragraph('\n\n.................................................\t\t.................................................\n'
                             'Zleceniodawca\t\t\t\t\t\tZleceniobiorca')
    sign.paragraph_format.space_before = Pt(30)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print('zapisano', OUT)


if __name__ == '__main__':
    main()
