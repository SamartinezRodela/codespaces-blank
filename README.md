# Compilar múltiples scripts Python a EXE con GitHub Actions

Este proyecto contiene varios scripts Python que se compilan automáticamente a `.exe` en cada push.

## Scripts disponibles

- `guardar_pdf_path.py`: Copia un archivo PDF a una ruta de salida, creando carpetas si es necesario.
- `saludar.py`: Script simple que saluda con un nombre como argumento.
- `procesar_pdf.py`: Procesa PDFs (copia, analiza metadatos, busca templates).
- `dispatcher.py`: Punto de entrada único que enruta a múltiples comandos.

## Estructura del proyecto

- Archivos Python (`.py`)
- `requirements.txt`: Dependencias
- `.github/workflows/build-python-exe.yml`: Workflow de Actions para compilar todos los exe

## Workflow de GitHub Actions

El workflow está configurado para ejecutarse en:
- `push` a `main` o `master`
- `pull_request`
- `workflow_dispatch` (manual)

### Proceso del workflow

1. Checkout del código
2. Instala Python 3.12 y dependencias
3. Compila cada `.py` a `.exe` con PyInstaller
4. Sube 4 artifacts separados (uno por cada exe)

## Pasos para ejecutar desde cero

1) Clona/crea el repositorio con estos archivos:
   - `guardar_pdf_path.py`
   - `saludar.py`
   - `procesar_pdf.py`
   - `dispatcher.py`
   - `requirements.txt` (puede estar vacío)
   - `.github/workflows/build-python-exe.yml` (workflow)

2) En la rama `main`, haz commit y push:
```bash
git add .
git commit -m "Add Python scripts + build workflow"
git push origin main
```

3) En GitHub → Actions verás la ejecución del workflow.

4) Cuando termine, descarga los artifacts:
   - `guardar_pdf_path-exe`
   - `saludar-exe`
   - `procesar_pdf-exe`
   - `dispatcher-exe`

## Ejemplos de uso (Windows)

### guardar_pdf_path.exe
```cmd
guardar_pdf_path.exe "{\"input_path\":\"C:\\temp\\origen.pdf\",\"output_path\":\"C:\\temp\\destino\",\"relative_path\":\"carpeta\\nuevo.pdf\"}"
```

### saludar.exe
```cmd
saludar.exe "Juan"
```

### procesar_pdf.exe
```cmd
procesar_pdf.exe "{\"input_path\":\"C:\\archivo.pdf\",\"file_name\":\"archivo.pdf\",\"output_path\":\"C:\\salida\",\"base_path\":\"C:\\templates\",\"style\":\"moderno\",\"size\":\"A4\"}"
```

### dispatcher.exe
```cmd
dispatcher.exe generar_pdf "{\"titulo\":\"Mi Doc\",\"contenido\":\"Contenido aquí\",\"nombre_archivo\":\"doc.pdf\"}"
dispatcher.exe test_imports
dispatcher.exe quick_test
```

## Notas

- Si el exe no se crea, revisa el log en GitHub Actions para ver qué falló.
- Cada script se compila de forma independiente; si uno falla, los otros aún se generan.
- Los artifacts tienen nombres descriptivos para fácil identificación.
