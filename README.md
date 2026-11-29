# RAMCE’S 360° — prototipo privado v0.2

## Publicar y probar
1. Descomprime el ZIP. Entra en `ramces-demo`.
2. Sube **todo el contenido** de esa carpeta al repositorio (incluida `assets/models/`). `index.html` debe quedar en la raíz de publicación.
3. En GitHub, Settings → Pages → Deploy from a branch → main → /(root) → Save.
4. Para probar en tu PC antes de publicar, abre una terminal en `ramces-demo`, ejecuta `python -m http.server 8000` y visita `http://localhost:8000`. Los GLB usan fetch y necesitan HTTP/HTTPS; no abrir directamente con file://. No se requiere npm, servidor de pago, API ni base de datos.

## Catálogo y modelos 3D
13 fichas, 6 con experiencia 3D. Se mantienen los tres anillos conceptuales de la primera versión y se incorporan tres reconstrucciones con malla GLB:
- `colgante-69`: Medalla San Expedito → `assets/models/san-expedito.glb` (versión HD).
- `colgante-68`: Colgante rostro de Cristo → `assets/models/cristo.glb`.
- `colgante-serpiente-demo`: Colgante serpiente y pentagrama → `assets/models/serpiente.glb`. Ficha nueva a partir de la foto aportada; material, peso, medidas, precio y disponibilidad pendientes de confirmar. Se agrupa provisionalmente bajo Plata por su aspecto. El enlace dirige al catálogo general, no a una ficha específica.

Cada ficha muestra el render de portada, y ofrece fotografía original y vista 3D con giro, zoom, restablecimiento y ampliación. Los GLB se cargan al entrar en la vista 3D; se liberan recursos al salir. Si WebGL no está disponible o el modelo no carga, aparece una imagen de respaldo y se conserva la pestaña de fotografía. Las fotos aportadas de estas tres piezas están en `assets/photos/`. Los demás productos conservan sus enlaces originales.

## Archivos
- `styles.css`: diseño responsive.
- `catalogo.js`: productos, datos de referencia y asociación de modelos.
- `visor.js`: renderizador WebGL, geometría procedural y respaldo Canvas 2D para los anillos.
- `glb.js`: lector de los GLB estáticos incluidos (glTF 2.0, triángulos indexados, sin compresión ni transformaciones de nodo); calcula normales suaves. Usa el sombreado metálico del visor, no un motor PBR completo.
- `app.js`: búsqueda, filtros, favoritos locales, ficha, controles, carga bajo demanda y asistente de regalos.
- `assets/`: fotografías, renders y GLB.

## Alcance y límites
- Propuesta privada, no web oficial. Obtener autorización de la joyería antes de publicación pública o uso comercial de imágenes y marca.
- Los modelos son recreaciones ilustrativas de referencia, no escaneos ni especificaciones de fabricación; reverso, grosor y relieve estimados. Los datos originales no son inventario confirmado y no se inventaron precios.
- No hay pagos, carrito, login, backend ni panel administrativo. El botón de consulta enlaza al sitio oficial. Las fotografías remotas de otras piezas requieren conexión y permiso del sitio de origen.
- Validación v0.2: sintaxis JS, lectura real de los tres GLB e índices válidos; prueba aislada en Chromium del catálogo (13 fichas), filtro de 6 piezas 3D, apertura de los tres productos, cambio a fotografía y respaldo sin WebGL. El entorno bloquea navegación a servidor local y no ofrece WebGL, por lo que la prueba de render interactivo GPU y publicación efectiva en GitHub Pages quedan pendientes en un dispositivo compatible.
