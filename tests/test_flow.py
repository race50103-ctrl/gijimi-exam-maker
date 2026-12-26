"""Check the demo's cohort boundary, document separation and operator styles."""
import sys
import tempfile
import unittest
from pathlib import Path

from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'gijimi-exam-kit' / 'scripts'))
import diagnose
import paper


def data(name):
    return diagnose.read(ROOT / 'examples' / (name + '.json'))


class GroupTest(unittest.TestCase):
    def test_boundary(self):
        out = diagnose.analyze(data('records'))
        self.assertEqual((out['present'], out['below'], out['mean']), (4, 2, 75))
        low = out['groups']['low']
        self.assertEqual(low['discuss'], ['2', '4'])
        self.assertEqual(low['items'][3]['blank'], 1)
        self.assertEqual(low['items'][1]['error_pct'], 100)
        self.assertEqual(out['groups']['all']['items'][1]['error_pct'], 50)

    def test_no_tutoring(self):
        sample = data('records')
        sample['threshold'] = 45
        low = diagnose.analyze(sample)['groups']['low']
        self.assertEqual(low['discuss'], [])
        self.assertIsNone(low['items'][0]['error_pct'])

    def test_unassessed(self):
        sample = data('records')
        sample['papers'][2]['marks']['2'] = 'X'
        self.assertEqual(diagnose.analyze(sample)['groups']['low']['items'][1]['n'], 1)
        del sample['papers'][2]['marks']['2']
        with self.assertRaises(ValueError):
            diagnose.analyze(sample)

    def test_duplicate(self):
        sample = data('records')
        sample['items'].append(sample['items'][0])
        with self.assertRaises(ValueError):
            diagnose.analyze(sample)

    def test_counts(self):
        sample = data('records')
        del sample['papers']
        sample['counts'] = {'all': {'2': {'n': 4, 'wrong': 1}}}
        self.assertNotIn('low', diagnose.analyze(sample)['groups'])
        sample['counts']['low'] = {'2': {'n': 2, 'wrong': 2}}
        with self.assertRaises(ValueError):
            diagnose.analyze(sample)

    def test_history(self):
        out = diagnose.analyze(data('records'))
        first = diagnose.archive(out, {'cohort': out['cohort']})
        with self.assertRaises(ValueError):
            diagnose.archive(out, first)


class DocumentTest(unittest.TestCase):
    def test_nine_headers_and_separate_docs(self):
        for grade in (7, 8, 9):
            for subject in ('英文', '數學', '自然'):
                for kind in ('week', 'tutor'):
                    with self.subTest(grade=grade, subject=subject, kind=kind):
                        d = data(kind)
                        d.update(grade=grade, subject=subject)
                        d['questions'][0]['explanation'] = '教師專用註記'
                        student = paper.build(d)
                        teacher = paper.build(d, key=True)
                        heading = student.sections[0].header.paragraphs[0].text
                        self.assertIn('國' + '一二三'[grade - 7] + subject, heading)
                        self.assertNotIn('教師專用註記', student._element.xml)
                        self.assertIn('教師專用註記', teacher._element.xml)
                        self.assertEqual(len(teacher.tables), 1)
                        self.assertEqual(len(teacher.tables[0].rows), 1 + len(d['questions']))
                        self.assertEqual('滿分' in student._element.xml, kind == 'week')
                        self.assertEqual('不計分' in student._element.xml, kind == 'tutor')

    def test_math(self):
        body = paper.build(data('week'))._element
        self.assertTrue(list(body.iter(qn('m:sSup'))))
        styles = {(r.find(qn('m:t')).text, r.find('.//' + qn('m:sty')).get(qn('m:val')))
                  for r in body.iter(qn('m:r'))}
        for symbol in ('+', '−', '=', '2'):
            self.assertIn((symbol, 'p'), styles)
            self.assertNotIn((symbol, 'i'), styles)
        self.assertIn(('x', 'i'), styles)

    def test_invalid(self):
        for kind, change in [('week', {'points': 1}), ('tutor', {'points': 1}),
                             ('week', {'text': '$²x$'}), ('week', {'answer': 'E'})]:
            d = data(kind)
            d['questions'][0].update(change)
            with self.assertRaises(ValueError):
                paper.build(d)

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as path:
            dest = Path(path) / 'new'
            paper.export(data('week'), dest)
            self.assertEqual(sorted(f.name for f in dest.iterdir()), ['student.docx', 'teacher.docx'])
            with self.assertRaises(FileExistsError):
                paper.export(data('tutor'), dest)


if __name__ == '__main__':
    unittest.main()
