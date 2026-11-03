# Tema Nirvana para GTK, Qt y Quickshell

`Nirvana-Light` y `Nirvana-Dark` combinan las imágenes WebP Nirvana originales,
los recursos normales extraídos de DCI y los SVG originales de Bloom.
Las recreaciones de `svg/` no se leen ni se modifican.

Los WebP se decodifican a PNG RGBA sin pérdida adicional, en tamaños
16, 24, 32, 48, 64, 96, 128, 256 y 512. Se conservan los nombres y alias.
Dolphin y sus identificadores de escritorio usan el original `dde-file-manager`
(carpeta azul con documentos) en todos los tamaños.
Los SVG originales permanecen vectoriales. Ambas variantes utilizan los SVG originales de Sevi, con trazos oscuros en
claro y claros en oscuro, excepto
los símbolos Deepin de la barra lateral. No se recolorean los iconos multicolor. Hay alias para Dolphin, Kitty, Code y otras aplicaciones.

La estructura utiliza cinco temas que deben instalarse juntos:

- `Nirvana`: imágenes de aplicaciones, carpetas, archivos y componentes.
- `Nirvana-Fallback`: vectores y tamaños originales de Bloom.
- `Nirvana-Light`: artwork Nirvana, símbolos laterales Deepin e interfaz Sevi clara.
- `Nirvana-Dark`: artwork Nirvana, símbolos laterales Deepin e interfaz Sevi.
- `Nirvana-Interface`: snapshot autónomo de SeviDDE-dark, con autores y licencia.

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

El tar contiene directamente los cinco directorios XDG y puede descomprimirse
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

## Interfaz clara y oscura

`tools/nirvana_interface.py` reconstruye `Nirvana-Light` y `Nirvana-Dark`: conserva los
PNG de aplicaciones y carpetas mediante alias a `Nirvana`, descarta las capas
antiguas de interfaz Deepin y hereda `Nirvana-Interface`. Los nombres de
acciones/estados de Sevi tienen prioridad sobre los antiguos raster de DCI.
«Modificado hoy» (`go-jump-today`) y «Modificado ayer» (`view-calendar-day`)
utilizan Sevi. La barra lateral conserva los símbolos originales de Deepin.

La fuente está en `interface-icons/sevidde-dark.tar.xz` con SHA-256. Sus enlaces
externos se materializaron, sin modificar el contenido gráfico; los alias son
relativos y locales. Incluye `LICENSE`, `AUTHORS` y procedencia. La instalación
no depende de otro tema Sevi instalado. La variante clara superpone los recursos originales de Sevi claro guardados
en `interface-icons/sevidde-light.tar.xz`, con SHA-256. Los directorios de
artwork compartido se conservan. Los instaladores
actualizados también adaptan los tar binarios construidos anteriormente.

## Lugares y carpetas

Los accesos laterales usan nombres `*-symbolic` propios, generados a partir
de los SVG simbólicos originales de Bloom y adaptados a claro/oscuro. Los
nombres normales de carpetas conservan las imágenes Nirvana a color. No se
sustituyen globalmente los iconos de carpetas por símbolos pequeños.

Papelera y dispositivos incluyen PNG monocromos de 16, 22 y 24 píxeles
para las filas especiales de Dolphin que no usan el icono del marcador.
Los tamaños de 32 píxeles en adelante conservan los PNG originales en color.

## Equivalencias de aplicaciones y exportaciones PNG

`tools/nirvana_apps.py` aplica asociaciones explícitas después de componer la
interfaz de ambos modos. TickTick (`ticktick` y `TickTick`) utiliza
`uos-com.tick-tick`; también se reconocen los identificadores instalados de
Brave Origin, dconf, FontForge, Evince, Inkscape, Steam, DBeaver, Kdenlive y WPS.
Se usan enlaces relativos al artwork original y se conservan todos sus tamaños.
Los instaladores actualizados aplican estas equivalencias también a los tar
binarios anteriores; no necesitan modificar los archivos `.desktop`.

`png/` contiene las exportaciones solicitadas de UOS ID, TickTick, Unknown,
UM y Ulauncher: PNG RGBA de 768 × 768 con los mismos píxeles decodificados
que los WebP originales. El constructor continúa utilizando los originales
de `icons/` para generar los tamaños del tema.
