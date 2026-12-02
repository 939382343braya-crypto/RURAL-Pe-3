import unittest

from dominio.validaciones import validar_edad, validar_fecha


class PruebasLimitesValidaciones(unittest.TestCase):
    def test_edad_acepta_limites_del_rango(self):
        self.assertEqual(validar_edad("0"), 0)
        self.assertEqual(validar_edad("120"), 120)

    def test_edad_rechaza_valores_fuera_del_rango(self):
        with self.assertRaises(ValueError):
            validar_edad("121")

    def test_fecha_rechaza_dia_inexistente(self):
        with self.assertRaises(ValueError):
            validar_fecha("2026-02-30")


if __name__ == "__main__":
    unittest.main()
