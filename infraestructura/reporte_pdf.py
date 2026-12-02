"""Generación del reporte PDF. Requiere la biblioteca ReportLab."""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def exportar_reporte_pdf(centro, ruta):
    datos = centro.reporte_general()
    documento = SimpleDocTemplate(
        ruta, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm,
        topMargin=1.8*cm, bottomMargin=1.8*cm
    )
    estilos = getSampleStyleSheet()
    titulo = ParagraphStyle(
        "TituloRuralP", parent=estilos["Title"],
        textColor=colors.HexColor("#15517a"), alignment=1
    )
    elementos = [
        Paragraph("RURAL-P", titulo),
        Paragraph("Reporte general del Centro de Salud Rural", estilos["Heading2"]),
        Spacer(1, 12),
        Paragraph("Resumen de actividades", estilos["Heading3"])
    ]
    filas = [["Indicador", "Resultado"]]
    etiquetas = [
        ("Pacientes registrados", "pacientes"),
        ("Personal registrado", "personal"),
        ("Citas pendientes", "citas_pendientes"),
        ("Citas atendidas", "citas_atendidas"),
        ("Recetas despachadas", "recetas"),
        ("Medicamentos en almacén", "medicamentos"),
        ("Unidades totales en stock", "stock_total"),
        ("Edad promedio de pacientes", "edad_promedio")
    ]
    for etiqueta, clave in etiquetas:
        valor = datos[clave]
        if clave == "edad_promedio":
            valor = f"{valor:.1f} años"
        filas.append([etiqueta, str(valor)])
    tabla = Table(filas, colWidths=[9*cm, 7*cm])
    tabla.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#15517a")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#b8c7d1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef4f7")]),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))
    elementos.extend([tabla, Spacer(1, 12),
                      Paragraph("Adultos mayores: " + datos["adultos_mayores"], estilos["BodyText"]),
                      Spacer(1, 12),
                      Paragraph("Comparativa y aplicación de lenguajes", estilos["Heading3"])])
    comparativa = [["Lenguaje", "Uso frecuente"]] + [list(item) for item in datos["comparativa"]]
    tabla_lenguajes = Table(comparativa, colWidths=[4*cm, 12*cm])
    tabla_lenguajes.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#15517a")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#b8c7d1")),
        ("PADDING", (0, 0), (-1, -1), 7)
    ]))
    elementos.extend([tabla_lenguajes, Spacer(1, 10),
                      Paragraph("Lenguaje aplicado: " + datos["lenguaje_elegido"], estilos["BodyText"]),
                      Paragraph("Motivo: " + datos["motivo_eleccion"], estilos["BodyText"]),
                      Spacer(1, 18),
                      Paragraph("Documento generado por RURAL-P.", estilos["Italic"])])
    documento.build(elementos)
