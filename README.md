# 🖼️ Image Resizer

Aplicación de escritorio para redimensionar imágenes de forma rápida y sencilla, con interfaz gráfica construida en Python.

## ✨ Características

- Procesamiento de múltiples imágenes a la vez
- Tres modos de redimensión:
  - **Recorte y Llenado** – Rellena el área objetivo recortando los bordes (ideal para fondos de pantalla)
  - **Ajuste Interno** – Mantiene la proporción original, puede dejar bordes vacíos
  - **Ajuste Forzado** – Estira la imagen al tamaño exacto (puede distorsionar)
- Resolución objetivo configurable (por defecto Full HD 1920×1080)
- Guarda las imágenes procesadas como copia en formato JPG sin sobreescribir el original
- Registro de proceso en tiempo real dentro de la app
- Compatible con JPG, PNG, BMP y TIFF
- Corrección automática de DPI en Windows para evitar ventanas borrosas

## 🛠️ Tecnologías usadas

- Python 3
- [Pillow](https://pillow.readthedocs.io/) – procesamiento de imágenes
- Tkinter – interfaz gráfica
- `os`, `platform`, `ctypes` – módulos estándar de Python

## ▶️ Cómo ejecutarlo

1. Clona el repositorio:
````bash
   git clone https://github.com/Alherian1/image-resizer.git
   cd image-resizer
````

2. Instala la dependencia necesaria:
````bash
   pip install Pillow
````

3. Ejecuta la aplicación:
````bash
   python Editor.py
````

## 📸 Uso

1. Abre la app y selecciona el modo de redimensión
2. Haz clic en **"Seleccionar Imágenes"** y elige una o varias
3. Haz clic en **"Redimensionar y Guardar Copias"**
4. Las imágenes procesadas se guardan en la misma carpeta con un sufijo indicando el modo y resolución

## 💡 Lo que aprendí

- Crear interfaces gráficas con Tkinter
- Manipulación de imágenes con Pillow
- Programación orientada a objetos en Python
- Manejo de errores y casos especiales
- Compatibilidad entre sistemas operativos (Windows/Linux/Mac)

## 👨‍💻 Autor

**César Alejandro Velázquez Pineda** – [@Alherian1](https://github.com/Alherian1)

````

---

¿Le cambias algo o lo subimos así? Cuando confirmes te digo los comandos exactos para crear el repo y subirlo. 🚀
````