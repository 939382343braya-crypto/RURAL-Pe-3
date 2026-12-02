import unittest

from aplicacion.centro_salud import CentroSalud


class PruebasReglasAlmacen(unittest.TestCase):
    def setUp(self):
        self.centro = CentroSalud()

    def test_rechaza_codigo_de_medicamento_duplicado_sin_importar_mayusculas(self):
        with self.assertRaisesRegex(ValueError, "código de medicamento ya existe"):
            self.centro.registrar_medicamento("med001", "Paracetamol", "10")

    def test_rechaza_stock_inicial_cero(self):
        with self.assertRaisesRegex(ValueError, "mayor que cero"):
            self.centro.registrar_medicamento("MED004", "Ibuprofeno", "0")


if __name__ == "__main__":
    unittest.main()
