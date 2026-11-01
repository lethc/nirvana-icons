# Comparación de iconos Nirvana

Origen: `deepin-desktop-community-25.2.0-amd64.iso`, `live/filesystem.squashfs`, `/usr/share/dsg/icons/nirvana`.

| Resultado | Cantidad |
|---|---:|
| Nombres en `icons/` antes de esta revisión | 665 |
| Nombres `.dci` de Nirvana en el ISO | 1.439 |
| Archivos DCI reales / alias del ISO | 668 / 771 |
| Imágenes existentes que coinciden byte a byte con el original | 665 |
| Nombres ausentes | 774 |
| Dibujos de esos nombres que no estaban ya en `icons/` | 1 |
| Nombres finales en `icons/` | 1.439 |

## Nombres de archivos DCI reales que faltaban

- `uos-activator`: imagen idéntica a `deepin-license-activator_image.webp`; añadido como alias.
- `safebox`: imagen idéntica a `folder-safe-box_image.webp`; añadido como alias.
- `notification-lock-screen-failed`: imagen nueva de 144 × 144; extraída sin recodificación.

Además, se añadieron los 771 alias originales, conservando sus relaciones y evitando duplicar imágenes. No se modificó ninguna de las 665 imágenes preexistentes.

## Variantes y archivo dañado

`dci-extracted/nirvana/` contiene el contenido de los 668 DCI reales y directorios enlazados para sus 771 alias. Conserva tamaños, estados, escalas, capas y enlaces internos: 672 archivos WebP físicos, incluidos cuatro tamaños adicionales respecto de una imagen por archivo DCI. Las variantes `normal.dark` que apuntan a `normal.light` se mantienen enlazadas.

El DCI original `deepin-xdgicon-convert.dci` tiene longitudes de archivo inconsistentes. Se recuperó su único bloque WebP íntegro verificándolo con Pillow. Coincide byte a byte con la imagen preexistente. Se conserva bajo `recovered/`; no se inventó una estructura de estados para este archivo.

Los detalles por nombre, SHA-256, tamaños y rutas están en los informes JSON de esta carpeta.
