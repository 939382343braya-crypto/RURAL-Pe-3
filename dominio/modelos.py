"""Clases principales del sistema RURAL-P."""


class Persona:
    def __init__(self, dni, nombre):
        self.dni = dni
        self.nombre = nombre

    def coincide_dni(self, dni):
        return self.dni == dni

    def dni_oculto(self):
        return "*****" + self.dni[-3:]

    def obtener_rol(self):
        return "Persona"

    def resumen(self):
        return f"{self.obtener_rol()}: {self.nombre}"


class HistoriaClinica:
    def __init__(self):
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)


class Paciente(Persona):
    def __init__(self, dni, nombre, edad, comunidad):
        super().__init__(dni, nombre)
        self.edad = edad
        self.comunidad = comunidad
        self.estado = "En espera"
        self.historia = HistoriaClinica()

    def obtener_rol(self):
        return "Paciente"


class Personal(Persona):
    def __init__(self, dni, nombre, codigo_empleado, turno):
        super().__init__(dni, nombre)
        self.codigo_empleado = codigo_empleado
        self.turno = turno

    def obtener_rol(self):
        return "Personal"


class Medico(Personal):
    def __init__(self, dni, nombre, codigo, turno, especialidad):
        super().__init__(dni, nombre, codigo, turno)
        self.especialidad = especialidad

    def obtener_rol(self):
        return f"Médico - {self.especialidad}"


class Enfermero(Personal):
    def __init__(self, dni, nombre, codigo, turno):
        super().__init__(dni, nombre, codigo, turno)

    def obtener_rol(self):
        return "Enfermero"


class Obstetra(Personal):
    def __init__(self, dni, nombre, codigo, turno, area):
        super().__init__(dni, nombre, codigo, turno)
        self.area = area

    def obtener_rol(self):
        return f"Obstetra - {self.area}"


class Cita:
    def __init__(self, paciente, profesional, motivo, fecha, hora):
        self.paciente = paciente
        self.profesional = profesional
        self.motivo = motivo
        self.fecha = fecha
        self.hora = hora
        self.estado = "Pendiente"

    def atender(self):
        self.estado = "Atendida"
        self.paciente.estado = "Atendido"
        nota = f"Atención {self.fecha}: {self.motivo}"
        self.paciente.historia.agregar_nota(nota)


class Medicamento:
    def __init__(self, codigo, nombre, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.stock = stock

    def hay_stock(self, cantidad):
        return self.stock >= cantidad

    def descontar(self, cantidad):
        if not self.hay_stock(cantidad):
            raise ValueError(f"Stock insuficiente de {self.nombre}.")
        self.stock -= cantidad

    def aumentar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        self.stock += cantidad


class AlmacenMedicamentos:
    def __init__(self):
        self.medicamentos = []

    def agregar_medicamento(self, medicamento):
        if self.buscar(medicamento.codigo):
            raise ValueError("Ese código de medicamento ya existe.")
        self.medicamentos.append(medicamento)

    def buscar(self, codigo):
        for medicamento in self.medicamentos:
            if medicamento.codigo.lower() == codigo.lower():
                return medicamento
        return None

    def listar_stock(self):
        return self.medicamentos


class Receta:
    def __init__(self, cita, indicaciones):
        self.cita = cita
        self.indicaciones = indicaciones
        self.items = []
        self.despachada = False

    def agregar_item(self, medicamento, cantidad):
        if self.despachada:
            raise ValueError("La receta ya fue despachada.")
        if not medicamento.hay_stock(cantidad):
            raise ValueError(f"No hay stock suficiente de {medicamento.nombre}.")
        self.items.append((medicamento, cantidad))

    def despachar(self):
        if self.despachada:
            raise ValueError("La receta ya fue despachada.")
        if not self.items:
            raise ValueError("Agregue un medicamento a la receta.")
        for medicamento, cantidad in self.items:
            if not medicamento.hay_stock(cantidad):
                raise ValueError(f"Stock insuficiente de {medicamento.nombre}.")
        for medicamento, cantidad in self.items:
            medicamento.descontar(cantidad)
        self.despachada = True
