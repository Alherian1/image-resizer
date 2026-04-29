# 1. Importar las librerías necesarias
from PIL import Image
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# Importación condicional para la corrección de DPI en Windows
import platform
if platform.system() == "Windows":
    try:
        from ctypes import windll
    except ImportError:
        # Esto solo ocurrirá si ctypes no está disponible, lo cual es raro en entornos estándar de Python.
        pass

# 2. Definir la resolución máxima deseada por defecto (Full HD)
TARGET_WIDTH = 1920
TARGET_HEIGHT = 1080
JPEG_QUALITY = 95 

class ImageResizerApp(tk.Tk):
    """
    Aplicación de escritorio para redimensionar imágenes usando Tkinter y Pillow.
    """
    def __init__(self):
        super().__init__()
        
        #FIX DPI AWARENESS PARA VENTANAS BORROSAS (Windows)
        if platform.system() == "Windows":
            try:
                windll.shcore.SetProcessDpiAwareness(1) 
            except (NameError, AttributeError):
                pass
        
        self.title("Redimensionador de Imágenes")
        self.geometry("500x500") 
        self.resizable(False, False)
        
        self.image_paths = []
        
        # Variables de control para los límites de resolución
        self.max_width_var = tk.IntVar(value=TARGET_WIDTH)
        self.max_height_var = tk.IntVar(value=TARGET_HEIGHT)
        
        # Variable de control para el MODO DE REDIMENSIÓN (opciones):
        # 1. Recortar y Llenar (Crop and Fill) - Modo Fondo de Pantalla
        # 2. Ajuste Interno (Fit Inside) - Modo Normal
        # 3. Estirar Forzado (Stretch) - Nuevo modo
        self.resize_mode_var = tk.StringVar(value="CROP") 
        
        self.style = ttk.Style(self)
        self.style.theme_use('clam')
        self.style.configure('TButton', font=('Helvetica', 10), padding=6)
        self.style.configure('TLabel', font=('Helvetica', 10))
        self.style.configure('TRadiobutton', font=('Helvetica', 10))

        self.create_widgets()
        self.toggle_resolution_entry_state() 

    def create_widgets(self):
        """Configura todos los elementos de la interfaz gráfica."""
        
        main_frame = ttk.Frame(self, padding="15 15 15 15")
        main_frame.pack(fill='both', expand=True)
        
        # Selección de Modo de Redimension 
        mode_frame = ttk.LabelFrame(main_frame, text="Selección de Modo", padding="10 10")
        mode_frame.pack(pady=5, fill='x')

        ttk.Radiobutton(mode_frame, 
                        text="1. Recorte y Llenado (1920x1080, sin bordes vacíos, con recorte)",
                        variable=self.resize_mode_var, value="CROP",
                        command=self.toggle_resolution_entry_state).pack(anchor='w')
        
        ttk.Radiobutton(mode_frame, 
                        text="2. Ajuste Interno (Mantiene proporción, puede dejar bordes vacíos)",
                        variable=self.resize_mode_var, value="FIT",
                        command=self.toggle_resolution_entry_state).pack(anchor='w')
        
        ttk.Radiobutton(mode_frame, 
                        text="3. Ajuste Forzado (1920x1080, sin recorte, ¡puede distorsionar!)",
                        variable=self.resize_mode_var, value="STRETCH",
                        command=self.toggle_resolution_entry_state).pack(anchor='w')

        # Seccion de Resolucion Maxima (para uso general)
        res_frame = ttk.LabelFrame(main_frame, text="Dimensiones Objetivo (Solo para modo AJUSTE INTERNO)", padding="10 10")
        res_frame.pack(pady=10, fill='x')
        self.res_entries = [] 

        ttk.Label(res_frame, text="Ancho (px):").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        width_entry = ttk.Entry(res_frame, textvariable=self.max_width_var, width=10)
        width_entry.grid(row=0, column=1, padx=5, pady=5)
        self.res_entries.append(width_entry)
        
        ttk.Label(res_frame, text="Alto (px):").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        height_entry = ttk.Entry(res_frame, textvariable=self.max_height_var, width=10)
        height_entry.grid(row=0, column=3, padx=5, pady=5)
        self.res_entries.append(height_entry)
        
        # Botón para seleccionar archivos
        select_button = ttk.Button(main_frame, text="1. Seleccionar Imágenes", command=self.select_files)
        select_button.pack(pady=10, fill='x')

        # Etiqueta de Archivos Seleccionados
        self.file_count_label = ttk.Label(main_frame, text="0 archivos seleccionados.")
        self.file_count_label.pack(pady=5)
        
        # Botón para iniciar el procesamiento
        process_button = ttk.Button(main_frame, text="2. Redimensionar y Guardar Copias", command=self.process_images)
        process_button.pack(pady=15, fill='x')

        # Sección de Estado/Logs
        log_frame = ttk.LabelFrame(main_frame, text="Registro de Proceso", padding="10 10")
        log_frame.pack(fill='both', expand=True)

        self.log_text = tk.Text(log_frame, height=8, state='disabled', wrap='word', font=('Consolas', 9))
        self.log_text.pack(fill='both', expand=True)
        
        # Scrollbar para el registro
        scrollbar = ttk.Scrollbar(log_frame, command=self.log_text.yview)
        scrollbar.pack(side='right', fill='y')
        self.log_text.config(yscrollcommand=scrollbar.set)
        
    def toggle_resolution_entry_state(self):
        """Deshabilita/Habilita las entradas de resolución dependiendo del modo seleccionado."""
        current_mode = self.resize_mode_var.get()
        # Las entradas solo están activas en modo FIT (Ajuste Interno)
        state = 'normal' if current_mode == 'FIT' else 'disabled'
        for entry in self.res_entries:
            entry.config(state=state)

    def select_files(self):
        """Abre el diálogo para seleccionar múltiples archivos de imagen."""
        filetypes = [
            ("Archivos de Imagen", "*.jpg *.jpeg *.png *.bmp *.tiff"),
            ("Todos los archivos", "*.*")
        ]
        self.image_paths = filedialog.askopenfilenames(
            title="Selecciona una o más imágenes para redimensionar",
            filetypes=filetypes
        )
        count = len(self.image_paths)
        self.file_count_label.config(text=f"{count} archivo(s) seleccionado(s).")
        self.log_message(f"Archivos seleccionados: {count}.")

    def log_message(self, message):
        """Añade un mensaje al área de registro (log)."""
        self.log_text.config(state='normal')
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END) 
        self.log_text.config(state='disabled')

    def process_images(self):
        """Inicia el proceso de redimensionamiento para todos los archivos seleccionados."""
        if not self.image_paths:
            messagebox.showerror("Error", "Por favor, selecciona al menos una imagen primero.")
            return

        resize_mode = self.resize_mode_var.get()
        
        # 1. Definir dimensiones objetivo
        if resize_mode == 'FIT':
            max_width = self.max_width_var.get()
            max_height = self.max_height_var.get()
        else: # CROP y STRETCH siempre usan el tamaño de fondo de pantalla
            max_width = TARGET_WIDTH
            max_height = TARGET_HEIGHT
        
        if max_width <= 0 or max_height <= 0:
            messagebox.showerror("Error", "Las dimensiones deben ser números positivos.")
            return

        self.log_message("\n--- INICIANDO PROCESO ---")
        self.log_message(f"Modo: {resize_mode} | Resolución objetivo: {max_width}x{max_height}")

        success_count = 0
        
        # 2. Procesar imagen por imagen
        for path in self.image_paths:
            result = self._resize_core(path, (max_width, max_height), resize_mode)
            self.log_message(result)
            if "Redimensión exitosa" in result:
                success_count += 1

        self.log_message(f"\n--- PROCESO TERMINADO: {success_count}/{len(self.image_paths)} imágenes procesadas ---")
        messagebox.showinfo("Proceso Completo", f"Se redimensionaron {success_count} de {len(self.image_paths)} imágenes.")
        
    def _resize_core(self, image_path: str, target_size: tuple, resize_mode: str):
        """
        Lógica central de redimensionamiento con los 3 modos: CROP, FIT, y STRETCH.
        """
        target_width, target_height = target_size
        
        try:
            img = Image.open(image_path)
            original_width, original_height = img.size
            
            output_msg = f"  -> Procesando: {os.path.basename(image_path)} ({original_width}x{original_height})"

            img_to_save = None
            
            if resize_mode == 'FIT':
                # AJUSTE INTERNO (Mantiene proporción, deja bordes si la proporción no es la misma)
                if original_width <= target_width and original_height <= target_height:
                    return output_msg + " | No se requiere redimensión (Modo FIT)."
                
                width_ratio = target_width / original_width
                height_ratio = target_height / original_height
                resize_ratio = min(width_ratio, height_ratio) # Usar MIN para asegurar que encaje
                
                new_width = int(original_width * resize_ratio)
                new_height = int(original_height * resize_ratio)
                
                img_to_save = img.resize((new_width, new_height), Image.LANCZOS)
                
            elif resize_mode == 'CROP':
                # RECORTAR Y LLENAR (Fondo de Pantalla - Recorta bordes para llenar el área)
                
                # 1. Calcular el ratio de escalado que hará que el lado más corto CUBRA la dimensión objetivo (usar MAX)
                width_ratio = target_width / original_width
                height_ratio = target_height / original_height
                resize_ratio = max(width_ratio, height_ratio) 
                
                # 2. Redimensionar temporalmente la imagen
                scaled_width = int(original_width * resize_ratio)
                scaled_height = int(original_height * resize_ratio)
                
                resized_img = img.resize((scaled_width, scaled_height), Image.LANCZOS)
                
                # 3. Calcular y aplicar el recorte CENTRADO al tamaño exacto
                left = (scaled_width - target_width) // 2
                top = (scaled_height - target_height) // 2
                right = left + target_width
                bottom = top + target_height
                
                img_to_save = resized_img.crop((left, top, right, bottom))
                
            elif resize_mode == 'STRETCH':
                # AJUSTE FORZADO (Estira a 1920x1080, ignora la proporción, causa distorsión)
                img_to_save = img.resize((target_width, target_height), Image.LANCZOS)
                
            
            # --- CONVERSIÓN CRÍTICA: Asegurar formato RGB y JPEG ---
            if img_to_save is None:
                # Esto no debería ocurrir si el flujo es correcto, pero es un buen control de seguridad
                return output_msg + " | Error: La imagen de salida no pudo ser generada."
            
            if img_to_save.mode != 'RGB':
                img_to_save = img_to_save.convert('RGB')
            
            # --- GUARDADO FINAL ---
            base, ext = os.path.splitext(image_path)
            
            # Sufijo basado en el modo
            suffix = f"_{resize_mode.lower()}_{target_width}x{target_height}"
            output_path = f"{base}{suffix}.jpg"
            
            save_params = {'quality': JPEG_QUALITY}
            
            img_to_save.save(output_path, **save_params)
            
            new_width, new_height = img_to_save.size

            return output_msg + f" | Redimensión exitosa a {new_width}x{new_height}. Copia guardada como JPG."

        except FileNotFoundError:
            return f"Error: Archivo no encontrado en la ruta: {image_path}"
        except Exception as e:
            return f"Error al procesar {os.path.basename(image_path)}: {e}"

# 5. Ejecución principal de la aplicación
if __name__ == "__main__":
    try:
        app = ImageResizerApp()
        app.mainloop()
    except Exception as e:
        # En caso de error general (ej. Pillow no instalado correctamente)
        messagebox.showerror("Error Crítico", f"Ha ocurrido un error al iniciar la aplicación: {e}\nAsegúrate de tener instalada la librería Pillow: pip install Pillow")