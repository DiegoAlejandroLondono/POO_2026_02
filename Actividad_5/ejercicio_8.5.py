import tkinter as tk
from tkinter import ttk, messagebox
# simpledialog permite solicitar el numero de habitacion en un cuadro de dialogo.
from tkinter import simpledialog
# datetime permite convertir las fechas escritas y calcular la diferencia entre ellas
from datetime import datetime


class Huesped:
    def __init__(self, nombre, apellidos, documento):
        self.nombre = nombre
        self.apellidos = apellidos
        self.documento = documento


class Habitacion:
    def __init__(self, numero, precio_dia):
        self.numero = numero
        self.precio_dia = precio_dia
        self.huesped = None
        self.fecha_ingreso = None

    def esta_disponible(self):
        return self.huesped is None

    def registrar_ingreso(self, huesped, fecha_ingreso):
        if not self.esta_disponible():
            raise ValueError("La habitación ya está ocupada.")
        self.huesped = huesped
        self.fecha_ingreso = fecha_ingreso

    def calcular_estadia(self, fecha_salida):
        if self.esta_disponible():
            raise ValueError("La habitación no tiene un huésped registrado.")
        if fecha_salida <= self.fecha_ingreso:
            raise ValueError("La fecha de salida debe ser posterior a la fecha de ingreso.")
        # La resta de fechas produce un intervalo. days obtiene la cantidad de dias de alojamiento
        dias = (fecha_salida - self.fecha_ingreso).days
        # El valor de la estadia corresponde a los dias de alojamiento multiplicados por el precio diario
        total = dias * self.precio_dia
        return dias, total

    def registrar_salida(self):
        if self.esta_disponible():
            raise ValueError("La habitación ya está disponible.")
        self.huesped = None
        self.fecha_ingreso = None


class Hotel:
    def __init__(self):
        self.habitaciones = []
        for numero in range(1, 11):
            if numero <= 5:
                precio = 120000
            else:
                precio = 160000
            self.habitaciones.append(Habitacion(numero, precio))

    def buscar_habitacion(self, numero):
        if not 1 <= numero <= 10:
            raise ValueError("El número de habitación debe estar entre 1 y 10.")
        return self.habitaciones[numero - 1]


def leer_fecha(texto):
    try:
        # strptime interpreta el texto con el formato indicado. %d representa el dia, %m el mes y %Y el anio de cuatro cifras.
        return datetime.strptime(texto.strip(), "%d/%m/%Y").date()
    except ValueError:
        raise ValueError("Escribe una fecha válida con el formato día/mes/año, por ejemplo 26/11/2026.")


