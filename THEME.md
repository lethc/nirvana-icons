# Tema Nirvana para GTK, Qt y Quickshell

`Nirvana-Light` y `Nirvana-Dark` combinan los SVG de `icons/`,
los PNG de `raster/` para los nombres sin vector y los SVG originales de Bloom.
El constructor toma los iconos de `icons/`.

Los SVG de `icons/` se copian como vectores en `scalable/`; los PNG de `raster/`
(ya hechos en 16, 24, 32, 48, 64, 96, 128, 256 y 512 px) se copian sin cambios. Se conservan los nombres y alias.
Dolphin y sus identificadores de escritorio usan el original `dde-file-manager`
(carpeta azul con documentos) en todos los tamaños.
Los SVG originales permanecen vectoriales. La interfaz de ambas variantes está dibujada en este repositorio, con trazos
oscuros en claro y claros en oscuro, excepto los símbolos Deepin de la barra lateral. No se recolorean los iconos multicolor. Hay alias para Dolphin, Kitty, Code y otras aplicaciones.

La estructura utiliza cinco temas de iconos que deben instalarse juntos:

- `Nirvana`: imágenes de aplicaciones, carpetas, archivos y componentes.
- `Nirvana-Fallback`: vectores y tamaños originales de Bloom.
- `Nirvana-Light`: artwork Nirvana, símbolos laterales Deepin e interfaz clara.
- `Nirvana-Dark`: artwork Nirvana, símbolos laterales Deepin e interfaz oscura, que hereda del siguiente.
- `Nirvana-Interface`: los iconos de interfaz del oscuro y los que son a color en ambos.

`hicolor` proporciona los iconos de aplicaciones no incluidos. Es un tema XDG
estático: las animaciones y estados hover/pressed de DTK no se reproducen.
Los cursores Xcursor originales (`cursor-icons/bloom/`) se instalan como un tema de
cursores aparte, `Bloom`, que no hereda de los demás ni se activa solo. Los recursos no
correspondientes a un estado normal siguen en sus colecciones originales.
Los recursos propios de aplicaciones con nombres diferentes a los estándares
solo se usarán cuando la aplicación solicite ese nombre.

## Iconos de acción redondeados

Dolphin (su menú global y sus menús contextuales) pide por nombre unas sesenta acciones
(`edit-copy`, `tab-new`, `view-filter`, `window-new`…). `tools/nirvana_actions.py` las dibuja con esquinas y terminaciones
redondeadas, un cuerpo apenas teñido y un trazo de 1,6 px sobre una cuadrícula de 24, y las
instala como `actions/scalable` en `Nirvana-Light` y `Nirvana-Dark`. Ese directorio va el primero
en `index.theme`, así que gana a los tamaños fijos para esos nombres. Los colores salen de las clases de paleta de KDE (`ColorScheme-Text`, y
`ColorScheme-NegativeText` para borrar, cerrar, salir y detener), de modo que una aplicación Qt puede
recolorearlos: el tema claro usa `#232629` y `#d93a46`, el oscuro `#eeeeec` y `#ff7b72`.

**Segundo conjunto.** `tools/nirvana_actions_more.py` amplía el estilo a las familias estándar que piden
casi todas las aplicaciones (`go-*`, `document-*`, `edit-*`, `media-*`, `format-*`, `zoom-*`, `mail-*`,
`window-*`, `help-*`, `insert-*`, `system-*`, `dialog-*`, `object-*`, `view-fullscreen`…): unos 130
dibujos nuevos y unos 190 nombres que comparten uno (`go-next-view` es `go-next`), 377 en total con
los de Dolphin.

**Tercer conjunto.** `tools/nirvana_actions_graphics.py` cubre Kdenlive (`kdenlive-*`) y las herramientas de
dibujo de Inkscape y afines: `align-*`, `distribute-*`, `draw-*`, `path-*`, `node-*`, `snap-*`,
`transform-*`, `layer-*`, `paint-*`, `stroke-*`, `edit-table-*` y `format-border-*`. Con los anteriores
son 757 nombres. **Cuarto conjunto.** `tools/nirvana_actions_code.py` cubre Kate y los editores de código:
`code-*`, `quickopen-*`, `project-*`, `debug-*`, `run-build-*`, `vcs-*`, `arrow-*`, `view-history`,
`output_win`, `data-warning`/`data-error` y los de mayúsculas y minúsculas. Son 1 660 nombres en total.
Para saber qué nombres pide una aplicación se intercepta `QIcon::fromTheme` con un `LD_PRELOAD` que los
anota (Kate pide `output_win` y `data-warning`, que caían en Breeze).

