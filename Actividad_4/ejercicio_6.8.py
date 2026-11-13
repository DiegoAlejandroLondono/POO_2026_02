import tkinter as tk
from tkinter import ttk, messagebox
# filedialog permite abrir el selector de archivos del sistema
from tkinter import filedialog
# ScrolledText combina un area de texto con una barra de desplazamiento vertical.
from tkinter.scrolledtext import ScrolledText


class LeerArchivo:
    def __init__(self, ruta: str):
        self.ruta = ruta

    def leer(self) -> str:
        # open abre la ruta en modo lectura con "r". encoding="utf-8-sig" reconoce texto UTF-8.
        # with cierra el archivo al terminar
        with open(self.ruta, "r", encoding="utf-8-sig") as archivo:
            # read obtiene el contenido completo del archivo como una cadena de texto.
            return archivo.read()


class VentanaPrincipal:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Ejercicio 6.8 - Lectura de archivos")
        self.ventana.geometry("680x520")
        self.ventana.minsize(580, 430)

        self.marco = ttk.Frame(self.ventana, padding=20)
        self.marco.pack(fill="both", expand=True)

        self.titulo = ttk.Label(self.marco, text="Lector de archivos de texto", font=("Arial", 16, "bold"))
        self.titulo.pack(pady=(0, 12))

        self.descripcion = ttk.Label(
            self.marco,
            text="Selecciona un archivo .txt guardado con codificación UTF-8 para mostrar su contenido.",
            wraplength=530,
            justify="left"
        )
        self.descripcion.pack(fill="x", pady=(0, 12))

        self.marco_botones = ttk.Frame(self.marco)
        self.marco_botones.pack(pady=(0, 12))

        self.boton_abrir = ttk.Button(self.marco_botones, text="Abrir archivo", command=self.abrir_archivo)
        self.boton_abrir.pack(side="left", padx=6)
        self.boton_limpiar = ttk.Button(self.marco_botones, text="Limpiar", command=self.limpiar)
        self.boton_limpiar.pack(side="left", padx=6)

        self.ruta_archivo = ttk.Label(self.marco, text="Archivo: ninguno", wraplength=530, justify="left")
        self.ruta_archivo.pack(anchor="w", fill="x", pady=(0, 8))

        # El area de texto ocupa el espacio disponible y permite recorrer archivos que tengan muchas lineas
        self.contenido = ScrolledText(self.marco, height=12, wrap="word", font=("Consolas", 11), state="disabled")
        self.contenido.pack(fill="both", expand=True)

        self.estado = ttk.Label(self.marco, text="Selecciona un archivo para comenzar.")
        self.estado.pack(anchor="w", pady=(8, 0))

    def abrir_archivo(self):
        # askopenfilename devuelve la ruta elegida. parent asocia el dialogo a esta ventana y filetypes filtra los archivos mostrados.
        ruta = filedialog.askopenfilename(
            parent=self.ventana,
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt")]
        )

        # Al cancelar el selector se recibe una cadena vacia y se conserva lo que ya estaba en pantalla
        if ruta == "":
            return

        self.limpiar()

        try:
            archivo = LeerArchivo(ruta)
            texto = archivo.leer()
        # UnicodeDecodeError indica que el contenido no se puede interpretar con la codificacion elegida.
        except UnicodeDecodeError:
            self.estado.config(text="No se pudo leer el archivo seleccionado.")
            messagebox.showerror("Codificación incorrecta", "No se pudo leer el texto. Guarda el archivo con codificación UTF-8 e inténtalo nuevamente.")
            return
        # OSError incluye errores como archivo inexistente o falta de permiso para abrirlo.
        except OSError as error:
            self.estado.config(text="No se pudo leer el archivo seleccionado.")
            messagebox.showerror("Error de lectura", f"No se pudo leer el archivo.\n{error}")
            return

        self.ruta_archivo.config(text=f"Archivo: {ruta}")
        self.contenido.config(state="normal")
        self.contenido.insert("1.0", texto)
        self.contenido.config(state="disabled")

        if texto == "":
            self.estado.config(text="El archivo se leyó correctamente, pero está vacío.")
        else:
            self.estado.config(text="Archivo leído correctamente.")

    def limpiar(self):
        self.contenido.config(state="normal")
        self.contenido.delete("1.0", tk.END)
        self.contenido.config(state="disabled")
        self.ruta_archivo.config(text="Archivo: ninguno")
        self.estado.config(text="Selecciona un archivo para comenzar.")

    def ejecutar(self):
        self.ventana.mainloop()


def Main():
    ventana = VentanaPrincipal()
    ventana.ejecutar()


if __name__ == "__main__":
    Main()