class VentanaIngreso:
    def __init__(self, principal, habitacion):
        self.habitacion = habitacion
        # Toplevel crea una ventana secundaria dentro del mismo programa, sin iniciar otro mainloop
        self.ventana = tk.Toplevel(principal)
        self.ventana.title("Registrar ingreso")
        self.ventana.resizable(False, False)
        # transient hace que la ventana secundaria se mantenga encima de la principal y desaparezca si esta se cierra
        self.ventana.transient(principal)
        self.ventana.grab_set()

        marco = ttk.Frame(self.ventana, padding=20)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text="Datos del huésped", font=("Arial", 15, "bold")).grid( row=0, column=0, columnspan=2, pady=(0, 15))

        ttk.Label(marco, text="Nombre:").grid(row=1, column=0, sticky="w", pady=5)
        self.nombre = ttk.Entry(marco, width=30)
        self.nombre.grid(row=1, column=1, pady=5)
        ttk.Label(marco, text="Apellidos:").grid(row=2, column=0, sticky="w", pady=5)
        self.apellidos = ttk.Entry(marco, width=30)
        self.apellidos.grid(row=2, column=1, pady=5)

        ttk.Label(marco, text="Documento:").grid(row=3, column=0, sticky="w", pady=5)
        self.documento = ttk.Entry(marco, width=30)
        self.documento.grid(row=3, column=1, pady=5)

        ttk.Label(marco, text="Fecha de ingreso:").grid(row=4, column=0, sticky="w", pady=5)
        self.fecha = tk.StringVar(value="")
        self.fecha_ingreso = ttk.Entry(marco, textvariable=self.fecha, width=30)
        self.fecha_ingreso.grid(row=4, column=1, pady=5)
        ttk.Label(marco, text=f"Habitación {habitacion.numero} - Precio por día: ${habitacion.precio_dia:,.2f}").grid(row=5, column=0, columnspan=2, pady=5)
        ttk.Label(marco, text="Formato de fecha: día/mes/año. Todos los campos son obligatorios.", wraplength=420).grid(row=6, column=0, columnspan=2, pady=10)
        botones = ttk.Frame(marco)
        botones.grid(row=7, column=0, columnspan=2, pady=(5, 0))
        ttk.Button(botones, text="Registrar ingreso", command=self.registrar).pack(side="left", padx=5)
        ttk.Button(botones, text="Limpiar", command=self.limpiar).pack(side="left", padx=5)
        self.nombre.focus_set()

    def limpiar(self):
        # Recorre cada campo y borra su contenido
        for campo in (self.nombre, self.apellidos, self.documento):
            campo.delete(0, tk.END)

        # Se reinician los valores de los campos a los predetermiandos
        self.fecha.set("")
        self.nombre.focus_set()

    def registrar(self):
        nombre = self.nombre.get().strip()
        apellidos = self.apellidos.get().strip()
        documento = self.documento.get().strip()
        fecha = self.fecha_ingreso.get().strip()
        if nombre == "" or apellidos == "" or documento == "" or fecha == "":
            messagebox.showerror("Datos incompletos", "Completa todos los campos para registrar el ingreso.", parent=self.ventana)
            return

        try:
            fecha_ingreso = leer_fecha(fecha)
            huesped = Huesped(nombre, apellidos, documento)
            self.habitacion.registrar_ingreso(huesped, fecha_ingreso)
        except ValueError as error:
            messagebox.showerror("Datos incorrectos", str(error), parent=self.ventana)
            return

        messagebox.showinfo("Ingreso registrado", f"El huésped se registró en la habitación {self.habitacion.numero}.", parent=self.ventana)
        self.ventana.destroy()