**Quinto conjunto.** `tools/nirvana_actions_daily.py` cubre lo cotidiano que faltaba: los botones de
dividir de Dolphin (`view-left-close` y `view-right-close`, que muestran «Cerrar» al dividir), las etiquetas
(`tag-*`), los archivos comprimidos (`archive-*`), los usuarios (`user-*`), `preferences-*`, las carpetas de
lugares (`folder-open-recent`, `folder-saved-search`, `folder-stash`, `folder-tag`), `network-connect`,
`network-disconnect`, `window-shade`, `window-unshade`, `system-upgrade` y los `-symbolic` de GTK
(`go-up/down/previous/next/left/right/home-symbolic` y `dialog-warning-symbolic`): 34 dibujos nuevos y
20 nombres que comparten uno. GTK recolorea un icono `-symbolic` cambiando el relleno de cada
trazado y deja los trazos como están, así que esos no se dibujan con trazo: `outline()` los convierte en formas
rellenas (una cápsula por segmento, todas con el mismo sentido para que la regla de relleno no nulo pinte la
unión). `dialog-warning-symbolic` compartía el triángulo con trazo y en GTK habría perdido la exclamación.

Dos detalles de la instalación que hacen que los iconos nuevos se vean de verdad. Primero, un directorio de
tamaño fijo exacto le gana a uno escalable: la variante clara tiene sus propios tamaños fijos, y Qt
elegía `actions/22` (la barra de herramientas de Dolphin) por encima de `actions/scalable` por muy arriba que
esté en `index.theme`. `replace_fixed_sizes()` pone el dibujo redondeado encima del archivo del mismo nombre de
cada directorio fijo de acciones (el SVG escala, así que vale para todos los tamaños); lo demás no se toca y
la variante oscura, que no tiene tamaños fijos, no cambia. Segundo, GTK y Qt dan por buena la
`icon-theme.cache` de un tema mientras su carpeta raíz no cambie, y añadir archivos en `actions/scalable` no la
cambia: `python3 tools/nirvana_actions.py` ahora ejecuta `gtk-update-icon-cache` (`install.sh` ya lo hacía).

Los SVG terminados están versionados en `interface-icons/actions/{Light,Dark}/`: al instalar solo se
**copian** a `actions/scalable` (copias y no enlaces, porque el repositorio puede ser un clon
temporal que se borra después), sin dibujar nada. `ICONS` sigue siendo la fuente de los dibujos:
tras cambiarlos, `python3 tools/nirvana_actions.py --export` reescribe esa carpeta, y un test
comprueba que no se desincronicen. Sin la carpeta, la instalación los dibuja.

```bash
python3 tools/nirvana_actions.py --export           # regenera interface-icons/actions desde ICONS
python3 tools/nirvana_actions.py                    # sobre ~/.local/share/icons, ambas variantes
python3 tools/nirvana_actions.py --mode Dark --themes DIR
```

`build_theme.py` y `install.sh` ya los incluyen. Para añadir uno, agrega su nombre y sus formas a
`ICONS` (pinceles `s` trazo, `f` cuerpo suave, `d` relleno, `n` trazo negativo, `sd` discontinuo).

## Iconos de estado redondeados

`tools/nirvana_status.py` lleva el mismo estilo a 794 nombres de estado con 214 dibujos: batería (once
niveles, con y sin carga), Wi-Fi y red móvil por nivel, cable, VPN, modo avión, tráfico, Bluetooth, volumen,
micrófono, brillo, luz nocturna, avisos, diálogos, seguridad, presencia, actualizaciones, bloqueo de
mayúsculas, casillas, orientación y tiempo. Los de `gpm-*`, `xfpm-*`, `xfce4-*`, `nm-*`, `knemo-*` y
`blueman-*` comparten dibujo con el nombre estándar.

