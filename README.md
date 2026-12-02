# RURAL-P — Sistema de Gestión de un Centro de Salud Rural

Aplicación académica de escritorio para administrar pacientes, personal, citas, atenciones, historias clínicas, recetas y almacén de medicamentos.

## Ejecutar

Requiere Python 3.10 o superior.

```bash
pip install -r requirements.txt
python main.py
```

## Arquitectura sencilla por responsabilidades

- `dominio/modelos.py`: clases Persona, Paciente, Personal, Médico, Enfermero, Obstetra, Cita, Receta y Medicamento.
- `dominio/validaciones.py`: funciones para comprobar DNI, nombres, comunidad, edad, fechas y cantidades.
- `aplicacion/centro_salud.py`: procesos principales del centro de salud.
- `aplicacion/reportes.py`: comparativa de lenguajes y resumen de calidad del código.
- `presentacion/interfaz.py`: ventana, pestañas, formularios, tablas y botones.
- `infraestructura/reporte_pdf.py`: creación del archivo PDF.
- `main.py`: inicia el sistema.

La interfaz conserva el estilo visual del proyecto inicial: tonos verdes, fondo claro, paneles blancos, pestañas y tablas. Se redujeron funciones repetidas mediante métodos reutilizables.

## Clases sin @property

Se quitaron los decoradores `@property`. Los atributos se trabajan directamente (`paciente.nombre`, `paciente.edad`, `medicamento.stock`) y se mantienen métodos normales para acciones como `obtener_rol()`, `atender()` y `despachar()`. Así el código es más sencillo de explicar sin perder herencia ni polimorfismo.

## Funciones del sistema

- Registrar pacientes y personal: Médico, Enfermero y Obstetra.
- Agendar citas y registrar atenciones.
- Guardar notas básicas en la historia clínica.
- Registrar medicamentos y consultar existencias.
- Emitir recetas y descontar el stock al despacharlas.
- Consultar el reporte general y descargarlo en PDF.
- Consultar desde Reportes la comparativa de lenguajes y el resumen de calidad del código.

## Validaciones

- DNI: exactamente ocho números.
- Nombre y comunidad/zona: letras y espacios; rechaza textos compuestos por una sola letra repetida, como `AAAAA` o `BBBBB`.
- Edad: número entero entre 0 y 120.
- Fecha: formato `AAAA-MM-DD`; no permite agendar en fechas pasadas.
- Horarios: 08:00–12:00 y 14:00–17:00.
- Cantidades y stock: números enteros mayores que cero.

## Integración de los siete temas

Los temas se aplican dentro del mismo sistema; no se construyen siete programas separados.

1. **Programación y validaciones:** funciones pequeñas, condiciones, ciclos y control de datos antes de registrar.
2. **Programación orientada a objetos:** clases, herencia y polimorfismo con `Persona`, `Paciente`, `Personal`, `Medico`, `Enfermero` y `Obstetra`.
3. **Relaciones entre clases:** paciente e historia clínica; cita y paciente/profesional; receta y cita; almacén y medicamentos.
4. **Programación funcional:** listas, `filter`, `map`, `lambda` y `sum` para obtener datos de los reportes.
5. **Interfaz orientada a eventos:** Tkinter conecta botones con las funciones del sistema.
6. **Comparativa y aplicación de lenguajes:** se compara Python, C#, Java y JavaScript; se explica por qué RURAL-P utiliza Python, además de IDE, depuración, módulos, paquetes y dependencias.
7. **Tópicos avanzados y calidad:** código limpio, refactorización, responsabilidad única, principios SOLID, pruebas unitarias (base para TDD), Git y commits.

## Pruebas

```bash
python -m unittest discover -s tests -v
```

## Git y commits

El proyecto debe desarrollarse mediante cambios pequeños y verificables.

```bash
git add .
git commit -m "refactor: describir el cambio realizado"
git log --oneline
```

Ejemplos de commits por responsabilidad:

- `refactor: separar validaciones del dominio`
- `test: ampliar pruebas de registro y stock`
- `docs: documentar el flujo de desarrollo con Git`

## Alcance

Los datos se mantienen en memoria mientras la aplicación está abierta. Al cerrar el programa se pierden. Es un prototipo académico, no un sistema clínico para uso real. Utiliza datos ficticios para las pruebas.
