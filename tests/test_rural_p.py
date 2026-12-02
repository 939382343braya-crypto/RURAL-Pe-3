import unittest
from datetime import date, timedelta
from dominio.validaciones import validar_dni, validar_texto_persona, validar_comunidad
from aplicacion.centro_salud import CentroSalud


class PruebasRuralP(unittest.TestCase):
    def setUp(self):
        self.centro = CentroSalud()

    def test_dni_solo_numeros(self):
        with self.assertRaises(ValueError):
            validar_dni("1234A678")

    def test_dni_ocho_digitos(self):
        with self.assertRaises(ValueError):
            validar_dni("12345")

    def test_rechaza_nombre_de_una_sola_letra_repetida(self):
        with self.assertRaises(ValueError):
            validar_texto_persona("AAAAA")

    def test_rechaza_zona_de_una_sola_letra_repetida(self):
        with self.assertRaises(ValueError):
            validar_comunidad("BBBBB")

    def test_registro_paciente(self):
        p = self.centro.registrar_paciente("12345678", "Ana Torres", "22", "Agopampa")
        self.assertEqual(p.nombre, "Ana Torres")

    def test_personal_y_herencia(self):
        self.assertEqual(len(self.centro.personal), 3)
        self.assertTrue(self.centro.personal[0].obtener_rol().startswith("Médico"))

    def test_registrar_personal_sin_credencial(self):
        persona = self.centro.registrar_personal(
            "40506070", "Luis Ramos", "EMP004", "Mañana", "Médico", "Medicina General")
        self.assertTrue(persona.obtener_rol().startswith("Médico"))

    def test_cita_atencion_y_receta(self):
        self.centro.registrar_paciente("12345678", "Ana Torres", "22", "Agopampa")
        fecha = (date.today() + timedelta(days=1)).isoformat()
        medico = self.centro.personal[0]
        self.centro.agendar_cita("12345678", medico, "Consulta", fecha, "08:00")
        self.centro.atender_cita("12345678")
        receta = self.centro.crear_receta("12345678", "Según indicación", "MED001", "2")
        self.assertTrue(receta.despachada)
        self.assertEqual(self.centro.almacen.buscar("MED001").stock, 98)

    def test_reporte(self):
        datos = self.centro.reporte_general()
        self.assertIn("pacientes", datos)
        self.assertEqual(datos["medicamentos"], 3)

    def test_no_permite_paciente_duplicado(self):
        self.centro.registrar_paciente("12345678", "Ana Torres", "22", "Agopampa")
        with self.assertRaises(ValueError):
            self.centro.registrar_paciente("12345678", "Ana Lopez", "30", "Huamachuco")

    def test_no_permite_medicamento_sin_stock(self):
        self.centro.registrar_paciente("12345678", "Ana Torres", "22", "Agopampa")
        fecha = (date.today() + timedelta(days=1)).isoformat()
        self.centro.agendar_cita("12345678", self.centro.personal[0], "Consulta", fecha, "08:00")
        self.centro.atender_cita("12345678")
        with self.assertRaises(ValueError):
            self.centro.crear_receta("12345678", "Según indicación", "MED001", "101")


if __name__ == "__main__":
    unittest.main()