class VentanaHabitaciones:
    def __init__(self, principal, hotel):
        self.hotel = hotel
        self.ventana = tk.Toplevel(principal)
        self.ventana.title("Consultar habitaciones")
        self.ventana.geometry("700x400")
        self.ventana.minsize(560, 350)
        self.ventana.transient(principal)
        self.ventana.grab_set()

        marco = ttk.Frame(self.ventana, padding=20)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text="Habitaciones del hotel", font=("Arial", 15, "bold")).pack(pady=(0, 15))
        marco_tabla = ttk.Frame(marco)
        marco_tabla.pack(fill="both", expand=True)
        # Treeview presenta filas y columnas. show="headings" oculta la columna de arbol porque solo necesitamos una tabla
        self.tabla = ttk.Treeview(marco_tabla, columns=("numero", "precio", "estado"), show="headings", height=10, selectmode="browse")
        self.tabla.heading("numero", text="Habitación")
        self.tabla.heading("precio", text="Precio por día")
        self.tabla.heading("estado", text="Estado")
        self.tabla.column("numero", width=180, minwidth=120)
        self.tabla.column("precio", width=170, minwidth=140, anchor="e")
        self.tabla.column("estado", width=230, minwidth=150)
        # La barra y la tabla se conectan en ambos sentidos para desplazar las filas y actualizar la posicion de la barra
        barra = ttk.Scrollbar(marco_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        ttk.Label(marco, text="Selecciona una habitación en la tabla para registrar el ingreso.", wraplength=530).pack(anchor="w", pady=(15, 0))
        botones = ttk.Frame(marco)
        botones.pack(pady=(10, 0))
        ttk.Button(botones, text="Ocupar habitación", command=self.abrir_ingreso).pack(side="left", padx=5)
        self.actualizar_tabla()

    def actualizar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for habitacion in self.hotel.habitaciones:
            if habitacion.esta_disponible():
                estado = "Disponible"
            else:
                estado = "No disponible"
            # insert agrega una fila al final de la tabla. values recibe una tupla con los valores de cada columna.
            self.tabla.insert("", "end", values=(habitacion.numero, f"${habitacion.precio_dia:,.2f}", estado))

    def abrir_ingreso(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "Selecciona una habitación en la tabla.", parent=self.ventana)
            return
        # item recupera los datos de la fila seleccionada. El primer valor corresponde al numero de habitacion.
        datos = self.tabla.item(seleccion[0], "values")
        numero = int(datos[0])
        habitacion = self.hotel.buscar_habitacion(numero)
        if not habitacion.esta_disponible():
            messagebox.showerror("Habitación ocupada", "La habitación seleccionada no está disponible.", parent=self.ventana)
            return

        ingreso = VentanaIngreso(self.ventana, habitacion)
        # wait_window espera el cierre del formulario sin detener la respuesta de la interfaz. Despues se actualiza el listado.
        self.ventana.wait_window(ingreso.ventana)
        self.ventana.grab_set()
        self.actualizar_tabla()


class VentanaSalida:
    def __init__(self, principal, habitacion):
        self.habitacion = habitacion
        self.ventana = tk.Toplevel(principal)
        self.ventana.title("Salida de huéspedes")
        self.ventana.resizable(False, False)
        self.ventana.transient(principal)
        self.ventana.grab_set()

        marco = ttk.Frame(self.ventana, padding=20)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text=f"Salida de la habitación {habitacion.numero}", font=("Arial", 15, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 15))
        huesped = habitacion.huesped
        ttk.Label(marco, text=f"Huésped: {huesped.nombre} {huesped.apellidos}", wraplength=420).grid(row=1, column=0, columnspan=2, sticky="w", pady=5)
        # strftime convierte la fecha guardada en texto para mostrarla con el mismo formato del formulario
        ttk.Label(marco, text=f"Fecha de ingreso: {habitacion.fecha_ingreso.strftime('%d/%m/%Y')}").grid(row=2, column=0, columnspan=2, sticky="w", pady=5)
        ttk.Label(marco, text=f"Precio por día: ${habitacion.precio_dia:,.2f}").grid(row=3, column=0, columnspan=2, sticky="w", pady=5)
        ttk.Label(marco, text="Fecha de salida:").grid(row=4, column=0, sticky="w", pady=5)
        self.fecha_salida = tk.StringVar()
        self.entrada_fecha = ttk.Entry(marco, textvariable=self.fecha_salida, width=30)
        self.entrada_fecha.grid(row=4, column=1, pady=5)
        self.estado_fecha = ttk.Label(marco, text="Escribe la fecha de salida con el formato día/mes/año.", wraplength=420)
        self.estado_fecha.grid(row=5, column=0, columnspan=2, sticky="w", pady=10)
        botones = ttk.Frame(marco)
        botones.grid(row=6, column=0, columnspan=2, pady=(5, 0))
        self.boton_calcular = ttk.Button(botones, text="Calcular estadía", command=self.calcular, state="disabled")
        self.boton_calcular.pack(side="left", padx=5)
        self.resultado = ttk.Label(marco, text="Días de alojamiento: -\nTotal a pagar: -", font=("Arial", 12, "bold"))
        self.resultado.grid(row=7, column=0, columnspan=2, sticky="w", pady=15)
        botones_salida = ttk.Frame(marco)
        botones_salida.grid(row=8, column=0, columnspan=2, pady=(5, 0))
        self.boton_registrar = ttk.Button(botones_salida, text="Registrar salida", command=self.registrar, state="disabled")
        self.boton_registrar.pack(side="left", padx=5)
        # trace_add llama al metodo cada vez que cambia la fecha para habilitar el calculo solo si es valida.
        self.fecha_salida.trace_add("write", self.validar_fecha)
        self.entrada_fecha.focus_set()

    def validar_fecha(self, *args):
        # Si cambia la fecha se borra el resultado anterior y se exige calcular nuevamente antes de registrar la salida
        self.boton_calcular.config(state="disabled")
        self.boton_registrar.config(state="disabled")
        self.resultado.config(text="Días de alojamiento: -\nTotal a pagar: -")
        try:
            fecha = leer_fecha(self.fecha_salida.get())
            self.habitacion.calcular_estadia(fecha)
        except ValueError as error:
            self.estado_fecha.config(text=str(error))
            return
        self.estado_fecha.config(text="Fecha válida. Puedes calcular la estadía.")
        self.boton_calcular.config(state="normal")

    def calcular(self):
        try:
            fecha = leer_fecha(self.fecha_salida.get())
            dias, total = self.habitacion.calcular_estadia(fecha)
        except ValueError as error:
            messagebox.showerror("Fecha incorrecta", str(error), parent=self.ventana)
            return
        self.resultado.config(text=f"Días de alojamiento: {dias}\nTotal a pagar: ${total:,.2f}")
        self.boton_registrar.config(state="normal")

    def registrar(self):
        try:
            fecha = leer_fecha(self.fecha_salida.get())
            self.habitacion.calcular_estadia(fecha)
            self.habitacion.registrar_salida()
        except ValueError as error:
            messagebox.showerror("No se pudo registrar la salida", str(error), parent=self.ventana)
            return
        messagebox.showinfo("Salida registrada", f"La habitación {self.habitacion.numero} quedó disponible.", parent=self.ventana)
        self.ventana.destroy()


