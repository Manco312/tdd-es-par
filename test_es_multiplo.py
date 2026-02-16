import unittest
from math_utils import es_multiplo_de

class TestMultiplo(unittest.TestCase):
    def test_14_es_mult_de_7(self):
        self.assertTrue(es_multiplo_de(14,7))

    def test_15_es_mult_de_7(self):
        self.assertFalse(es_multiplo_de(15,7))

    def test_2_es_mult_de_0(self):
        self.assertFalse(es_multiplo_de(2,0))

    def test_10neg_es_mult_de_5(self):
        self.assertTrue(es_multiplo_de(-10,5))

if __name__ == "__main__":
    unittest.main()