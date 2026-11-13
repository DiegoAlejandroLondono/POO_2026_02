import tkinter as tk
from tkinter import ttk, messagebox


class Programador:
    def __init__(self, nombre: str, apellidos: str):
        self.validar_campo(nombre)
        self.validar_campo(apellidos)
        self.nombre = nombre.strip()
        self.apellidos = apellidos.strip()

    @staticmethod
    def validar_campo(campo: str):
        campo = campo.strip()

        if campo == "":
            raise ValueError("El nombre y los apellidos no pueden estar vacíos.")

        # El enunciado no permite longitudes iguales o superiores a 20, por eso el limite es 19 caracteres
        if len(campo) >= 20:
            raise ValueError("El nombre y los apellidos deben tener menos de 20 caracteres.")

        # isalpha reconoce letras, incluidas las tildes y la ñ. Se permiten espacios para nombres y apellidos compuestos.
        for caracter in campo:
            if not (caracter.isalpha() or caracter == " "):
                raise ValueError("El nombre y los apellidos solo pueden contener letras y espacios.")


class EquipoMaratonProgramacion:
    def __init__(self, nombre_equipo: str, universidad: str, lenguaje_programacion: str):
        if nombre_equipo.strip() == "" or universidad.strip() == "" or lenguaje_programacion.strip() == "":
            raise ValueError("Debe completar los datos del equipo.")

        self.nombre_equipo = nombre_equipo.strip()
        self.universidad = universidad.strip()
        self.lenguaje_programacion = lenguaje_programacion.strip()
        # La lista almacena objetos Programador, no solamente sus nombres
        self.programadores = []
        self.tamano_equipo = 0

    def esta_lleno(self) -> bool:
        return self.tamano_equipo >= 3

    def puede_participar(self) -> bool:
        # Tener dos integrantes permite participar, pero el cupo solo esta lleno al llegar a tres.
        return 2 <= self.tamano_equipo <= 3

    def anadir(self, programador: Programador):
        if self.esta_lleno():
            raise ValueError("El equipo está completo. No se pueden agregar más de tres programadores.")

        self.programadores.append(programador)
        self.tamano_equipo = len(self.programadores)


