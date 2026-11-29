# Colgante Ramces - demostración 3D

- `colgante_ramces.glb`: modelo glTF binario, escala aproximada en metros, materiales PBR.
- `index.html`: visor interactivo mediante model-viewer (requiere conexión a internet para cargar el componente desde unpkg).
- `generar_modelo.py`: fuente paramétrica editable; requiere Python, numpy, scipy y trimesh (`pip install numpy scipy trimesh`).

## GitHub Pages
Sube index.html y colgante_ramces.glb a la raíz de un repositorio. En Settings > Pages selecciona Deploy from a branch, main y /(root). Guarda y usa la URL que GitHub indique.

Para probar localmente, en esta carpeta ejecuta `python -m http.server 8000` y abre http://localhost:8000.

La geometría es una interpretación de la fotografía frontal. Reverso, grosor y dimensiones no verificados. Modelo visual de varias mallas superpuestas; no es un modelo CAD validado para fabricación ni impresión 3D.
