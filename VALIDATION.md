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
- Esta validación histórica usó los recursos tal como estaban en esa versión.
  La colección SVG actual se mantiene en `icons/`.

Los iconos de Deepin se usan en su estado normal estático. Los cursores se conservan en la
colección original, sin cambiar el cursor seleccionado del escritorio.

## Corrección de contraste exclusiva de oscuro

- 2.402 overrides SVG de interfaz en `Nirvana-Dark`, incluido CSS currentColor.
- 26 nombres representativos de los menús de Dolphin cargados con Qt.
- Contraste de `#536076` frente a `#16171a`: 2,82:1; el nuevo `#e8edf5`: 15,25:1.
- 38.063 archivos y enlaces de `Nirvana-Light`, `Nirvana` y `Nirvana-Fallback`
  comparados antes/después: idénticos. Ninguno enlaza hacia `Nirvana-Dark`.
- 46 pruebas del gestor e instaladores, incluyendo CSS, cutouts blancos,
  transparencia, enlaces y preservación de la variante clara.
- Qt conserva una representación distinta para acciones deshabilitadas.
- El icono elegido para Dolphin se conserva en sus nueve tamaños.

## Interfaz propia (2026-12-30)

- `Nirvana-Interface` y las capas de `Nirvana-Light` se construyen desde `interface-icons/layout.json`: ningún
  archivo queda sin dibujo y ningún enlace roto.
- Comparación de cada icono con la construcción anterior: idénticos, salvo los logotipos retirados y los nombres de
  «sistema», que pasan al engranaje de Deepin.
- GTK 3 encuentra y carga los nombres en ambos modos. No se ha comprobado en GTK 4.

