# Validación de Nirvana 1.0.0

- 2.338 nombres de artwork principal, incluidos alias; fallback Bloom local.
- 1.827 trabajos raster, nueve tamaños PNG de 16 a 512 píxeles.
- 2.304 variantes vectoriales monocromas claras/oscuras.
- 16.757 enlaces relativos verificados, sin destinos externos ni rotos.
- Reconstrucción desde el bundle compacto: 41.295 archivos comparados,
  ningún cambio de contenido respecto a los inputs completos.
- Qt: seis nombres representativos en dos variantes y tres tamaños (36 cargas).
- GTK3: seis nombres representativos en dos variantes (12 cargas).
- Nombres probados: org.kde.dolphin, kitty, firefox, user-home, edit-copy,
  x-office-document. Carga real PNG y SVG con los motores nativos.
- 40 pruebas del repositorio Hypr: selección de estilos, claro/oscuro,
  herencia, prioridad de tamaño, ciclos, instalación/actualización y protección
  de temas ajenos. Parseo de los dos QML modificados y recarga de Quickshell.
- Escritorio principal activo; GSettings, KDE y Quickshell: Nirvana-Dark.
- Estado del dock y del buscador idéntico antes/después de activar el estilo.
- Las imágenes originales y el directorio svg/ del repositorio de assets
  permanecen sin modificaciones.

Los DCI se usan en estado normal estático. Los cursores se conservan en la
colección original, sin cambiar el cursor seleccionado del escritorio.