Cada dibujo se escribe una sola vez, con trazos, y sirve para el nombre normal y para el `-symbolic`. Para el
segundo, `tools/nirvana_outline.py` convierte cada trazo en la superficie que cubre (una cápsula por recta y un
sector de anillo por arco), porque GTK solo recolorea rellenos. Lo que no se alcanza (el resto de un nivel, algo
apagado) va atenuado, y lo negativo lleva además la clase `error`, que GTK pinta con el color de error de su tema.

A diferencia de las acciones, no se añade un directorio: `apply_status()` sustituye el archivo del mismo nombre
en los directorios de hasta 24 px y en los simbólicos, sin tocar los de aplicaciones. Un `status/scalable`
taparía el icono en color que algunos de estos nombres tienen a tamaño grande (`network-wired`, `blueman`). La
variante clara guarda sus propios archivos; la oscura los toma de `Nirvana-Interface`, así que ahí van los
oscuros. Una docena de nombres (`changes-prevent`, `dialog-error-symbolic`…) no existía en la capa clara y
se veía casi blanca sobre blanco; ahora también tiene su versión clara.

```bash
python3 tools/nirvana_status.py --export           # regenera interface-icons/status desde los dibujos
python3 tools/nirvana_status.py                    # sobre ~/.local/share/icons, ambas variantes
```

Para añadir uno, llama a `draw()` con las formas y los nombres (`a-{b,c}{,-symbolic}` se despliega solo). A los
pinceles de las acciones se suman `sf` (trazo atenuado), `m` (relleno atenuado) y `dn` (relleno negativo).

## Iconos simbólicos redondeados

`tools/nirvana_symbols.py` cubre los demás nombres `-symbolic`, que son los que usan GTK 3, GTK 4 y libadwaita:
804 nombres de acciones, dispositivos, tipos de archivo, categorías, emblemas, paneles de ajustes y aplicaciones
genéricas. Donde la acción o el estado ya tenía dibujo se usa el mismo; el resto se dibuja ahí. Todos pasan a
rellenos con `nirvana_outline.py`, igual que los de estado.

- Los `-symbolic-rtl`, que GTK busca primero en árabe o hebreo, son el mismo dibujo en espejo, salvo los que
  llevan números o letras.
- Las acciones no llevan la clase `error` aunque el icono en color sea rojo (`edit-delete`): GTK ya pone fondo rojo
  en los botones destructivos y ahí no se vería.
- `apply_symbols()` sustituye el archivo del mismo nombre en cualquier directorio. Los símbolos originales de
  Deepin de `tools/nirvana_places.py` (`user-home-symbolic`, `folder-music-symbolic`…) no se tocan.

```bash
python3 tools/nirvana_symbols.py --export          # regenera interface-icons/symbols desde los dibujos
python3 tools/nirvana_symbols.py                   # sobre ~/.local/share/icons, ambas variantes
```

## El resto de los iconos

`tools/nirvana_rest.py` pone los demás iconos, cada archivo en el sitio que le da `interface-icons/layout.json`. Usa
cuatro listas:

- `tools/nirvana_programs.py`: 2108 nombres de programas concretos, estados de bandeja, dispositivos y lugares
  pequeños. `SAME` da un dibujo que ya existía y `ALSO` los demás nombres de cada uno. Las piezas comunes (la marca de
  la esquina, el alfabeto de trazos) están en `tools/nirvana_parts.py`.
- `tools/nirvana_colour.py`: emblemas, diálogos de 32 px, categorías, dispositivos grandes y animaciones de espera.
- `tools/nirvana_originals.py`: nombres de archivos, dispositivos y lugares que enlazan al original de Deepin
  (`gnome-mime-application-pdf` es `application-pdf`).
- `tools/nirvana_applications.py`: aplicaciones que enlazan a un original de Deepin, el suyo o el de su oficio, y las
  que llevan un azulejo.

Estos dibujos se generan al construir; no hay copias en `interface-icons/`. También se borran los directorios que
`index.theme` no nombra, porque nada puede mostrarlos.

Una marca que Deepin no trae (Discord, Spotify, Zoom…) no está en ninguna lista: su logotipo no se redibuja, y el
programa muestra el icono que instala en `hicolor`.

