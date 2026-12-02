"""Casos de uso del centro: registro, citas, inventario, recetas y reportes."""
from datetime import datetime
from dominio.modelos import (
    Paciente, Medico, Enfermero, Obstetra, Cita, Medicamento,
    AlmacenMedicamentos, Receta
)
from dominio.validaciones import (
    validar_dni, validar_texto_persona, validar_edad, validar_comunidad,
    validar_fecha, validar_cantidad, campo_obligatorio
)


class CentroSalud:
    HORARIOS = tuple(
        f"{h:02d}:{m:02d}"
        for inicio, fin in ((8, 12), (14, 17))
        for h in range(inicio, fin) for m in (0, 30)
    )

    def __init__(self):
        self.pacientes = []
        self.personal = []
        self.citas = []
        self.recetas = []
        self.almacen = AlmacenMedicamentos()
        self._cargar_personal_inicial()
        self._cargar_medicamentos_iniciales()

    def _cargar_personal_inicial(self):
        self.personal.extend([
            Medico("10203040", "Marisol Quispe", "EMP001", "Mañana", "Medicina General"),
            Enfermero("20304050", "Carlos Mendoza", "EMP002", "Mañana"),
            Obstetra("30405060", "Rosa Flores", "EMP003", "Tarde", "Obstetricia")
        ])

    def _cargar_medicamentos_iniciales(self):
        for codigo, nombre, stock in [
            ("MED001", "Paracetamol", 100),
            ("MED002", "Suero oral", 60),
            ("MED003", "Alcohol medicinal", 40)
        ]:
            self.almacen.agregar_medicamento(Medicamento(codigo, nombre, stock))

    def registrar_paciente(self, dni, nombre, edad, comunidad):
        dni = validar_dni(dni)
        nombre = validar_texto_persona(nombre)
        edad = validar_edad(edad)
        comunidad = validar_comunidad(comunidad)
        if self.buscar_paciente(dni):
            raise ValueError("Ya existe un paciente con ese DNI.")
        paciente = Paciente(dni, nombre, edad, comunidad)
        self.pacientes.append(paciente)
        return paciente

    def buscar_paciente(self, dni):
        dni = validar_dni(dni)
        return next((p for p in self.pacientes if p.coincide_dni(dni)), None)

    def registrar_personal(self, dni, nombre, codigo, turno, rol, area=""):
        dni = validar_dni(dni)
        nombre = validar_texto_persona(nombre)
        codigo = campo_obligatorio(codigo, "código de empleado")
        turno = campo_obligatorio(turno, "turno")
        if any(p.coincide_dni(dni) or p.codigo_empleado == codigo for p in self.personal):
            raise ValueError("El DNI o código de empleado ya está registrado.")
        if rol == "Médico":
            persona = Medico(dni, nombre, codigo, turno, campo_obligatorio(area, "especialidad"))
        elif rol == "Enfermero":
            persona = Enfermero(dni, nombre, codigo, turno)
        elif rol == "Obstetra":
            persona = Obstetra(dni, nombre, codigo, turno, campo_obligatorio(area, "área"))
        else:
            raise ValueError("Seleccione un rol válido.")
        self.personal.append(persona)
        return persona

    def agendar_cita(self, dni, profesional, motivo, fecha, hora):
        paciente = self.buscar_paciente(dni)
        if paciente is None:
            raise ValueError("Primero registre al paciente.")
        self._validar_profesional_medico(profesional)
        motivo = campo_obligatorio(motivo, "motivo")
        fecha = validar_fecha(fecha)
        self._validar_fecha_futura(fecha)
        self._validar_horario(hora)
        self._validar_disponibilidad(profesional, fecha, hora)
        cita = Cita(paciente, profesional, motivo, fecha, hora)
        self.citas.append(cita)
        paciente.estado = "Con cita"
        return cita

    def _validar_profesional_medico(self, profesional):
        if profesional not in self.personal:
            raise ValueError("Seleccione personal registrado.")
        if not isinstance(profesional, Medico):
            raise ValueError("Para este sistema, las citas médicas se asignan a un médico.")

    def _validar_fecha_futura(self, fecha):
        fecha_cita = datetime.strptime(fecha, "%Y-%m-%d").date()
        if fecha_cita < datetime.today().date():
            raise ValueError("No se pueden agendar citas en fechas pasadas.")

    def _validar_horario(self, hora):
        if hora not in self.HORARIOS:
            raise ValueError("Seleccione un horario dentro de la atención: 08:00–12:00 o 14:00–17:00.")

    def _validar_disponibilidad(self, profesional, fecha, hora):
        ocupada = any(
            cita.profesional is profesional
            and cita.fecha == fecha
            and cita.hora == hora
            and cita.estado == "Pendiente"
            for cita in self.citas
        )
        if ocupada:
            raise ValueError("El médico ya tiene una cita pendiente en ese horario.")

    def atender_cita(self, dni):
        dni = validar_dni(dni)
        pendientes = list(filter(
            lambda c: c.paciente.coincide_dni(dni) and c.estado == "Pendiente",
            self.citas
        ))
        if not pendientes:
            raise ValueError("El paciente no tiene citas pendientes.")
        pendientes[0].atender()
        return pendientes[0]

    def registrar_medicamento(self, codigo, nombre, stock):
        codigo = campo_obligatorio(codigo, "código")
        nombre = validar_texto_persona(nombre, "nombre del medicamento")
        stock = validar_cantidad(stock)
        medicamento = Medicamento(codigo, nombre, stock)
        self.almacen.agregar_medicamento(medicamento)
        return medicamento

    def crear_receta(self, dni, indicaciones, codigo_medicamento, cantidad):
        paciente = self.buscar_paciente(dni)
        if paciente is None:
            raise ValueError("No se encontró al paciente.")
        cita_atendida = self._ultima_cita_atendida(paciente)
        if cita_atendida is None:
            raise ValueError("Primero debe registrar una atención para el paciente.")
        medicamento = self.almacen.buscar(codigo_medicamento)
        if medicamento is None:
            raise ValueError("No se encontró el medicamento en el almacén.")
        cantidad = validar_cantidad(cantidad)
        receta = Receta(cita_atendida, campo_obligatorio(indicaciones, "indicaciones"))
        receta.agregar_item(medicamento, cantidad)
        receta.despachar()
        self.recetas.append(receta)
        return receta

    def _ultima_cita_atendida(self, paciente):
        return next(
            (cita for cita in reversed(self.citas)
             if cita.paciente is paciente and cita.estado == "Atendida"),
            None
        )

    def reporte_general(self):
        adultos = list(filter(lambda p: p.edad >= 60, self.pacientes))
        nombres = list(map(lambda p: p.nombre, adultos))
        total_edades = sum(map(lambda p: p.edad, self.pacientes))
        promedio = total_edades / len(self.pacientes) if self.pacientes else 0
        pendientes = list(filter(lambda c: c.estado == "Pendiente", self.citas))
        atendidas = list(filter(lambda c: c.estado == "Atendida", self.citas))
        return {
            "pacientes": len(self.pacientes),
            "personal": len(self.personal),
            "citas_pendientes": len(pendientes),
            "citas_atendidas": len(atendidas),
            "recetas": len(self.recetas),
            "edad_promedio": promedio,
            "adultos_mayores": ", ".join(nombres) if nombres else "Ninguno",
            "medicamentos": len(self.almacen.medicamentos),
            "stock_total": sum(m.stock for m in self.almacen.medicamentos),
            "lenguaje_elegido": "Python",
            "motivo_eleccion": "Sintaxis sencilla y Tkinter para crear una interfaz de escritorio.",
            "comparativa": [
                ("Python", "Aplicaciones de escritorio, automatización y datos"),
                ("C#", "Aplicaciones empresariales y ecosistema .NET"),
                ("Java", "Sistemas empresariales y aplicaciones multiplataforma"),
                ("JavaScript", "Interfaces y aplicaciones web interactivas")
            ]
        }
