import tkinter as tk
from tkinter import ttk, messagebox


class Vendedor:
    def __init__(self, nombre: str, apellidos: str, edad: int):
        self.verificar_edad(edad)
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad

    def verificar_edad(self, edad: int):
        # raise genera una excepcion  y detiene el metodo. ValueError indica que el valor recibido no es adecuado.
        if edad < 0 or edad > 120:
            raise ValueError("La edad no puede ser negativa ni mayor a 120 años.")

        # Se aceptan edades entre 18 y 120 años
        if edad < 18:
            raise ValueError("El vendedor debe tener al menos 18 años.")

    def imprimir(self) -> str:
        return (
            f"Nombre del vendedor: {self.nombre}\n"
            f"Apellidos del vendedor: {self.apellidos}\n"
            f"Edad del vendedor: {self.edad} años"
        )


class VentanaPrincipal:
    def __init__(self):
        self.vendedor = None

        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio 6.5 - Vendedor")
        self.ventana.geometry("460x460")
        self.ventana.resizable(False, False)

        self.marco = ttk.Frame(self.ventana, padding=20)
        self.marco.pack(fill="both", expand=True)

        self.titulo = ttk.Label(
            self.marco, text="Datos del vendedor", font=("Arial", 16, "bold")
        )
        self.titulo.pack(pady=(0, 15))

        self.etiqueta_nombre = ttk.Label(self.marco, text="Nombre:")
        self.etiqueta_nombre.pack(anchor="w")
        self.campo_nombre = ttk.Entry(self.marco)
        self.campo_nombre.pack(fill="x", pady=(4, 10))

        self.etiqueta_apellidos = ttk.Label(self.marco, text="Apellidos:")
        self.etiqueta_apellidos.pack(anchor="w")
        self.campo_apellidos = ttk.Entry(self.marco)
        self.campo_apellidos.pack(fill="x", pady=(4, 10))

        self.etiqueta_edad = ttk.Label(self.marco, text="Edad en años:")
        self.etiqueta_edad.pack(anchor="w")
        self.campo_edad = ttk.Entry(self.marco)
        self.campo_edad.pack(fill="x", pady=(4, 10))

        self.marco_botones = ttk.Frame(self.marco)
        self.marco_botones.pack(pady=10)

        self.boton_registrar = ttk.Button(
            self.marco_botones, text="Registrar vendedor", command=self.registrar
        )
        self.boton_registrar.pack(side="left", padx=6)

        self.boton_limpiar = ttk.Button(
            self.marco_botones, text="Limpiar", command=self.limpiar
        )
        self.boton_limpiar.pack(side="left", padx=6)

        ttk.Separator(self.marco, orient="horizontal").pack(fill="x", pady=10)

        self.resultado = ttk.Label(
            self.marco, text="", justify="left", wraplength=410
        )
        self.resultado.pack(anchor="w", fill="x", pady=5)

    def registrar(self):
        self.resultado.config(text="")
        self.vendedor = None

        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        texto_edad = self.campo_edad.get().strip()

        if nombre == "" or apellidos == "" or texto_edad == "":
            messagebox.showerror("Datos incompletos", "Debe completar todos los campos.")
            return

        try:
            edad = int(texto_edad)
        except ValueError:
            messagebox.showerror("Edad incorrecta", "La edad debe ser un número entero.")
            return

        try:
            self.vendedor = Vendedor(nombre, apellidos, edad)
        # El error lanzado desde verificar_edad llega a este except. "as error" guarda la excepcion para mostrar su mensaje con str(error).
        except ValueError as error:
            messagebox.showerror("Edad incorrecta", str(error))
            return

        self.resultado.config(text=self.vendedor.imprimir())

    def limpiar(self):
        self.campo_nombre.delete(0, tk.END)
        self.campo_apellidos.delete(0, tk.END)
        self.campo_edad.delete(0, tk.END)
        self.resultado.config(text="")
        self.vendedor = None

    def ejecutar(self):
        self.ventana.mainloop()


def Main():
    ventana = VentanaPrincipal()
    ventana.ejecutar()


if __name__ == "__main__":
    Main()
