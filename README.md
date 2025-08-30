━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🚀🖼️  Real-ESRGAN Image Upscaler GUI  🎨✨
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This project is a **Python desktop application** that allows you to upscale images (super-resolution) using the **Real-ESRGAN** model.  
It includes a **graphical interface with ttkbootstrap** that makes it easy to select images, save results, and choose the scale factor (**x2, x3, or x4**).  

---

## 🚀 Features
- Modern graphical interface with [ttkbootstrap](https://ttkbootstrap.readthedocs.io/).
- Support for upscale **x2, x3, and x4**.
- **Tile size configuration** to process large images without running out of memory.
- Real-time progress bar during processing.
- Compatible with **CPU** and **NVIDIA GPU (CUDA)** if available.
- Exportable as a **.exe for Windows** using PyInstaller.

---

## 📦 Requirements
Before running the program, install the required dependencies:

```bash
pip install torch torchvision torchaudio
pip install opencv-python
pip install numpy
pip install realesrgan basicsr
pip install ttkbootstrap
```

---

## #️ Usage

Run the main script:
```bash
python upscale_finish_color.py
```
1. Select an input image.
2. Select the output save location.
3. Choose the scale factor (x2, x3, x4).
4. Optional: adjust the tile size (recommended 512 or lower for large images).
5. Click Process image and wait until it finishes.
   
---

## 🖥️ Interface

Buttons to select input and output images.
Scale options (x2, x3, x4).
Tile size entry to prevent crashes with large images.
Progress bar showing processing progress.

---

## 📦 Build an Executable on Windows

If you want to create a .exe:

1. ONEFILE version (single executable, larger and slower startup)
Compile with:
```bash
pyinstaller upscale_onefile.spec
```
2. ONEDIR version (portable folder, faster startup, easier debugging)
Don’t forget to include the RealESRGAN_x4.pth model file next to the .exe.
Compile with:
```bash
pyinstaller upscale_onedir.spec
```

---

## 📸 Example Result

Input (500x500) → Output x4 (2000x2000)

---


## 👨‍💻 Author

Project created by Jordi Martin (2025)


_________________________________
Español
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🚀🖼️  Real-ESRGAN Image Upscaler GUI  🎨✨
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# 🖼️ Ampliador de Imágenes con Real-ESRGAN (GUI)

Este proyecto es una aplicación de escritorio en **Python** que permite ampliar imágenes (superresolución) utilizando el modelo **Real-ESRGAN**.  
Incluye una **interfaz gráfica con ttkbootstrap** que facilita la selección de imágenes, el guardado de resultados y la elección del factor de escala (**x2, x3 o x4**).  

---

## 🚀 Características
- Interfaz gráfica moderna con [ttkbootstrap](https://ttkbootstrap.readthedocs.io/).
- Soporte para ampliación **x2, x3 y x4**.
- Configuración de **tamaño de tiles** para procesar imágenes grandes sin agotar memoria.
- Barra de progreso en tiempo real durante el procesamiento.
- Compatible con **CPU** y **GPU NVIDIA (CUDA)** si está disponible.
- Exportable como **.exe para Windows** usando PyInstaller.

---

## 📦 Requisitos
Antes de ejecutar el programa, instala las dependencias necesarias:

```bash
pip install torch torchvision torchaudio
pip install opencv-python
pip install numpy
pip install realesrgan basicsr
pip install ttkbootstrap
```

---

## ▶️ Uso

Ejecuta el script principal:
```bash
python upscale_finish_color.py
```

1. Selecciona una imagen de entrada.
2. Selecciona la ubicación de guardado.
3. Elige el factor de escala (x2, x3, x4).
4. Opcional: ajusta el tamaño del tile (recomendado 512 o menor para imágenes grandes).
5. Pulsa Procesar imagen y espera a que finalice.

---

## 🖥️ Interfaz

Botones para seleccionar la imagen de entrada y salida.
Opciones de escala (x2, x3, x4).
Entrada de tamaño de tile para evitar cuelgues con imágenes grandes.
Barra de progreso que muestra el avance del procesamiento.

---

## 📦 Crear un ejecutable en Windows

Si quieres crear un .exe:

1. Versión ONEFILE (ejecutable único, más pesado y arranca un poco más lento)

Se compila con el siguiente codigo
```bash
pyinstaller upscale_onefile.spec
```
2. Versión ONEDIR (carpeta portable, arranca más rápido, fácil de depurar)
No olvides incluir el archivo del modelo RealESRGAN_x4.pth junto al .exe para que funcione correctamente.

Se compila con el siguiente codigo
```bash
pyinstaller upscale_onedir.spec
```

---

## 📸 Ejemplo de resultado
Entrada (500x500)	Salida x4 (2000x2000)

---

## 👨‍💻 Autor

Proyecto creado por Jordi Martin (2025)


______________________________________________________________________________________


