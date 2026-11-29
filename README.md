# RAMCE’S 360° — prototipo privado v0.1

## Abrir y editar
- Descomprime el ZIP y abre `index.html` en Chrome, Edge o Firefox. No se necesita npm, servidor, cuenta ni base de datos.
- Si prefieres un servidor local, en la carpeta ejecuta `python -m http.server 8000` y abre `http://localhost:8000`.
- `styles.css`: diseño responsive, tipografías y colores.
- `catalogo.js`: selección de 12 productos, enlaces a las fotografías y fichas originales, campos y asociación de modelos.
- `visor.js`: geometría procedural, materiales, WebGL y renderizado de respaldo por CPU con Canvas 2D; controles de rotación y zoom.
- `app.js`: filtros, búsqueda, favoritos locales, ficha de producto, asistente de regalos.
- `assets/`: tres capturas generadas de los modelos ilustrativos.

## Alcance y límites
- No es la web oficial de Ramce’s. Mantener privada hasta obtener aprobación de la marca. Confirmar autorización antes de publicar o reutilizar las fotografías comercialmente.
- Los tres modelos son aproximaciones geométricas hechas para mostrar la funcionalidad, no escaneos ni réplicas exactas. Para producción sustituirlos por modelos validados, idealmente GLB/glTF a partir de CAD o fotos de varios ángulos.
- Los datos se tomaron de las fichas públicas del sitio oficial; no representan inventario confirmado. No se inventaron precios. Las fotos están enlazadas, no almacenadas: requieren conexión y el permiso de carga del sitio remoto. En caso de fallo se muestra un enlace a la ficha original.
- No hay pagos, carrito, login, backend ni panel administrativo. No se envían mensajes: el botón de consulta dirige a la ficha oficial. El asistente usa material, tipo y ocasión; no incluye presupuesto porque faltan precios.
- Se probó en Chromium con renderizado 3D por CPU (WebGL no disponible en el entorno de prueba), filtros, búsqueda, ficha, favoritos, ampliación, asistente y ancho móvil. La ruta WebGL queda pendiente de prueba en equipo compatible.
