# Recursos del tema de iconos heredado

`bloom/` conserva las categorías originales `apps`, `devices`, `emblems`, `mimetypes` y `places`, incluidos sus tamaños, SVG y alias. Se añaden los iconos Bloom de `filesystem-extra.squashfs`. Los directorios de acciones, estados y cursores enlazan a las colecciones correspondientes del repositorio para no duplicarlas.

Son recursos del tema Bloom heredado por Nirvana; no todos son monocromos ni equivalen visualmente a los DCI Nirvana. Los SVG se han copiado sin vectorización ni cambios de color.

El ISO trae 18 alias de aplicaciones hacia `deepin-license-activator.svg` que no existe. En su lugar se han añadido PNG con los mismos nombres de icono, generados a los nueve tamaños solicitados a partir del DCI Bloom original, y los alias correspondientes. Los SVG inexistentes no se han inventado ni se han reemplazado por SVG con un mapa de bits incrustado. Detalles en `reports/source-svg-aliases-repaired.json`.

Esta copia no instala ni activa el tema. Los avisos originales de Deepin se conservan en `licenses/` y `interface-icons/COPYRIGHT`.

Dos SVG originales de aplicaciones (`calibre-gui` y `vim`, tamaño 48) contenían prefijos XML sin declarar. Solo se añadieron sus declaraciones de namespace para permitir su lectura; geometría, colores e imágenes permanecen iguales. Se documenta en `reports/source-svg-namespace-repairs.json`.