class VentanaPrincipal:
    def __init__(self):
        self.hotel = Hotel()
        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio 8.5 - Hotel")
        self.ventana.geometry("480x230")
        self.ventana.resizable(False, False)

        # Menu crea la barra superior. tearoff=False evita que el menu se separe en otra ventana
        barra_menu = tk.Menu(self.ventana)
        menu = tk.Menu(barra_menu, tearoff=False)
        menu.add_command(label="Consultar habitaciones", command=self.abrir_habitaciones)
        menu.add_command(label="Salida de huéspedes", command=self.abrir_salida)
        # add_cascade agrupa las opciones bajo un titulo y config asigna la barra al menu de la ventana
        barra_menu.add_cascade(label="Menú", menu=menu)
        self.ventana.config(menu=barra_menu)

        marco = ttk.Frame(self.ventana, padding=25)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text="Registro de huéspedes", font=("Arial", 17, "bold")).pack(pady=(10, 15))
        ttk.Label(marco, text="Usa el menú para consultar las habitaciones, registrar ingresos y gestionar las salidas.", wraplength=400, justify="center").pack()

    def abrir_habitaciones(self):
        VentanaHabitaciones(self.ventana, self.hotel)

    def abrir_salida(self):
        # askinteger solicita un entero y controla el rango permitido. Al cancelar devuelve None.
        numero = simpledialog.askinteger("Salida de huéspedes", "Número de habitación a entregar (1 a 10):", parent=self.ventana, minvalue=1, maxvalue=10)
        if numero is None:
            return
        habitacion = self.hotel.buscar_habitacion(numero)
        if habitacion.esta_disponible():
            messagebox.showerror("Habitación disponible", "La habitación no tiene un huésped registrado.", parent=self.ventana)
            return
        VentanaSalida(self.ventana, habitacion)

    def ejecutar(self):
        self.ventana.mainloop()


def Main():
    ventana = VentanaPrincipal()
    ventana.ejecutar()


if __name__ == "__main__":
    Main()
