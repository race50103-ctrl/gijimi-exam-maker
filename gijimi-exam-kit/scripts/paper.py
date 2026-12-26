"""Render simple worksheets and answer keys into separate DOCX files.

Run: python paper.py lesson.json new_directory [--logo school.png]
UTF-8 object: grade (7/8/9), subject, topic, kind (week/tutor), questions.
Optional: school, minutes, total (default 100), instructions.
Each question has text, answer, explanation and optional options, section,
lines (0..12), example (tutor only), source and link (teacher only).
Weekly tests require positive integer points for each item.
Use $x²+3x=4$ for simple inline math. No LaTeX, complex formulas or diagrams.
"""
import argparse
import json
import re
from pathlib import Path
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BLUE = '173857'


def validate(data):
    if data.get('grade') not in (7, 8, 9) or data.get('kind') not in ('week', 'tutor'):
        raise ValueError('年級或卷種錯誤')
    for k in ('subject', 'topic'):
        if not str(data.get(k, '')).strip():
            raise ValueError('缺少欄位 ' + k)
    if not data.get('questions'):
        raise ValueError('至少需要一題')
    weekly = data['kind'] == 'week'
    for i, q in enumerate(data['questions'], 1):
        for key in ('text', 'answer', 'explanation'):
            if not isinstance(q.get(key), str) or not q[key].strip():
                raise ValueError(f'第 {i} 題缺 {key}')
        lines = q.get('lines', 2)
        if type(lines) is not int or not 0 <= lines <= 12:
            raise ValueError('作答行數限 0 到 12')
        if weekly:
            if type(q.get('points')) is not int or q['points'] <= 0:
                raise ValueError('週考需填正整數配分')
            if q.get('example'):
                raise ValueError('週考不得附帶輔導示範')
        elif 'points' in q:
            raise ValueError('輔導不配分')
        if 'options' in q:
            opt = q['options']
            if not isinstance(opt, list) or not 2 <= len(opt) <= 6 or not all(
                    isinstance(x, str) and x.strip() for x in opt):
                raise ValueError('請檢查單選選項')
            if len(set(x.strip() for x in opt)) != len(opt) or q['answer'] not in list('ABCDEF'[:len(opt)]):
                raise ValueError('請檢查單選答案或重複選項')
    if weekly and sum(q['points'] for q in data['questions']) != data.get('total', 100):
        raise ValueError('配分加總與滿分不符')


def label(p, text, size=11, bold=False):
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    r.font.name = 'Noto Sans CJK TC'
    r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), r.font.name)
    if bold:
        r.font.color.rgb = RGBColor.from_string(BLUE)


def rich(p, text):
    if text.count('$') % 2:
        raise ValueError('公式缺少配對的 $')
    for i, part in enumerate(text.split('$')):
        if not part:
            continue
        if i % 2 == 0:
            label(p, part, 11.5)
            continue
        if re.search(r'[\\^_{}]', part):
            raise ValueError('複雜公式請用原生 Word 公式')
        root = OxmlElement('m:oMath')
        def token(parent, s):
            r = OxmlElement('m:r')
            fmt = OxmlElement('m:rPr')
            sty = OxmlElement('m:sty')
            sty.set(qn('m:val'), 'i' if re.fullmatch('[a-zA-Z]', s) else 'p')
            fmt.append(sty)
            r.append(fmt)
            val = OxmlElement('m:t')
            val.text = s
            r.append(val)
            parent.append(r)
        canonical = part.translate(str.maketrans('＋＝－-', '+=−−'))
        if re.search(r'(?<![0-9A-Za-z)])([²³])', canonical):
            raise ValueError('次方缺少底數或格式不支援')
        for base, power in re.findall(r'([^²³])([²³]?)', canonical):
            if power:
                sup = OxmlElement('m:sSup')
                for tag, v in [('e', base), ('sup', '2' if power == '²' else '3')]:
                    field = OxmlElement('m:' + tag)
                    token(field, v)
                    sup.append(field)
                root.append(sup)
            else:
                token(root, base)
        p._p.append(root)


def build(data, key=False, logo=None):
    validate(data)
    d = Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(1.6)
    sec.header_distance, sec.top_margin, sec.bottom_margin = Cm(.8), Cm(2.15), Cm(1.6)
    weekly = data['kind'] == 'week'
    title = '國' + '一二三'[data['grade'] - 7] + data['subject'] + ('週考卷' if weekly else '輔導卷')
    heading = sec.header.paragraphs[0]
    if logo:
        img = heading.add_run().add_picture(str(logo), width=Cm(2.8))
        if img.height > Cm(.9):
            img.width = round(img.width * Cm(.9) / img.height)
            img.height = Cm(.9)
        label(heading, '  ')
    label(heading, (data.get('school', '') + '  ' + title).strip(), 13, True)
    label(heading, '　教師解答' if key else '　班級 _____　座號 ____　姓名 __________', 10)
    meta = d.add_paragraph()
    label(meta, data['topic'], 12, True)
    if data.get('minutes'):
        label(meta, f"　{data['minutes']} 分鐘")
    label(meta, f"　滿分 {data.get('total', 100)} 分" if weekly else "　不計分")
    if data.get('instructions'):
        rich(d.add_paragraph(), data['instructions'])
    if key:
        widths = [1.2, 1.2, 4.8, 10.6] if weekly else [1.2, 5.3, 11.3]
        table = d.add_table(rows=0, cols=len(widths))
        table.style = 'Light Shading Accent 1'
        table.autofit = False
        for col, width in zip(table.columns, widths):
            col.width = Cm(width)
        hdr = table.add_row()
        hdr._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
        titles = ['題'] + (['分'] if weekly else []) + ['答案', '解題重點與題源']
        for c, title in zip(hdr.cells, titles):
            c.text = title
    for i, q in enumerate(data['questions'], 1):
        if key:
            row = table.add_row()
            row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
            detail = '\n'.join(q[k] for k in ('explanation', 'source', 'link') if q.get(k))
            vals = [str(i)] + ([str(q['points'])] if weekly else []) + [q['answer'], detail]
            for c, val in zip(row.cells, vals):
                rich(c.paragraphs[0], val)
            continue
        if q.get('section'):
            h = d.add_paragraph()
            label(h, q['section'], 12, True)
            h.paragraph_format.keep_with_next = True
        if q.get('example'):
            ex = d.add_paragraph()
            label(ex, '例　', 11, True)
            rich(ex, q['example'])
            ex.paragraph_format.keep_with_next = True
        p = d.add_paragraph()
        p.paragraph_format.keep_together = True
        p.paragraph_format.line_spacing = 1.2
        label(p, str(i) + ('（　）' if q.get('options') else '.  '), 11, True)
        rich(p, q['text'])
        if weekly:
            label(p, f"  ({q['points']} 分)", 9)
        if q.get('options'):
            rich(p, '\n' + '　　'.join(f'({chr(65+j)}) {opt}' for j, opt in enumerate(q['options'])))
        if q.get('lines', 2):
            p.paragraph_format.keep_with_next = True
            area = d.add_paragraph(' ')
            area.paragraph_format.line_spacing = Pt(q.get('lines', 2) * 19)
            area.paragraph_format.space_after = Pt(4)
    return d


def export(data, dest, logo=None):
    docs = [build(data, key, logo) for key in (False, True)]
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=False)
    for doc, name in zip(docs, ('student.docx', 'teacher.docx')):
        doc.save(dest / name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('dest', type=Path)
    parser.add_argument('--logo', type=Path)
    args = parser.parse_args()
    export(json.loads(args.source.read_text(encoding='utf-8-sig')), args.dest, args.logo)