La excepción son las otras ediciones de Opera para Linux, que `tools/nirvana_opera.py` dibuja en `icons/` a partir del
icono de Opera: `opera-gx` es el contorno de sus mismas curvas, y `opera-developer` y `opera-beta` llevan una etiqueta,
como los Edge de Deepin. Si `opera-gx` faltara, KDE mostraría `opera`, porque recorta el nombre por el guion antes de
mirar en `hicolor`.

## Construir

Dependencias: solo Python 3.12 o posterior (la biblioteca estándar) y, si quieres
actualizar las cachés al instalar, `gtk-update-icon-cache`. No hacen falta Pillow
ni `librsvg`: las imágenes PNG vienen hechas en `raster/`.

```bash
python3 tools/build_theme.py --output build/1.0.0 \
  --archive dist/nirvana-icons-1.0.0.tar.xz   # --archive es opcional
```

El destino de construcción debe ser nuevo. El informe `build-report.json`
registra nombres, tamaños y enlaces verificados. Se incluyen los avisos de
`licenses/`: son assets de distintos paquetes con sus propias licencias.

## Instalar con `install.sh`

```bash
./install.sh                 # los cinco temas en ~/.local/share/icons
./install.sh -t dark         # solo el oscuro (con Nirvana, Fallback e Interface)
./install.sh -d /usr/share/icons   # para todo el sistema (con sudo)
./install.sh -r              # desinstalar
```

Opciones: `-d DIR` destino, `-t light|dark|all` variante, `-r` desinstalar,
`-a FICHERO` instala un tar de release concreto (se comprueba `FICHERO.sha256`
si existe), `-u URL` carpeta desde la que descargar el release (variable
`NIRVANA_ICONS_URL`), `-h` ayuda.

Dentro de un checkout construye los temas con Python (solo biblioteca estándar).
Si el script está solo, descarga `nirvana-icons.tar.xz` y su `.sha256` de las
releases de GitHub y necesita únicamente bash, tar y curl o wget. En ambos casos
instala el mismo tar: rechaza rutas absolutas o con `..`, enlaces simbólicos
rotos o que salgan del tema, ficheros especiales y entradas ajenas a los cinco
temas; prepara todo junto al destino y lo mueve con rollback si falla.
Solo reemplaza o borra temas que lleven la marca `.nirvana-package`; una carpeta
`Nirvana*` ajena detiene el script. El `.sha256` publicado junto al tar detecta
descargas corruptas, no protege frente a quien controle la release.

No selecciona el tema automáticamente; el gestor del escritorio lo elige por
modo claro/oscuro.

### Publicar un release

```bash
make release        # dist/nirvana-icons.tar.xz y dist/nirvana-icons.tar.xz.sha256 (~50 MB)
gh release create v1.0 dist/nirvana-icons.tar.xz dist/nirvana-icons.tar.xz.sha256
```

`install.sh` descarga siempre `releases/latest`. Antes de publicarlo revisa las
licencias del artwork de Deepin en `licenses/`.

### Sin el script

```bash
python3 tools/install_theme.py --source .   # o --archive FICHERO.tar.xz
python3 tools/install_theme.py --source . --pack FICHERO.tar.xz   # solo crear el tar
```

El tar contiene directamente los cinco directorios XDG y puede descomprimirse
en el directorio de iconos de otro equipo Linux. También se proporciona un
`PKGBUILD` para producir un paquete Arch; requiere `base-devel` y el tar binario
junto al PKGBUILD. Actualizar su `sha256sums` cuando se reconstruya el tar.

## PNG ya hechos (`raster/`)

Los nombres que todavía no tienen SVG y los glifos monocromos de la barra
lateral de Dolphin se guardan como PNG ya hechos, para que construir e instalar
no necesite Pillow ni `librsvg`:

- `raster/<contexto>/<tamaño>/<nombre>.png`: el de 512 px es el original y los
  otros ocho tamaños salen de él.
- `raster/glyphs/<Light|Dark>/<símbolo>-<tamaño>.png`: papelera, disco y equipo
  en 16, 22 y 24 px, dibujados desde los SVG simbólicos de Bloom.

