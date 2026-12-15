import unittest
from desconto import calcular_total


class TestCalcularTotal(unittest.TestCase):

    def test_sem_desconto_abaixo_de_100(self):
        self.assertEqual(calcular_total(50), 50)

    def test_borda_99_99_sem_desconto(self):
        self.assertEqual(calcular_total(99.99), 99.99)

    def test_borda_100_tem_10_por_cento(self):
        self.assertEqual(calcular_total(100), 90)

    def test_borda_499_99_tem_10_por_cento(self):
        self.assertEqual(calcular_total(499.99), 449.99)

    def test_borda_500_tem_20_por_cento(self):
        self.assertEqual(calcular_total(500), 400)

    def test_valor_zero(self):
        self.assertEqual(calcular_total(0), 0)

    def test_valor_negativo(self):
        with self.assertRaises(ValueError):
            calcular_total(-1)


if __name__ == "__main__":
    unittest.main()