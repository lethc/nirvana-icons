# Tema Nirvana para GTK, Qt y Quickshell

`Nirvana-Light` y `Nirvana-Dark` combinan las imágenes WebP Nirvana originales,
los recursos normales extraídos de DCI y los SVG originales de Bloom.
Las recreaciones de `svg/` no se leen ni se modifican.

Los WebP se decodifican a PNG RGBA sin pérdida adicional, en tamaños
16, 24, 32, 48, 64, 96, 128, 256 y 512. Se conservan los nombres y alias.
Dolphin y sus identificadores de escritorio usan el original `dde-file-manager`
(carpeta azul con documentos) en todos los tamaños.
Los SVG originales permanecen vectoriales. Los símbolos planos monocromos
se adaptan a grafito en claro y blanco suave en oscuro; no se recolorean los
iconos multicolor. Hay alias para Dolphin, Kitty, Code y otras aplicaciones.

La estructura utiliza cuatro temas que deben instalarse juntos:

- `Nirvana`: imágenes de aplicaciones, carpetas, archivos y componentes.
- `Nirvana-Fallback`: vectores y tamaños originales de Bloom.
- `Nirvana-Light` y `Nirvana-Dark`: variantes de interfaz y herencia común.

`hicolor` proporciona los iconos de aplicaciones no incluidos. Los DCI se
exportan como imágenes estáticas del estado normal y primer fotograma;
las animaciones y estados hover/pressed de DTK no se reproducen en XDG.
Los cursores Xcursor y los recursos no correspondientes a un estado normal
siguen en sus colecciones originales y no se activan como tema de cursor.
Los recursos propios de aplicaciones con nombres diferentes a los estándares
solo se usarán cuando la aplicación solicite ese nombre.

## Construir

Dependencias: Python 3.12 o posterior, Pillow (`python-pillow` en Arch),
`librsvg` (`rsvg-convert`) para los PNG pequeños de la barra lateral,
`gtk-update-icon-cache` para actualizar la caché durante la instalación.

```bash
python3 tools/build_theme.py --output build/1.0.0 \
  --archive dist/nirvana-icons-1.0.0.tar.xz
```

El destino de construcción debe ser nuevo. El informe `build-report.json`
registra nombres, tamaños y enlaces verificados. Se incluyen los avisos de
`licenses/`: son assets de distintos paquetes con sus propias licencias.

## Instalar sin permisos de administrador

```bash
python3 tools/install_theme.py --archive dist/nirvana-icons-1.0.0.tar.xz
```

Se instala en `$XDG_DATA_HOME/icons`, normalmente `~/.local/share/icons`.
La herramienta conserva los demás temas, verifica los enlaces y no reemplaza
un directorio Nirvana que no haya instalado ella misma. No selecciona el tema
automáticamente; el gestor del escritorio lo selecciona por modo claro/oscuro.

El tar contiene directamente los cuatro directorios XDG y puede descomprimirse
en el directorio de iconos de otro equipo Linux. También se proporciona un
`PKGBUILD` para producir un paquete Arch; requiere `base-devel` y el tar binario
junto al PKGBUILD. Actualizar su `sha256sums` cuando se reconstruya el tar.

## Bundle del instalador del escritorio

`tools/package_sources.py` reúne solo los inputs necesarios en un tar autónomo
(sin `svg/`, ISO ni rutas externas). El instalador de Hyprland incluye este
bundle con su SHA-256 y genera los PNG localmente con Pillow, sin descargar
este repositorio. El bundle compacto no contiene todos los estados/animaciones
DCI; las extracciones completas permanecen en este repositorio.

```bash
python3 tools/package_sources.py --source . --stage build/source-kit \
  --archive dist/nirvana-sources-1.0.0.tar.xz
```

## Contraste de interfaz en oscuro

`tools/nirvana_dark.py` genera las versiones de los símbolos planos de Bloom
con el color `#e8edf5` solo en `Nirvana-Dark`. Incluye los grises azulados
como `#536076` y los estilos CSS `currentColor`. Conserva transparencias,
estados deshabilitados e ilustraciones multicolor. No escribe en la variante
clara ni en los directorios de artwork compartido. El instalador aplica la
misma corrección a los paquetes construidos anteriormente.

## Lugares y carpetas

Los accesos laterales usan nombres `*-symbolic` propios, generados a partir
de los SVG simbólicos originales de Bloom y adaptados a claro/oscuro. Los
nombres normales de carpetas conservan las imágenes Nirvana a color. No se
sustituyen globalmente los iconos de carpetas por símbolos pequeños.

Papelera y dispositivos incluyen PNG monocromos de 16, 22 y 24 píxeles
para las filas especiales de Dolphin que no usan el icono del marcador.
Los tamaños de 32 píxeles en adelante conservan los PNG originales en color.