Si cambias uno de esos archivos, regenera el resto con
`python3 tools/make_raster.py` (necesita Pillow y `rsvg-convert`; `--sizes` o
`--glyphs` limitan el trabajo). Cuando conviertas un icono a SVG, bórralo de
`raster/`: el vector tiene prioridad.

## Instalar desde un checkout

```bash
python3 tools/install_theme.py --source .   # lo mismo que ./install.sh sin opciones
```

Construye los cinco temas desde este repositorio y los instala en
`$XDG_DATA_HOME/icons`. El instalador de Hyprland clona el repositorio y ejecuta
este mismo comando. `tools/package_sources.py` reúne los inputs en un tar
autónomo para quien necesite construir sin el repositorio:

```bash
python3 tools/package_sources.py --source . --stage build/source-kit \
  --archive dist/nirvana-sources-1.0.0.tar.xz
```

## Interfaz clara y oscura

`tools/nirvana_interface.py` reconstruye `Nirvana-Light` y `Nirvana-Dark`: conserva los
PNG de aplicaciones y carpetas mediante alias a `Nirvana`, descarta las capas
antiguas de interfaz Deepin y hereda `Nirvana-Interface`. Los nombres de
acciones/estados de la interfaz tienen prioridad sobre los antiguos raster de Deepin. La barra lateral conserva los símbolos originales de Deepin.

`interface-icons/layout.json` dice qué nombres van en cada directorio de `Nirvana-Interface` y de `Nirvana-Light`, es
decir, a qué tamaños un icono es de un color y a cuáles es a color. Al construir se crean esos archivos vacíos y los
módulos de dibujo los rellenan. Si alguno queda vacío, `build_theme.py` se detiene y lo nombra; para añadir un icono
hay que darle un dibujo y ponerlo en la lista. Los directorios de artwork compartido se conservan. Los instaladores
actualizados también adaptan los tar binarios construidos anteriormente.

## Lugares y carpetas

Los accesos laterales usan nombres `*-symbolic` propios, generados a partir
de los SVG simbólicos originales de Bloom y adaptados a claro/oscuro. Los
nombres normales de carpetas conservan las imágenes Nirvana a color. No se
sustituyen globalmente los iconos de carpetas por símbolos pequeños.

Papelera y dispositivos incluyen PNG monocromos de 16, 22 y 24 píxeles
para las filas especiales de Dolphin que no usan el icono del marcador.
Los tamaños de 32 píxeles en adelante conservan los PNG originales en color.

### Carpetas de colores y con símbolo

Los gestores de archivos ofrecen un color o un símbolo para cada carpeta con nombres fijos
(`folder-red`, `folder-cloud`…); el diálogo «Crear nueva carpeta» de Dolphin es un ejemplo.
El paquete trae el mismo dibujo que `folder`:

- en rojo, naranja, amarillo, verde, cian, azul, violeta, magenta, marrón, gris y negro
  (`folder-blue` es un alias de la carpeta tal cual);
- con un símbolo: nube, desarrollo, juegos, correo, impresión, comprimidos, temporales e
  importante (`folder-cloud`, `folder-development`, `folder-games`, `folder-mail`,
  `folder-print`, `folder-tar`, `folder-temp`, `folder-important`).

Los SVG terminados están en `icons/` y se vuelven a dibujar con:

```bash
python3 tools/nirvana_folders.py
```

Los colores se cambian en OKLCH, que conserva las luces y sombras del original. En el tema claro
sustituyen también al contorno gris de 16 px de los temas de estilo Breeze.

## Equivalencias de aplicaciones y exportaciones PNG

`tools/nirvana_apps.py` aplica asociaciones explícitas después de componer la
interfaz de ambos modos. TickTick (`ticktick` y `TickTick`) utiliza
`uos-com.tick-tick`; también se reconocen los identificadores instalados de
Brave Origin, dconf, FontForge, Evince, Inkscape, Steam, DBeaver, Kdenlive y WPS.
Se usan enlaces relativos al artwork original y se conservan todos sus tamaños.
Los instaladores actualizados aplican estas equivalencias también a los tar
binarios anteriores; no necesitan modificar los archivos `.desktop`.
