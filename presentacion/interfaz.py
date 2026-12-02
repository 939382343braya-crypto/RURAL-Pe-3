"""Interfaz gráfica sencilla de RURAL-P."""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import date
from aplicacion.centro_salud import CentroSalud
from aplicacion.reportes import generar_comparativa, generar_resumen_calidad
from infraestructura.reporte_pdf import exportar_reporte_pdf


class VentanaPrincipal:
    def __init__(self):
        self.centro = CentroSalud()
        self.ventana = tk.Tk()
        self.ventana.title("RURAL-P | Centro de Salud Rural")
        self.ventana.geometry("1080x720")
        self.ventana.minsize(900, 620)
        self._crear_interfaz()

    def _crear_interfaz(self):
        self.ventana.configure(bg="#f3f6f7")
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TFrame", background="#f3f6f7")
        estilo.configure("Panel.TFrame", background="white")
        estilo.configure("TLabel", background="#f3f6f7", foreground="#263238")
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 19, "bold"), foreground="#087f78")
        estilo.configure("Seccion.TLabel", background="white", foreground="#06645f",
                         font=("Segoe UI", 11, "bold"))
        estilo.configure("TButton", padding=7)
        estilo.configure("Accion.TButton", background="#087f78", foreground="white", padding=8)
        estilo.map("Accion.TButton", background=[("active", "#06645f")])
        estilo.configure("TNotebook.Tab", padding=(14, 9), font=("Segoe UI", 9, "bold"))
        estilo.configure("Treeview", rowheight=27)
        estilo.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))

        cab = ttk.Frame(self.ventana, padding=(22, 15, 22, 8))
        cab.pack(fill="x")
        ttk.Label(cab, text="RURAL-P", style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(cab, text="Sistema de Gestión de un Centro de Salud Rural").pack(anchor="w")
        self.tabs = ttk.Notebook(self.ventana)
        self.tabs.pack(fill="both", expand=True, padx=20, pady=8)
        self.paginas = {}
        for nombre in ("Pacientes", "Personal", "Citas", "Atenciones y recetas", "Almacén", "Reportes"):
            pagina = ttk.Frame(self.tabs, padding=14)
            self.tabs.add(pagina, text=nombre)
            self.paginas[nombre] = pagina
        self._crear_pacientes()
        self._crear_personal()
        self._crear_citas()
        self._crear_atenciones()
        self._crear_almacen()
        self._crear_reportes()
        self.estado = ttk.Label(self.ventana, text="Sistema listo.", padding=7)
        self.estado.pack(fill="x", side="bottom")
        self._actualizar_tablas()

    def _panel(self, pagina, titulo):
        panel = ttk.Frame(pagina, style="Panel.TFrame", padding=13)
        ttk.Label(panel, text=titulo, style="Seccion.TLabel").pack(anchor="w", pady=6)
        return panel

    def _campo(self, panel, texto, opciones=None):
        ttk.Label(panel, text=texto, background="white").pack(anchor="w", pady=(5, 2))
        if opciones is None:
            control = ttk.Entry(panel)
        else:
            control = ttk.Combobox(panel, state="readonly", values=opciones)
        control.pack(fill="x")
        return control

    def _tabla(self, panel, columnas):
        tabla = ttk.Treeview(panel, columns=columnas, show="headings")
        for columna in columnas:
            tabla.heading(columna, text=columna.title())
            tabla.column(columna, width=110, anchor="w")
        tabla.pack(fill="both", expand=True, pady=6)
        return tabla

    def _boton(self, panel, texto, accion):
        ttk.Button(panel, text=texto, style="Accion.TButton",
                   command=accion).pack(fill="x", pady=7)

    def _formulario_y_tabla(self, pagina, titulo_form, titulo_lista, columnas):
        form = self._panel(pagina, titulo_form)
        lista = self._panel(pagina, titulo_lista)
        form.pack(side="left", fill="y", padx=(0, 12))
        lista.pack(side="left", fill="both", expand=True)
        return form, self._tabla(lista, columnas)

    def _crear_pacientes(self):
        form, self.t_pacientes = self._formulario_y_tabla(
            self.paginas["Pacientes"], "Registrar paciente", "Pacientes registrados",
            ("DNI", "Paciente", "Edad", "Comunidad", "Estado"))
        self.p_dni = self._campo(form, "DNI (8 números)")
        self.p_nombre = self._campo(form, "Nombres y apellidos")
        self.p_edad = self._campo(form, "Edad")
        self.p_zona = self._campo(form, "Comunidad o zona")
        self._boton(form, "Registrar paciente", self._registrar_paciente)

    def _crear_personal(self):
        form, self.t_personal = self._formulario_y_tabla(
            self.paginas["Personal"], "Registrar personal", "Personal del centro",
            ("DNI", "Nombre", "Cargo", "Código", "Turno"))
        self.e_dni = self._campo(form, "DNI (8 números)")
        self.e_nombre = self._campo(form, "Nombre completo")
        self.e_codigo = self._campo(form, "Código de empleado")
        self.e_rol = self._campo(form, "Cargo", ("Médico", "Enfermero", "Obstetra"))
        self.e_turno = self._campo(form, "Turno", ("Mañana", "Tarde"))
        self.e_area = self._campo(form, "Especialidad o área")
        self._boton(form, "Registrar personal", self._registrar_personal)

    def _crear_citas(self):
        form, self.t_citas = self._formulario_y_tabla(
            self.paginas["Citas"], "Agendar cita", "Citas registradas",
            ("Paciente", "Médico", "Motivo", "Fecha", "Hora", "Estado"))
        self.c_dni = self._campo(form, "DNI del paciente")
        self.c_medico = self._campo(form, "Médico", self._nombres_medicos())
        self.c_motivo = self._campo(form, "Motivo de consulta")
        self.c_fecha = self._campo(form, "Fecha (AAAA-MM-DD)")
        self.c_fecha.insert(0, date.today().isoformat())
        self.c_hora = self._campo(form, "Horario", self.centro.HORARIOS)
        self._boton(form, "Agendar cita", self._agendar_cita)

    def _crear_atenciones(self):
        form, self.t_recetas = self._formulario_y_tabla(
            self.paginas["Atenciones y recetas"], "Atención y receta", "Recetas emitidas",
            ("Paciente", "Indicaciones", "Medicamentos", "Estado"))
        self.a_dni = self._campo(form, "DNI del paciente")
        self._boton(form, "Registrar atención", self._atender_cita)
        self.r_indicaciones = self._campo(form, "Indicaciones de receta")
        self.r_medicamento = self._campo(form, "Medicamento", self._opciones_medicamentos())
        self.r_cantidad = self._campo(form, "Cantidad")
        self._boton(form, "Emitir y despachar receta", self._emitir_receta)

    def _crear_almacen(self):
        form, self.t_medicamentos = self._formulario_y_tabla(
            self.paginas["Almacén"], "Agregar medicamento", "Almacén de medicamentos",
            ("Código", "Medicamento", "Stock"))
        self.m_codigo = self._campo(form, "Código")
        self.m_nombre = self._campo(form, "Nombre")
        self.m_stock = self._campo(form, "Stock inicial")
        self._boton(form, "Agregar medicamento", self._registrar_medicamento)

    def _crear_reportes(self):
        panel = self._panel(self.paginas["Reportes"], "Reportes y contenidos del curso")
        panel.pack(fill="both", expand=True)
        for texto, accion in (
            ("Reporte general", self._mostrar_reporte),
            ("Comparativa de lenguajes", lambda: self._mostrar(generar_comparativa())),
            ("Calidad y refactorización", lambda: self._mostrar(generar_resumen_calidad())),
            ("Descargar PDF", self._descargar_pdf)
        ):
            ttk.Button(panel, text=texto, style="Accion.TButton",
                       command=accion).pack(side="left", padx=4, pady=5)
        self.salida = tk.Text(panel, height=17, wrap="word", font=("Consolas", 10),
                              padx=10, pady=10)
        self.salida.pack(fill="both", expand=True)

    def _nombres_medicos(self):
        return [p.nombre for p in self.centro.personal if p.obtener_rol().startswith("Médico")]

    def _opciones_medicamentos(self):
        return [f"{m.codigo} - {m.nombre}" for m in self.centro.almacen.listar_stock()]

    def _ejecutar(self, accion):
        try:
            resultado = accion()
            self._actualizar_tablas()
            self._estado("Operación realizada correctamente.")
            return resultado
        except ValueError as error:
            messagebox.showerror("Revisar datos", str(error))

    def _registrar_paciente(self):
        paciente = self._ejecutar(lambda: self.centro.registrar_paciente(
            self.p_dni.get(), self.p_nombre.get(), self.p_edad.get(), self.p_zona.get()))
        if paciente:
            for campo in (self.p_dni, self.p_nombre, self.p_edad, self.p_zona):
                campo.delete(0, tk.END)

    def _registrar_personal(self):
        persona = self._ejecutar(lambda: self.centro.registrar_personal(
            self.e_dni.get(), self.e_nombre.get(), self.e_codigo.get(), self.e_turno.get(),
            self.e_rol.get(), self.e_area.get()))
        if persona:
            self.c_medico["values"] = self._nombres_medicos()

    def _agendar_cita(self):
        medicos = [p for p in self.centro.personal if p.obtener_rol().startswith("Médico")]
        i = self.c_medico.current()
        medico = medicos[i] if i >= 0 else None
        self._ejecutar(lambda: self.centro.agendar_cita(
            self.c_dni.get(), medico, self.c_motivo.get(), self.c_fecha.get(), self.c_hora.get()))

    def _atender_cita(self):
        self._ejecutar(lambda: self.centro.atender_cita(self.a_dni.get()))

    def _registrar_medicamento(self):
        medicamento = self._ejecutar(lambda: self.centro.registrar_medicamento(
            self.m_codigo.get(), self.m_nombre.get(), self.m_stock.get()))
        if medicamento:
            self.r_medicamento["values"] = self._opciones_medicamentos()

    def _emitir_receta(self):
        seleccion = self.r_medicamento.get()
        codigo = seleccion.split(" - ", 1)[0] if seleccion else ""
        self._ejecutar(lambda: self.centro.crear_receta(
            self.a_dni.get(), self.r_indicaciones.get(), codigo, self.r_cantidad.get()))

    def _actualizar_tablas(self):
        for nombre in ("t_pacientes", "t_personal", "t_citas", "t_medicamentos", "t_recetas"):
            tabla = getattr(self, nombre, None)
            if tabla:
                tabla.delete(*tabla.get_children())
        for p in self.centro.pacientes:
            self.t_pacientes.insert("", "end", values=(p.dni_oculto(), p.nombre, p.edad, p.comunidad, p.estado))
        for p in self.centro.personal:
            self.t_personal.insert("", "end", values=(p.dni_oculto(), p.nombre, p.obtener_rol(), p.codigo_empleado, p.turno))
        for c in self.centro.citas:
            self.t_citas.insert("", "end", values=(c.paciente.nombre, c.profesional.nombre, c.motivo, c.fecha, c.hora, c.estado))
        for m in self.centro.almacen.listar_stock():
            self.t_medicamentos.insert("", "end", values=(m.codigo, m.nombre, m.stock))
        for r in self.centro.recetas:
            productos = ", ".join(f"{m.nombre} x{n}" for m, n in r.items)
            self.t_recetas.insert("", "end", values=(r.cita.paciente.nombre, r.indicaciones,
                                                     productos, "Despachada" if r.despachada else "Pendiente"))
        self.r_medicamento["values"] = self._opciones_medicamentos()

    def _mostrar_reporte(self):
        datos = self.centro.reporte_general()
        texto = "\\n".join(f"{clave}: {valor}" for clave, valor in datos.items())
        self._mostrar("REPORTE GENERAL - RURAL-P\\n\\n" + texto)

    def _mostrar(self, texto):
        self.salida.delete("1.0", tk.END)
        self.salida.insert(tk.END, texto)
        self._estado(texto.splitlines()[0])

    def _descargar_pdf(self):
        ruta = filedialog.asksaveasfilename(
            title="Guardar reporte", defaultextension=".pdf",
            filetypes=[("Archivo PDF", "*.pdf")], initialfile="Reporte_RURAL-P.pdf")
        if ruta:
            try:
                exportar_reporte_pdf(self.centro, ruta)
                messagebox.showinfo("RURAL-P", "El reporte PDF se guardó correctamente.")
            except (OSError, ValueError) as error:
                messagebox.showerror("PDF", str(error))

    def _estado(self, mensaje):
        self.estado.config(text=mensaje)

    def iniciar(self):
        self.ventana.mainloop()
