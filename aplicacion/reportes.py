"""Funciones para consultar reportes y contenidos aplicados del curso."""

COMPARATIVA = (
    ("Python", "sintaxis sencilla; útil para prototipos, automatización y escritorio"),
    ("C#", "aplicaciones empresariales y plataforma .NET"),
    ("Java", "sistemas empresariales y aplicaciones multiplataforma"),
    ("JavaScript", "páginas web interactivas y aplicaciones web"),
)

def generar_comparativa():
    filas = [f"{lenguaje}: {uso}." for lenguaje, uso in COMPARATIVA]
    detalle = (
        "RURAL-P utiliza Python y Tkinter porque permiten crear una aplicación "
        "de escritorio sencilla y fácil de mantener."
        "\n\nHerramientas: Visual Studio Code o PyCharm. La depuración permite "
        "revisar variables y ejecutar el programa paso a paso."
        "\nLos módulos y paquetes organizan el proyecto; requirements.txt "
        "registra la biblioteca necesaria para generar PDF."
    )
    return "COMPARATIVA DE LENGUAJES\n\n" + "\n".join(filas) + "\n\n" + detalle


def generar_resumen_calidad():
    return (
        "CALIDAD DEL CÓDIGO Y REFACTORIZACIÓN\\n\\n"
        "Código limpio: nombres claros, funciones cortas y formato uniforme.\\n"
        "Refactorización: mejorar la organización sin cambiar el resultado.\\n"
        "Responsabilidad única: cada función realiza una tarea concreta.\\n"
        "SOLID: principios para reducir el acoplamiento y facilitar cambios.\\n"
        "TDD: escribir pruebas, ejecutar, corregir y volver a probar.\\n"
        "Git: registra cambios mediante commits; cada commit debe explicar "
        "un cambio concreto.\\n"
        "RURAL-P aplica estas ideas con módulos, validaciones reutilizables "
        "y pruebas unitarias."
    )
