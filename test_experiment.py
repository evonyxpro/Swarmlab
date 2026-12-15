import unittest
from experiment import *
class TestSwarm(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(simulate(),simulate())
    def test_coverage(self):
        for mode in [True,False]:
            m=simulate(frontier=mode)
            self.assertTrue(0<m['coverage']<=1)
            self.assertTrue(0<=m['revisits']<=500)
