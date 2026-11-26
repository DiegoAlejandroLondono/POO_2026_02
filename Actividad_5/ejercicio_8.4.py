import tkinter as tk
from tkinter import ttk, messagebox, filedialog
# Path permite unir la carpeta seleccionada con el nombre del archivo.
from pathlib import Path


class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario_dia, dias_trabajados, otros_ingresos, pagos_salud, aporte_pensiones):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_sueldo(self):
        # El sueldo suma lo ganado por los dias trabajados y los otros ingresos, y resta salud y pension
        return (self.salario_dia * self.dias_trabajados + self.otros_ingresos - self.pagos_salud - self.aporte_pensiones)


class Nomina:
    def __init__(self):
        self.empleados = []

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)

    def calcular_total(self):
        total = 0
        for empleado in self.empleados:
            total += empleado.calcular_sueldo()
        return total

    def guardar_archivo(self, carpeta):
        ruta = Path(carpeta) / "Nómina.txt"
        # El modo "w" escribe el reporte y reemplaza el contenido. UTF-8 permite conservar tildes y caracteres especiales.
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write("NÓMINA DE EMPLEADOS\n\n")
            for empleado in self.empleados:
                archivo.write(f"Nombre: {empleado.nombre}\n")
                archivo.write(f"Apellidos: {empleado.apellidos}\n")
                archivo.write(f"Cargo: {empleado.cargo}\n")
                archivo.write(f"Género: {empleado.genero}\n")
                archivo.write(f"Salario por día: ${empleado.salario_dia:,.2f}\n")
                archivo.write(f"Días trabajados: {empleado.dias_trabajados}\n")
                archivo.write(f"Otros ingresos: ${empleado.otros_ingresos:,.2f}\n")
                archivo.write(f"Pagos por salud: ${empleado.pagos_salud:,.2f}\n")
                archivo.write(f"Aporte a pensiones: ${empleado.aporte_pensiones:,.2f}\n")
                archivo.write(f"Sueldo mensual: ${empleado.calcular_sueldo():,.2f}\n\n")
            archivo.write(f"TOTAL DE LA NÓMINA: ${self.calcular_total():,.2f}\n")
        return ruta