class VentanaPrincipal:
    def __init__(self):
        self.equipo = None
        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio 6.7 - Equipo de programación")
        self.ventana.geometry("560x680")
        self.ventana.resizable(False, False)

        self.marco = ttk.Frame(self.ventana, padding=20)
        self.marco.pack(fill="both", expand=True)

        self.titulo = ttk.Label(self.marco, text="Equipo de programación", font=("Arial", 16, "bold"))
        self.titulo.pack(pady=(0, 15))

        # Se agrupan primero los datos del equipo y despues los de sus integrantes.
        self.etiqueta_equipo = ttk.Label(self.marco, text="Nombre del equipo:")
        self.etiqueta_equipo.pack(anchor="w")
        self.campo_equipo = ttk.Entry(self.marco)
        self.campo_equipo.pack(fill="x", pady=(4, 8))

        self.etiqueta_universidad = ttk.Label(self.marco, text="Universidad:")
        self.etiqueta_universidad.pack(anchor="w")
        self.campo_universidad = ttk.Entry(self.marco)
        self.campo_universidad.pack(fill="x", pady=(4, 8))

        self.etiqueta_lenguaje = ttk.Label(self.marco, text="Lenguaje de programación:")
        self.etiqueta_lenguaje.pack(anchor="w")
        self.campo_lenguaje = ttk.Entry(self.marco)
        self.campo_lenguaje.pack(fill="x", pady=(4, 8))

        self.boton_crear = ttk.Button(self.marco, text="Crear equipo", command=self.crear_equipo)
        self.boton_crear.pack(pady=8)

        ttk.Separator(self.marco, orient="horizontal").pack(fill="x", pady=10)

        self.etiqueta_nombre = ttk.Label(self.marco, text="Nombre del programador:")
        self.etiqueta_nombre.pack(anchor="w")
        self.campo_nombre = ttk.Entry(self.marco)
        self.campo_nombre.pack(fill="x", pady=(4, 8))

        self.etiqueta_apellidos = ttk.Label(self.marco, text="Apellidos del programador:")
        self.etiqueta_apellidos.pack(anchor="w")
        self.campo_apellidos = ttk.Entry(self.marco)
        self.campo_apellidos.pack(fill="x", pady=(4, 8))

        self.marco_botones = ttk.Frame(self.marco)
        self.marco_botones.pack(pady=8)
        self.boton_anadir = ttk.Button(self.marco_botones, text="Añadir programador", command=self.anadir_programador)
        self.boton_anadir.pack(side="left", padx=6)
        self.boton_limpiar = ttk.Button(self.marco_botones, text="Limpiar todo", command=self.limpiar)
        self.boton_limpiar.pack(side="left", padx=6)

        # Una etiqueta muestra el listado y otra indica si el equipo ya cumple el minimo o alcanzo el cupo
        self.lista_integrantes = ttk.Label(self.marco, text="Integrantes: ninguno", justify="left", wraplength=510)
        self.lista_integrantes.pack(anchor="w", fill="x", pady=(10, 5))
        self.estado_equipo = ttk.Label(self.marco, text="Primero crea un equipo.", wraplength=510)
        self.estado_equipo.pack(anchor="w", fill="x", pady=5)

    def crear_equipo(self):
        if self.equipo is not None:
            messagebox.showerror("Equipo existente", "Ya hay un equipo creado. Usa Limpiar todo para comenzar otro.")
            return

        try:
            self.equipo = EquipoMaratonProgramacion(
                self.campo_equipo.get(), self.campo_universidad.get(), self.campo_lenguaje.get()
            )
        except ValueError as error:
            messagebox.showerror("Datos incorrectos", str(error))
            return

        # readonly mantiene visibles los datos registrados y evita cambiarlos sin modificar el objeto del equipo.
        for campo in (self.campo_equipo, self.campo_universidad, self.campo_lenguaje):
            campo.config(state="readonly")
        self.actualizar_resultados()

    def anadir_programador(self):
        if self.equipo is None:
            messagebox.showerror("Equipo pendiente", "Primero debe crear el equipo.")
            return

        try:
            programador = Programador(self.campo_nombre.get(), self.campo_apellidos.get())
            self.equipo.anadir(programador)
        except ValueError as error:
            messagebox.showerror("No se pudo añadir", str(error))
            return

        self.campo_nombre.delete(0, tk.END)
        self.campo_apellidos.delete(0, tk.END)
        self.actualizar_resultados()

    def actualizar_resultados(self):
        texto = "Integrantes:\n"
        for i, programador in enumerate(self.equipo.programadores):
            texto += f"{i + 1}. {programador.nombre} {programador.apellidos}\n"
        self.lista_integrantes.config(text=texto)

        if self.equipo.esta_lleno():
            estado = "3 de 3 integrantes. El equipo está completo y puede participar."
        elif self.equipo.puede_participar():
            estado = "2 de 3 integrantes. El equipo puede participar y admite uno más."
        else:
            estado = f"{self.equipo.tamano_equipo} de 3 integrantes. Se necesitan al menos dos para participar."
        self.estado_equipo.config(text=estado)

    def limpiar(self):
        self.equipo = None
        # Los campos readonly se habilitan antes de borrar su contenido
        for campo in (self.campo_equipo, self.campo_universidad, self.campo_lenguaje, self.campo_nombre, self.campo_apellidos):
            campo.config(state="normal")
            campo.delete(0, tk.END)
        self.lista_integrantes.config(text="Integrantes: ninguno")
        self.estado_equipo.config(text="Primero crea un equipo.")

    def ejecutar(self):
        self.ventana.mainloop()


def Main():
    ventana = VentanaPrincipal()
    ventana.ejecutar()


if __name__ == "__main__":
    Main()
