# Contenido extraído de DCI

`nirvana/` conserva los iconos originales del tema Nirvana, con su estructura interna por tamaño, estado, escala y capa. Los alias de icono y los enlaces entre variantes se convierten en enlaces relativos que resuelven dentro de esta carpeta.

Las imágenes se extraen byte a byte. No se convierten a SVG ni se recodifican. Para acceder a un icono completo, utilizar las imágenes o capas de su tamaño/estado correspondiente; en iconos multicapa, DTK usa la información del nombre de la capa para el color, orden y padding.

`tools/extract_dci.py` permite repetir la extracción sin instalar Deepin. No sobrescribe destinos existentes. La opción explícita `--recover` recupera bloques WebP completos si los metadatos del contenedor están dañados; requiere Pillow. Las recuperaciones usadas se documentan en `reports/`.

Consultar `licenses/` para la atribución y los avisos originales de los paquetes del ISO.
