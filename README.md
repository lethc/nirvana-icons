# nirvana-icons

Iconos de Deepin/Nirvana como SVG (y PNG donde todavía no hay vector), junto con los recursos Bloom y de interfaz.

| Directorio | Contenido |
|---|---|
| `icons/` | Arte de Nirvana: `*_image.svg` (vectores y alias relativos). Guarda aquí los iconos nuevos. |
| `raster/` | PNG ya hechos para los nombres que aún no tienen SVG, en los nueve tamaños (`<contexto>/<tamaño>/<nombre>.png`), y los glifos de la barra lateral de Dolphin (`glyphs/`). El constructor solo los copia. |
| `interface-icons/` | Acciones y estados originales de Bloom en SVG, con sus alias y atribución. |
| `theme-icons/bloom/` | Iconos originales de aplicaciones, dispositivos, emblemas, tipos de archivo y carpetas/lugares, con todos sus tamaños. |
| `cursor-icons/bloom/` | Cursores Xcursor originales, incluidas sus animaciones y alias. |
| `component-icons/` | Imágenes de componentes Deepin (dock, controles del sistema, OSD, shell y recursos compartidos), separadas por imagen base/extra. Se conservan como referencia: el constructor ya no las lee. |
| `reports/` | Comparación, inventarios, procedencia, variantes, hashes y recuperaciones documentadas. |
| `licenses/` | Avisos originales de los paquetes propietarios disponibles en el ISO. |
| `tools/` | Constructor e instaladores del tema (véase `THEME.md`). |

## Comparación con el ISO

La carpeta inicial tenía 665 nombres frente a los 1.439 DCI de Nirvana: faltaban 774 nombres. De ellos, 771 eran alias del ISO. Otros dos nombres (`uos-activator` y `safebox`) tenían exactamente las mismas imágenes que `deepin-license-activator` y `folder-safe-box`. El único dibujo no representado antes era `notification-lock-screen-failed` (144 × 144).

Se añadieron una imagen original y 773 enlaces relativos. Las 665 imágenes iniciales coinciden byte a byte con el contenido original y no se sobrescribieron. El [informe completo](reports/nirvana-comparison.md) detalla la comparación y las variantes adicionales.

## Origen y extracción

Recursos obtenidos de `deepin-desktop-community-25.2.0-amd64.iso`, imágenes `live/filesystem.squashfs` y `live/filesystem-extra.squashfs`. Se recopilan Nirvana, el fallback Bloom y los recursos independientes de componentes Deepin; no se exportan las otras familias visuales (Flow, Vintage, etc.) ni recursos incrustados únicamente en binarios.

Los iconos de Deepin venían en contenedores DCI, un formato que solo entiende Deepin. Se extrajeron una vez a imágenes sueltas; este repositorio ya no guarda esa extracción ni el extractor. Los nombres que ya tienen SVG usan ese vector sin cambios; los que no, tienen sus PNG ya hechos en `raster/` (el de 512 px es el original; `tools/make_raster.py` regenera los demás tamaños). Los datos no se convierten a SVG de forma automática. Los informes de `reports/` documentan las rutas, sumas SHA-256 y recuperaciones de la extracción original. La última versión que incluía `dci-extracted/` y `tools/extract_dci.py` es el commit `d204d9f9`.

Para instalar el tema, véase `THEME.md`. La adaptación automática de color y las animaciones DCI de DTK no existen en este tema XDG estático.

## Autoría y licencias

Los recursos originales pertenecen a Deepin/UnionTech y a sus respectivos autores. Consultar los avisos conservados en `licenses/` e `interface-icons/COPYRIGHT`. No se asigna una licencia única nueva a las distintas colecciones. Procedencia original: [deepin-desktop-theme](https://github.com/linuxdeepin/deepin-desktop-theme) y [deepin-icon-theme](https://github.com/linuxdeepin/deepin-icon-theme).

## Tema instalable

El [tema Nirvana claro/oscuro](THEME.md) combina los SVG de `icons/` y
los recursos de interfaz en un paquete XDG compatible con GTK, Qt y Quickshell.
Se instala con `./install.sh` (opciones `-t light|dark|all`, `-d`, `-r`) y
`make release` crea el tar prebuilt que ese script descarga. Incluye también PKGBUILD. Los resultados locales
se guardan en `dist/`.
Las comprobaciones están en [VALIDATION.md](VALIDATION.md).
