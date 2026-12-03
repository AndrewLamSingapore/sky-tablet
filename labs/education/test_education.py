import unittest
from education import PAGES, publication, academy, documentary, collections, QUESTIONS
class EducationTests(unittest.TestCase):
    def test_pages(self):
        self.assertEqual(len(PAGES),4)
        for title,fn in PAGES.values(): self.assertIn('<h1>',fn())
    def test_computation(self):
        p=publication()
        for v in ('6,328.800','39,795.840','43,390.799','43,503.058','S01','S05','not a survey'): self.assertIn(v,p)
    def test_quiz(self):
        self.assertEqual(len(QUESTIONS),6)
        for q,options,a,e in QUESTIONS: self.assertIn(a,range(len(options)))
        self.assertEqual(academy().count('<fieldset'),6)
        self.assertIn('No account, data collection',academy())
    def test_boundaries(self):
        self.assertIn('not a completed film',documentary())
        self.assertIn('No checkout',collections())
        self.assertIn('independently verified survey',publication())
        self.assertIn('Commercial validation has not been performed',collections())
if __name__=='__main__': unittest.main()
