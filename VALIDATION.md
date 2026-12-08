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

## Interfaz SeviDDE-dark (2026-11-01)

- Tema oscuro sin herencia de la interfaz Bloom; capa Sevi autónoma con sus
  licencias y alias locales, sin enlaces al tema instalado en la máquina.
- KDE carga 21 iconos de menús/herramientas/fechas desde `Nirvana-Interface`,
  tanto en estado normal como deshabilitado.
- KFilePlacesModel conserva los símbolos Deepin de Lugares; hoy/ayer resuelven
  a Sevi. Los seis directorios habituales conservan `folder-*` en color.
- Hashes completos de `Nirvana-Light`, `Nirvana` y `Nirvana-Fallback` idénticos
  antes/después de actualizar la instalación.
- 51 pruebas del escritorio pasan. Las pruebas de composición verifican
  precedencia, ausencia de overrides antiguos, alias portátiles, repetición
  segura y preservación de Light y artwork.
- Construcción desde el kit de fuentes actualizado con todos los nombres a
  16 px: cinco temas y 37.045 enlaces verificados. La ampliación de tamaños
  conserva el mismo generador PNG.
- El instalador actualiza correctamente el tar binario anterior a los cinco
  temas, sin depender del Sevi instalado en el sistema.
- Los informes anteriores corresponden a las revisiones anteriores del tema.

## Interfaz Sevi en claro (2026-11-01)

- Nirvana-Light hereda la misma interfaz Sevi que Dark, con los recursos claros
  originales superpuestos y los símbolos Deepin de la barra lateral conservados.
- 24 iconos cargados con Qt en ambos modos; contraste inspeccionado sobre fondos
  claro y oscuro. Carga normal y deshabilitada comprobada.
- Hashes de Nirvana-Dark y los tres directorios compartidos idénticos antes y
  después de aplicar exclusivamente la variante clara; alias válidos.
- 12 pruebas de composición e instalación pasan, incluida la repetición segura
  y la prioridad de Sevi sobre la interfaz heredada en ambos modos.
