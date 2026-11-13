import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np


class CalculosNumericos:
    @staticmethod
    def calcular_logaritmo_neperiano(valor: float) -> float:
        # isfinite comprueba que el valor no sea infinito ni NaN.
        if not np.isfinite(valor) or valor <= 0:
            raise ArithmeticError("El valor debe ser un número positivo y finito para calcular el logaritmo.")

        # np.log(valor) calcula ln(valor). Para base 10 se utiliza np.log10(valor)
        return np.log(valor)

    @staticmethod
    def calcular_raiz_cuadrada(valor: float) -> float:
        # Se exige un valor positivo, aunque 0 tambien es un valor valido para la funcion sqrt   
        if not np.isfinite(valor) or valor <= 0:
            raise ArithmeticError("El valor debe ser un número positivo y finito para calcular la raíz cuadrada.")

        # np.sqrt(valor) devuelve la raiz cuadrada positiva
        return np.sqrt(valor)


class VentanaPrincipal:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio 6.6 - Cálculos numéricos")
        self.ventana.geometry("480x380")
        self.ventana.resizable(False, False)

        self.marco = ttk.Frame(self.ventana, padding=20)
        self.marco.pack(fill="both", expand=True)

        self.titulo = ttk.Label(
            self.marco, text="Cálculos numéricos", font=("Arial", 16, "bold")
        )
        self.titulo.pack(pady=(0, 15))

        self.descripcion = ttk.Label(
            self.marco,
            text="Ingresa un número positivo para calcular su logaritmo natural y su raíz cuadrada.",
            wraplength=430,
            justify="left"
        )
        self.descripcion.pack(fill="x", pady=(0, 15))

        # El mismo campo proporciona el valor para las dos operaciones
        self.etiqueta_valor = ttk.Label(self.marco, text="Valor numérico:")
        self.etiqueta_valor.pack(anchor="w")
        self.campo_valor = ttk.Entry(self.marco)
        self.campo_valor.pack(fill="x", pady=(4, 12))

        self.marco_botones = ttk.Frame(self.marco)
        self.marco_botones.pack(pady=10)

        self.boton_calcular = ttk.Button(
            self.marco_botones, text="Calcular", command=self.calcular
        )
        self.boton_calcular.pack(side="left", padx=6)

        self.boton_limpiar = ttk.Button(
            self.marco_botones, text="Limpiar", command=self.limpiar
        )
        self.boton_limpiar.pack(side="left", padx=6)

        ttk.Separator(self.marco, orient="horizontal").pack(fill="x", pady=10)

        # Cada resultado tiene su propia etiqueta para actualizarlo sin reconstruir la ventana
        self.resultado_logaritmo = ttk.Label(self.marco, text="Logaritmo natural:")
        self.resultado_logaritmo.pack(anchor="w", pady=5)

        self.resultado_raiz = ttk.Label(self.marco, text="Raíz cuadrada:")
        self.resultado_raiz.pack(anchor="w", pady=5)

    def calcular(self):
        # Se borran los resultados anteriores para no confundirlos con una entrada nueva.
        self.resultado_logaritmo.config(text="Logaritmo natural:")
        self.resultado_raiz.config(text="Raíz cuadrada:")
        texto = self.campo_valor.get().strip()

        if texto == "":
            messagebox.showerror("Dato incompleto", "Debe ingresar un valor numérico.")
            return

        try:
            valor = float(texto)
        except ValueError:
            messagebox.showerror("Valor incorrecto", "Ingrese un número. Para los decimales utilice el punto.")
            return

        try:
            logaritmo = CalculosNumericos.calcular_logaritmo_neperiano(valor)
            raiz = CalculosNumericos.calcular_raiz_cuadrada(valor)
        # ArithmeticError permite capturar el error aritmetico que generan los metodos cuando el valor no cumple las condiciones.
        except ArithmeticError as error:
            messagebox.showerror("Valor incorrecto", str(error))
            return

        # :.6g muestra seis cifras significativas y usa notacion cientifica si hace falta para no mostrar valores pequeños como cero.
        self.resultado_logaritmo.config(text=f"Logaritmo natural: {logaritmo:.6g}")
        self.resultado_raiz.config(text=f"Raíz cuadrada: {raiz:.6g}")

    def limpiar(self):
        self.campo_valor.delete(0, tk.END)
        self.resultado_logaritmo.config(text="Logaritmo natural:")
        self.resultado_raiz.config(text="Raíz cuadrada:")

    def ejecutar(self):
        self.ventana.mainloop()


def Main():
    ventana = VentanaPrincipal()
    ventana.ejecutar()


if __name__ == "__main__":
    Main()
