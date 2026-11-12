import tkinter as tk

from tkinter import ttk

class PruebaExcepciones:
    def __init__(self):
        self.mensajes = []

    def ejecutar_pruebas(self):
        self.mensajes = []

        try:
            self.mensajes.append("Ingresando al primer try")

            # La division provoca ZeroDivisionError y salta al except, la siguiente instruccion del try queda sin ejecutar.
            cociente = 10000 / 0

            self.mensajes.append("Después de la división")

        except ZeroDivisionError:
            self.mensajes.append("División por cero")

        # finally se ejecuta haya ocurrido o no una excepcion.
        finally:
            self.mensajes.append("Primer finally.")

        try:
            self.mensajes.append("Ingresando al segundo try")

            objeto = None
            # Acceder a un atributo inexistente de None genera AttributeError. Asi se adapta a Python la prueba del objeto nulo del libro.
            objeto.atributo_inexistente

            self.mensajes.append("Imprimiendo objeto")

        except ZeroDivisionError:
            self.mensajes.append("División por cero")

        # Los except se revisan en orden. El anterior no captura AttributeError. este si, porque Exception incluye ese tipo de error. El caso general se coloca despues de los especificos.
        except Exception:
            self.mensajes.append("Ocurrió una excepción")

        finally:
            self.mensajes.append("Segundo finally.")

        return self.mensajes


class VentanaPrincipal:
    def __init__(self):
        self.prueba = PruebaExcepciones()

        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio 6.4 - Excepciones")

        self.ventana.geometry("620x460")
        # minsize fija el tamaño minimo permitido al redimensionar la ventana.
        self.ventana.minsize(580, 420)

        self.marco = ttk.Frame(self.ventana, padding=20)

        self.marco.pack(fill="both", expand=True)

        self.titulo = ttk.Label(
            self.marco, text="Prueba de excepciones", font=("Arial", 16, "bold")
        )
        self.titulo.pack(pady=(0, 12))

        # wraplength permite dividir el texto en lineas segun un ancho en pixeles, justify alinea esas lineas dentro de la etiqueta.
        self.descripcion = ttk.Label(
            self.marco,
            text=("Ejecuta las dos pruebas para observar qué mensajes se muestran "
                  "cuando ocurre un error y cuándo se ejecuta finally."),
            wraplength=530,
            justify="left"
        )
        self.descripcion.pack(fill="x", pady=(0, 15))

        self.marco_botones = ttk.Frame(self.marco)
        self.marco_botones.pack(pady=(0, 15))

        self.boton_ejecutar = ttk.Button(
            self.marco_botones, text="Ejecutar pruebas", command=self.mostrar_resultados
        )
        self.boton_ejecutar.pack(side="left", padx=6)

        self.boton_limpiar = ttk.Button(
            self.marco_botones, text="Limpiar", command=self.limpiar
        )
        self.boton_limpiar.pack(side="left", padx=6)

        self.etiqueta_resultados = ttk.Label(self.marco, text="Orden de ejecución:")
        self.etiqueta_resultados.pack(anchor="w", pady=(0, 6))

        # Text permite mostrar varias lineas. wrap="word" evita cortar palabras y state="disabled" impide que el usuario edite los resultados.
        self.resultados = tk.Text(
            self.marco, height=10, width=55, wrap="word",
            font=("Consolas", 11), state="disabled"
        )
        self.resultados.pack(fill="both", expand=True)

    def mostrar_resultados(self):
        mensajes = self.prueba.ejecutar_pruebas()

        # Text debe habilitarse para modificar su contenido desde el programa. al terminar se vuelve a dejar en estado disabled.
        self.resultados.config(state="normal")

        # En Text, "1.0" indica linea 1, caracter 0. el borrado llega hasta el final.
        self.resultados.delete("1.0", tk.END)

        # join une los mensajes con saltos de linea e insert los escribe en Text.
        self.resultados.insert(tk.END, "\n".join(mensajes))
        self.resultados.config(state="disabled")

    def limpiar(self):
        self.resultados.config(state="normal")
        self.resultados.delete("1.0", tk.END)
        self.resultados.config(state="disabled")

    def ejecutar(self):
        self.ventana.mainloop()


def Main():
    ventana = VentanaPrincipal()
    ventana.ejecutar()


if __name__ == "__main__":
    Main()