class VentanaAgregarEmpleado:
    def __init__(self, principal, nomina):
        self.nomina = nomina
        # Toplevel crea una ventana secundaria dentro del mismo programa, sin iniciar otro mainloop
        self.ventana = tk.Toplevel(principal)
        self.ventana.title("Agregar empleado")
        self.ventana.resizable(False, False)
        # transient hace que la ventana secundaria se mantenga encima de la principal y desaparezca si esta se cierra
        self.ventana.transient(principal)
        self.ventana.grab_set()

        marco = ttk.Frame(self.ventana, padding=20)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text="Datos del empleado", font=("Arial", 15, "bold")).grid( row=0, column=0, columnspan=2, pady=(0, 15))

        ttk.Label(marco, text="Nombre:").grid(row=1, column=0, sticky="w", pady=5)
        self.nombre = ttk.Entry(marco, width=30)
        self.nombre.grid(row=1, column=1, pady=5)
        ttk.Label(marco, text="Apellidos:").grid(row=2, column=0, sticky="w", pady=5)
        self.apellidos = ttk.Entry(marco, width=30)
        self.apellidos.grid(row=2, column=1, pady=5)

        ttk.Label(marco, text="Cargo:").grid(row=3, column=0, sticky="w", pady=5)
        # Combobox muestra una lista desplegable. readonly permite elegir un cargo sin escribir opciones diferentes
        self.cargo = ttk.Combobox(marco, values=["Directivo", "Estratégico", "Operativo"], state="readonly", width=27)
        self.cargo.current(0)
        self.cargo.grid(row=3, column=1, pady=5)

        ttk.Label(marco, text="Género:").grid(row=4, column=0, sticky="w", pady=5)
        marco_genero = ttk.Frame(marco)
        marco_genero.grid(row=4, column=1, sticky="w")
        self.genero = tk.StringVar(value="Masculino")
        # Los dos botones comparten una variable para que solo se pueda seleccionar un genero
        ttk.Radiobutton(marco_genero, text="Masculino", variable=self.genero, value="Masculino").pack(side="left")
        ttk.Radiobutton(marco_genero, text="Femenino", variable=self.genero, value="Femenino").pack(side="left", padx=(10, 0))

        ttk.Label(marco, text="Salario por día:").grid(row=5, column=0, sticky="w", pady=5)
        self.salario_dia = ttk.Entry(marco, width=30)
        self.salario_dia.grid(row=5, column=1, pady=5)

        ttk.Label(marco, text="Días trabajados:").grid(row=6, column=0, sticky="w", pady=5)
        self.dias = tk.StringVar(value="1")
        # Spinbox permite recorrer los dias con flechas. Tambien se validam lo escrito porque sus limites no impiden escribir otro valor
        self.dias_trabajados = ttk.Spinbox(marco, from_=1, to=31, textvariable=self.dias, width=28)
        self.dias_trabajados.grid(row=6, column=1, pady=5)

        ttk.Label(marco, text="Otros ingresos:").grid(row=7, column=0, sticky="w", pady=5)
        self.otros_ingresos = ttk.Entry(marco, width=30)
        self.otros_ingresos.grid(row=7, column=1, pady=5)
        self.otros_ingresos.insert(0, "0")
        ttk.Label(marco, text="Pagos por salud:").grid(row=8, column=0, sticky="w", pady=5)
        self.pagos_salud = ttk.Entry(marco, width=30)
        self.pagos_salud.grid(row=8, column=1, pady=5)
        self.pagos_salud.insert(0, "0")
        ttk.Label(marco, text="Aporte a pensiones:").grid(row=9, column=0, sticky="w", pady=5)
        self.aporte_pensiones = ttk.Entry(marco, width=30)
        self.aporte_pensiones.grid(row=9, column=1, pady=5)
        self.aporte_pensiones.insert(0, "0")

        ttk.Label(marco, text="Escribe los valores sin separadores de miles. Usa punto para los decimales.", wraplength=420).grid(row=10, column=0, columnspan=2, pady=10)
        botones = ttk.Frame(marco)
        botones.grid(row=11, column=0, columnspan=2, pady=(5, 0))
        ttk.Button(botones, text="Agregar", command=self.agregar).pack(side="left", padx=5)
        ttk.Button(botones, text="Limpiar", command=self.limpiar).pack(side="left", padx=5)
        self.nombre.focus_set()

    def leer_importe(self, campo, nombre):
        try:
            valor = float(campo.get().strip())
        except ValueError:
            raise ValueError(f"{nombre}: escribe un número válido.")
        # Se evalua que el valor sea finito y mayor o igual a cero. float("inf") es infinito positivo.
        if not 0 <= valor < float("inf"):
            raise ValueError(f"{nombre}: escribe un número finito mayor o igual a cero.")
        return valor

    def agregar(self):
        nombre = self.nombre.get().strip()
        apellidos = self.apellidos.get().strip()
        if nombre == "" or apellidos == "":
            messagebox.showerror("Datos incompletos", "Escribe el nombre y los apellidos.", parent=self.ventana)
            return

        try:
            try:
                dias = int(self.dias.get())
            except ValueError:
                raise ValueError("Los días trabajados deben ser un número entero entre 1 y 31.")
            if not 1 <= dias <= 31:
                raise ValueError("Los días trabajados deben estar entre 1 y 31.")

            salario = self.leer_importe(self.salario_dia, "Salario por día")
            ingresos = self.leer_importe(self.otros_ingresos, "Otros ingresos")
            salud = self.leer_importe(self.pagos_salud, "Pagos por salud")
            pensiones = self.leer_importe(self.aporte_pensiones, "Aporte a pensiones")
            empleado = Empleado(nombre, apellidos, self.cargo.get(), self.genero.get(), salario, dias, ingresos, salud, pensiones)
            sueldo = empleado.calcular_sueldo()
            if not -float("inf") < sueldo < float("inf"):
                raise ValueError("Los valores ingresados son demasiado grandes para calcular el sueldo.")
        except ValueError as error:
            messagebox.showerror("Datos incorrectos", str(error), parent=self.ventana)
            return

        self.nomina.agregar_empleado(empleado)
        messagebox.showinfo("Empleado registrado", "El empleado se agregó a la nómina.", parent=self.ventana)
        self.limpiar()

    def limpiar(self):
        # Recorre cada campo y borra su contenido
        for campo in (self.nombre, self.apellidos, self.salario_dia, self.otros_ingresos, self.pagos_salud, self.aporte_pensiones):
            campo.delete(0, tk.END)

        # Se reinician los valores de los campos a los predetermiandos
        self.cargo.current(0)
        self.genero.set("Masculino")
        self.dias.set("1")
        self.otros_ingresos.insert(0, "0")
        self.pagos_salud.insert(0, "0")
        self.aporte_pensiones.insert(0, "0")
        self.nombre.focus_set()


