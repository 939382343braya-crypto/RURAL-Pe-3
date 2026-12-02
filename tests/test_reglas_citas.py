import unittest
from datetime import date, timedelta

from aplicacion.centro_salud import CentroSalud


class PruebasReglasCitas(unittest.TestCase):
    def setUp(self):
        self.centro = CentroSalud()
        self.centro.registrar_paciente("12345678", "Ana Torres", "22", "Agopampa")
        self.medico = self.centro.personal[0]
        self.fecha = (date.today() + timedelta(days=1)).isoformat()

    def test_rechaza_cita_en_fecha_pasada(self):
        ayer = (date.today() - timedelta(days=1)).isoformat()
        with self.assertRaisesRegex(ValueError, "fechas pasadas"):
            self.centro.agendar_cita(
                "12345678", self.medico, "Consulta", ayer, "08:00"
            )

    def test_rechaza_horario_fuera_de_atencion(self):
        with self.assertRaisesRegex(ValueError, "horario"):
            self.centro.agendar_cita(
                "12345678", self.medico, "Consulta", self.fecha, "07:30"
            )

    def test_rechaza_dos_citas_pendientes_en_el_mismo_horario(self):
        self.centro.agendar_cita(
            "12345678", self.medico, "Consulta", self.fecha, "08:00"
        )
        self.centro.registrar_paciente("87654321", "Luis Ramos", "35", "Agopampa")

        with self.assertRaisesRegex(ValueError, "ya tiene una cita pendiente"):
            self.centro.agendar_cita(
                "87654321", self.medico, "Control", self.fecha, "08:00"
            )


if __name__ == "__main__":
    unittest.main()
