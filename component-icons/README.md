# Iconos de componentes Deepin

- `base/`: recursos de `filesystem.squashfs`.
- `extra/`: recursos de `filesystem-extra.squashfs`, conservados por separado para evitar sobrescribir otras versiones.
- `shared/` dentro de cada capa: iconos DCI compartidos de `/usr/share/dsg/icons`.
- `dock/`, `shell/` y `control-center/`: iconos de controles, OSD, dock y complementos.
- `standalone/`: imágenes independientes originales SVG, PNG, WebP, etc., cuando existen.
- `_alpha-previews/`: vistas PNG auxiliares de las máscaras alpha8, sobre un color de primer plano oscuro o claro. No sustituyen a los datos originales.

Cada directorio que corresponde a un DCI contiene sus imágenes originales, tamaños, estados, escalas y capas. Los contenedores o alias idénticos enlazan a una copia extraída dentro del repositorio. Los recursos siguen siendo originales; la composición de capas, las paletas y las animaciones de DCI pueden requerir integración con DTK o con el renderizador que los use.

Los manifiestos de `reports/` documentan todas las rutas, sumas SHA-256 y recuperaciones. Se guardan los avisos de licencia de los paquetes propietarios disponibles en el ISO bajo `licenses/`. Esta colección no abarca iconos incrustados únicamente dentro de binarios de aplicaciones.