class VentanaCalcularNomina:
    def __init__(self, principal, nomina):
        self.ventana = tk.Toplevel(principal)
        self.ventana.title("Calcular nómina")
        self.ventana.geometry("700x400")
        self.ventana.minsize(560, 300)
        self.ventana.transient(principal)
        self.ventana.grab_set()

        marco = ttk.Frame(self.ventana, padding=20)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text="Nómina de empleados", font=("Arial", 15, "bold")).pack(pady=(0, 15))
        marco_tabla = ttk.Frame(marco)
        marco_tabla.pack(fill="both", expand=True)
        # Treeview presenta filas y columnas. show="headings" oculta la columna de arbol porque solo necesitamos una tabla
        self.tabla = ttk.Treeview(marco_tabla, columns=("nombre", "apellidos", "sueldo"), show="headings")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("apellidos", text="Apellidos")
        self.tabla.heading("sueldo", text="Sueldo mensual")
        self.tabla.column("nombre", width=180, minwidth=120)
        self.tabla.column("apellidos", width=230, minwidth=150)
        self.tabla.column("sueldo", width=170, minwidth=140, anchor="e")
        # La barra y la tabla se conectan en ambos sentidos para desplazar las filas y actualizar la posicion de la barra
        barra = ttk.Scrollbar(marco_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        for empleado in nomina.empleados:
            # insert agrega una fila al final de la tabla. values recibe una tupla con los valores de cada columna.
            self.tabla.insert("", "end", values=(empleado.nombre, empleado.apellidos, f"${empleado.calcular_sueldo():,.2f}"))
        ttk.Label(marco, text=f"Total de la nómina: ${nomina.calcular_total():,.2f}", font=("Arial", 12, "bold")).pack(anchor="e", pady=(15, 0))


class VentanaPrincipal:
    def __init__(self):
        self.nomina = Nomina()
        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio 8.4 - Nómina")
        self.ventana.geometry("480x230")
        self.ventana.resizable(False, False)

        # Menu crea la barra superior. tearoff=False evita que el menu se separe en otra ventana
        barra_menu = tk.Menu(self.ventana)
        menu = tk.Menu(barra_menu, tearoff=False)
        menu.add_command(label="Agregar empleado", command=self.abrir_agregar)
        menu.add_command(label="Calcular nómina", command=self.abrir_nomina)
        menu.add_separator()
        menu.add_command(label="Guardar archivo", command=self.guardar_archivo)
        # add_cascade agrupa las opciones bajo un titulo y config asigna la barra al menu de la ventana
        barra_menu.add_cascade(label="Menú", menu=menu)
        self.ventana.config(menu=barra_menu)

        marco = ttk.Frame(self.ventana, padding=25)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text="Nómina de empleados", font=("Arial", 17, "bold")).pack(pady=(10, 15))
        ttk.Label(marco, text="Usa el menú para agregar empleados, consultar los sueldos y guardar el reporte.", wraplength=400, justify="center").pack()

    def abrir_agregar(self):
        VentanaAgregarEmpleado(self.ventana, self.nomina)

    def abrir_nomina(self):
        if not self.nomina.empleados:
            messagebox.showwarning("Nómina vacía", "Primero agrega al menos un empleado.", parent=self.ventana)
            return
        VentanaCalcularNomina(self.ventana, self.nomina)

    def guardar_archivo(self):
        if not self.nomina.empleados:
            messagebox.showwarning("Nómina vacía", "Primero agrega al menos un empleado.", parent=self.ventana)
            return
        # askdirectory devuelve una carpeta. Si el usuario cancela, devuelve una cadena vaciaa
        carpeta = filedialog.askdirectory(parent=self.ventana, title="Carpeta para guardar Nómina.txt")
        if carpeta == "":
            return

        ruta = Path(carpeta) / "Nómina.txt"
        if ruta.exists():
            reemplazar = messagebox.askyesno("Archivo existente", "Ya existe Nómina.txt. ¿Quieres reemplazarlo?", parent=self.ventana)
            if not reemplazar:
                return
        try:
            self.nomina.guardar_archivo(carpeta)
        except OSError as error:
            messagebox.showerror("Error al guardar", f"No se pudo guardar el archivo.\n{error}", parent=self.ventana)
            return
        messagebox.showinfo("Archivo guardado", f"La nómina se guardó en:\n{ruta}", parent=self.ventana)

    def ejecutar(self):
        self.ventana.mainloop()


def Main():
    ventana = VentanaPrincipal()
    ventana.ejecutar()


if __name__ == "__main__":
    Main()
