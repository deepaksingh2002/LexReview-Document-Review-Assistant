import unittest
from engine import inspect, classify, matches, safe_cell
class Tests(unittest.TestCase):
    def test_contract(self): self.assertEqual(classify('agreement contract'),'Contract')
    def test_unknown(self): self.assertEqual(classify('hello'),'Unclassified')
    def test_hash(self): self.assertEqual(inspect('a.txt',b'hello')['hash'],inspect('b.txt',b'hello')['hash'])
    def test_contact(self): self.assertEqual(inspect('a.txt',b'demo@example.com')['emails'],1)
    def test_search(self): self.assertTrue(matches('Invoice','invoice'))
    def test_excel(self): self.assertEqual(safe_cell('=1+1'),"'=1+1")
if __name__=='__main__': unittest.main()
