import cv2
import torch
import threading
import numpy as np
import ttkbootstrap as tb
from tkinter import filedialog, messagebox
from realesrgan import RealESRGANer
from basicsr.archs.rrdbnet_arch import RRDBNet

# =====================
# CONFIGURACIÓN MODELO
# =====================
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model_path = "RealESRGAN_x4.pth"  # Asegúrate de tener este archivo
model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64,
                num_block=23, num_grow_ch=32, scale=4)

# Variables globales
input_path = None
output_path = None

# =====================
# FUNCIONES GUI
# =====================
def seleccionar_imagen():
    global input_path
    input_path = filedialog.askopenfilename(
        title="Selecciona una imagen",
        filetypes=[("Imágenes", "*.png;*.jpg;*.jpeg;*.bmp")]
    )
    if input_path:
        lbl_input.config(text=f"Entrada: {input_path}")

def seleccionar_salida():
    global output_path
    output_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG", "*.png")]
    )
    if output_path:
        lbl_output.config(text=f"Salida: {output_path}")

def procesar():
    if not input_path:
        messagebox.showerror("Error", "Debes seleccionar una imagen de entrada.")
        return
    if not output_path:
        messagebox.showerror("Error", "Debes seleccionar dónde guardar la imagen.")
        return
    
    try:
        scale = escala_var.get()
        tile_size = int(entry_tile.get())
    except:
        messagebox.showerror("Error", "El valor de 'tile' debe ser un número entero.")
        return

    threading.Thread(target=ejecutar_procesado, args=(scale, tile_size), daemon=True).start()

def ejecutar_procesado(scale, tile_size):
    try:
        upsampler = RealESRGANer(
            scale=4,
            model_path=model_path,
            model=model,
            tile=0,
            tile_pad=10,
            pre_pad=0,
            half=False,
            device=device
        )

        img = cv2.imread(input_path, cv2.IMREAD_COLOR)
        h, w, _ = img.shape

        # Calcular tiles
        tiles_x = (w + tile_size - 1) // tile_size
        tiles_y = (h + tile_size - 1) // tile_size
        total_tiles = tiles_x * tiles_y

        progress_bar["maximum"] = total_tiles
        progress_bar["value"] = 0
        lbl_status.config(text="Procesando...")

        # Imagen de salida
        output = np.zeros((h * scale, w * scale, 3), dtype=np.uint8)

        for ty in range(tiles_y):
            for tx in range(tiles_x):
                x1, y1 = tx * tile_size, ty * tile_size
                x2, y2 = min((tx + 1) * tile_size, w), min((ty + 1) * tile_size, h)

                tile = img[y1:y2, x1:x2]
                out_tile, _ = upsampler.enhance(tile, outscale=scale)

                out_y1, out_x1 = y1 * scale, x1 * scale
                out_y2, out_x2 = y2 * scale, x2 * scale

                output[out_y1:out_y2, out_x1:out_x2] = out_tile

                # actualizar progreso
                progress_bar["value"] += 1
                root.update_idletasks()

        cv2.imwrite(output_path, output)

        lbl_status.config(text="Proceso finalizado")
        messagebox.showinfo("Éxito", f"Imagen guardada en:\n{output_path}")
    except Exception as e:
        lbl_status.config(text="Error")
        messagebox.showerror("Error", str(e))


# =====================
# INTERFAZ BOOTSTRAP
# =====================
root = tb.Window(themename="darkly")
root.title("Ampliación de imágenes con Real-ESRGAN")
root.geometry("700x500")

# Botón seleccionar imagen
btn_input = tb.Button(root, text="Seleccionar imagen", command=seleccionar_imagen, bootstyle="info-outline")
btn_input.pack(pady=8)

lbl_input = tb.Label(root, text="Ruta de Entrada: (no seleccionada)", bootstyle="inverse-light")
lbl_input.pack()

# Botón seleccionar salida
btn_output = tb.Button(root, text="Seleccionar ubicación de guardado", command=seleccionar_salida, bootstyle="info-outline")
btn_output.pack(pady=8)

lbl_output = tb.Label(root, text="Ruta de Salida: (no seleccionada)", bootstyle="inverse-light")
lbl_output.pack()

# Escala
escala_var = tb.IntVar(value=4)
frame_escala = tb.Labelframe(root, text="Factor de escala", bootstyle="info")
frame_escala.pack(pady=12)
tb.Radiobutton(frame_escala, text="x2", variable=escala_var, value=2, bootstyle="info-toolbutton").pack(side="left", padx=10)
tb.Radiobutton(frame_escala, text="x3", variable=escala_var, value=3, bootstyle="info-toolbutton").pack(side="left", padx=10)
tb.Radiobutton(frame_escala, text="x4", variable=escala_var, value=4, bootstyle="info-toolbutton").pack(side="left", padx=10)

# Configuración avanzada
frame_tile = tb.Labelframe(root, text="Configuración avanzada", bootstyle="secondary")
frame_tile.pack(pady=12)
lbl_tile = tb.Label(frame_tile, text="Tamaño del tile:", bootstyle="inverse-light")
lbl_tile.pack(side="left", padx=5)
entry_tile = tb.Entry(frame_tile, width=8)
entry_tile.insert(0, "512")
entry_tile.pack(side="left", padx=5)

# Barra de progreso
progress_bar = tb.Progressbar(root, orient="horizontal", length=600, mode="determinate", bootstyle="info-striped")
progress_bar.pack(pady=15)

lbl_status = tb.Label(root, text="Listo", bootstyle="inverse-light")
lbl_status.pack()

# Botón procesar
btn_process = tb.Button(root, text="Procesar imagen", command=procesar, bootstyle="success")
btn_process.pack(pady=20)

# Footer
lbl_footer = tb.Label(root, text="© Creado por Jordi Martin (2025)", bootstyle="inverse-light")
lbl_footer.pack(side="bottom", pady=8)

root.mainloop()
