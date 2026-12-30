# nirvana-icons

Los iconos Nirvana de Deepin 25, adaptados para usarlos en cualquier escritorio Linux: GNOME, KDE Plasma,
Hyprland y demás. Vienen en versión clara y oscura, casi todos como SVG, y con los cursores Bloom.

![Iconos de las aplicaciones de Deepin](preview/deepin.png)

El arte original es de Deepin. Este repositorio lo convierte en un tema que entienden GTK y Qt, y le añade
las carpetas de colores y los iconos redondeados de interfaz: acciones, estados, símbolos, ajustes y emblemas.

- [Cómo se ve](#cómo-se-ve)
- [Instalación](#instalación)
- [Contenido del repositorio](#contenido-del-repositorio)
- [Autoría y licencias](#autoría-y-licencias)

## Cómo se ve

Dolphin con `Nirvana-Light` y `Nirvana-Dark`:

![Dolphin con el tema claro](preview/dolphin-light.png)

![Dolphin con el tema oscuro](preview/dolphin-dark.png)

### Aplicaciones

Más de 1300 nombres de aplicaciones, entre las de Deepin y las habituales en Linux. Un programa que no esté entre
ellos muestra su propio icono.

![Firefox, Chrome, Telegram, GIMP, Blender, VS Code y otras aplicaciones](preview/apps.png)

### Carpetas

Once colores y carpetas con símbolo. Se eligen desde el gestor de archivos; en Dolphin, en las propiedades de
la carpeta.

![Carpetas de once colores y carpetas con símbolo](preview/folders.png)

### Acciones

883 nombres de acciones para menús y barras de herramientas, redibujados con trazo redondeado. Cubren Dolphin,
Kate, Kdenlive, Inkscape y las familias estándar que piden casi todas las aplicaciones.

![Iconos de acción en claro y en oscuro](preview/actions.png)

### Estados

794 nombres de estado para paneles, bandejas y ajustes, con el mismo trazo: batería, redes, sonido, Bluetooth,
brillo, avisos, seguridad y tiempo.

![Iconos de estado en claro y en oscuro](preview/status.png)

### Símbolos

804 nombres `-symbolic`, los que piden las aplicaciones GTK y GNOME: botones, menús, dispositivos, tipos de
archivo, categorías y ajustes. GTK los pinta con el color de texto de cada ventana.

![Iconos simbólicos en claro y en oscuro](preview/symbols.png)

### De programas concretos

2108 nombres que solo piden algunos programas: hojas de cálculo, mapas estelares, editores de UML, contabilidad,
gestores de paquetes, métodos de entrada y bandejas. El icono de bandeja de una marca muestra para qué sirve el
programa, no su logotipo.

![Iconos de programas concretos en claro y en oscuro](preview/programs.png)

### Ajustes, dispositivos y emblemas

Las páginas de ajustes, los dispositivos y los oficios sin icono de Deepin llevan un azulejo de color con el mismo
dibujo. Los emblemas son discos de color con el signo en blanco.

![Azulejos de ajustes y emblemas en claro y en oscuro](preview/tiles.png)

### Archivos y dispositivos

![Tipos de archivo, discos y dispositivos](preview/files.png)

### Cursores Bloom

![Cursores Bloom](preview/cursors.png)

## Instalación

El instalador copia seis temas:

- `Nirvana-Light` y `Nirvana-Dark`: los que se eligen en el escritorio.
- `Nirvana`, `Nirvana-Fallback` y `Nirvana-Interface`: la base que usan los dos anteriores.
- `Bloom`: los cursores originales de Deepin, con sus animaciones. Se elige en los ajustes de cursor.

### Requisitos

- Desde un clon del repositorio: `bash`, `tar` y Python 3.12 o posterior (solo la
  biblioteca estándar; no hacen falta Pillow ni librsvg).
- Con el script suelto (descarga el release ya construido): `bash`, `tar` y `curl` o `wget`.
- Opcional: `gtk-update-icon-cache`, que el script usa si está disponible.

### Instalar

```bash
git clone https://github.com/lethc/nirvana-icons.git
cd nirvana-icons
./install.sh
```

Sin opciones instala los seis temas para tu usuario en `~/.local/share/icons`
(o `$XDG_DATA_HOME/icons`), sin permisos de administrador. Construir desde el
clon tarda alrededor de un minuto.

| Opción | Efecto |
|---|---|
| `-t light`, `-t dark`, `-t all` | Variante a instalar (por defecto `all`). `light` y `dark` instalan también `Nirvana`, `Nirvana-Fallback` y `Nirvana-Interface`, porque dependen de ellos, y `Bloom`. |
| `-d DIR` | Directorio de iconos de destino. |
| `-r` | Desinstalar (admite `-t` y `-d`). |
| `-a FICHERO` | Instalar un tar de release concreto en lugar de construir o descargar; si existe `FICHERO.sha256`, se verifica. |
| `-u URL` | Carpeta de la que descargar `nirvana-icons.tar.xz` (también la variable `NIRVANA_ICONS_URL`). |
| `-h` | Ayuda. |

Ejemplos:

```bash
./install.sh -t dark                      # solo el oscuro
./install.sh -t light -d ~/.icons         # solo el claro, en otro directorio
sudo ./install.sh -d /usr/share/icons     # para todos los usuarios
```

Sin clonar nada, descarga el script y úsalo: baja el [release](https://github.com/lethc/nirvana-icons/releases/latest)
más reciente (`nirvana-icons.tar.xz` y su `.sha256`) y lo instala igual. Solo
necesita `bash`, `tar` y `curl` o `wget`.

```bash
curl -fsSLO https://raw.githubusercontent.com/lethc/nirvana-icons/main/install.sh
bash install.sh              # acepta las mismas opciones, p. ej. -t dark
```

Conviene leer el script antes de ejecutarlo.

El script no cambia el tema activo. Elígelo tú:

```bash
gsettings set org.gnome.desktop.interface icon-theme 'Nirvana-Light'   # GNOME, GTK
plasma-apply-icontheme Nirvana-Dark                                    # KDE Plasma
```

o desde los ajustes de iconos de tu escritorio. Los cursores se eligen aparte
(`gsettings set org.gnome.desktop.interface cursor-theme 'Bloom'`, o en Hyprland
`hyprctl setcursor Bloom 24` junto con `XCURSOR_THEME=Bloom` y `HYPRCURSOR_THEME=Bloom`). Si usas la configuración de
Hyprland/Quickshell de este mismo autor, el modo claro/oscuro los alterna solo.

### Actualizar

Vuelve a ejecutar `./install.sh` (tras `git pull`): reemplaza los temas ya
instalados por el script y deja el resto como estaba. Si algo falla a mitad,
restaura los anteriores.

### Desinstalar

```bash
./install.sh -r                       # todos los temas, Bloom incluido
./install.sh -r -t dark               # solo Nirvana-Dark
./install.sh -r -d /usr/share/icons   # si los instalaste con -d (con sudo en rutas del sistema)
```

Con `-t light` o `-t dark` solo se borra `Nirvana-Light` o `Nirvana-Dark`; los temas
base y `Bloom` permanecen porque la otra variante puede necesitarlos. Usa `-r` sin `-t` para
quitar todo.

### Qué comprueba el script

- Solo reemplaza o borra carpetas que él mismo instaló (llevan un fichero
  `.nirvana-package`). Si ya existe una carpeta `Nirvana*` ajena, se detiene sin tocarla.
- Rechaza archivos con rutas absolutas o con `..`, enlaces simbólicos rotos o que salgan
  del tema, hard links, ficheros especiales y entradas que no sean los seis temas.
- Verifica el `.sha256` del tar cuando existe (detecta descargas corruptas; no protege
  frente a quien controle el release).
- Prepara todo junto al destino y mueve los temas con retroceso si algo falla.

### Problemas frecuentes

- **No cambian los iconos tras instalar**: selecciona el tema en los ajustes y reinicia la
  aplicación o la sesión; algunas aplicaciones guardan los iconos en caché.
- **`... was not installed by this script`**: ya hay una carpeta con ese nombre que no es de
  este script. Renómbrala o bórrala tú si quieres sustituirla.
- **`python3 is needed`/versión antigua de Python**: instala Python 3.12+ o usa un release
  con `-a FICHERO`, que no necesita Python.

### Para mantenedores

```bash
make test       # pruebas
make release    # dist/nirvana-icons.tar.xz y .sha256, lo que descarga install.sh
```

Más detalles de construcción, `raster/` y PKGBUILD en [THEME.md](THEME.md).

## Contenido del repositorio

| Directorio | Contenido |
|---|---|
| `icons/` | Arte de Nirvana: `*_image.svg` (vectores y alias relativos). Guarda aquí los iconos nuevos. |
| `raster/` | PNG ya hechos para los nombres que aún no tienen SVG, en los nueve tamaños (`<contexto>/<tamaño>/<nombre>.png`), y los glifos de la barra lateral de Dolphin (`glyphs/`). El constructor solo los copia. |
| `interface-icons/` | Acciones (`actions/`), estados (`status/`) y símbolos (`symbols/`) redondeados, acciones y estados originales de Bloom en SVG, y `layout.json`, que dice qué nombre va en cada directorio del tema. |
| `theme-icons/bloom/` | Iconos originales de aplicaciones, dispositivos, emblemas, tipos de archivo y carpetas/lugares, con todos sus tamaños. |
| `cursor-icons/bloom/` | Cursores Xcursor originales, incluidas sus animaciones y alias. `install.sh` los instala como el tema de cursores `Bloom`. |
| `component-icons/` | Imágenes de componentes Deepin (dock, controles del sistema, OSD, shell y recursos compartidos), separadas por imagen base/extra. Se conservan como referencia: el constructor ya no las lee. |
| `reports/` | Comparación, inventarios, procedencia, variantes, hashes y recuperaciones documentadas. |
| `preview/` | Imágenes de este README. |
| `licenses/` | Avisos originales de los paquetes propietarios disponibles en el ISO. |
| `tools/` | Constructor e instaladores del tema (véase `THEME.md`). |

## Comparación con el ISO

La carpeta inicial tenía 665 nombres frente a los 1.439 DCI de Nirvana: faltaban 774 nombres. De ellos, 771 eran alias del ISO. Otros dos nombres (`uos-activator` y `safebox`) tenían exactamente las mismas imágenes que `deepin-license-activator` y `folder-safe-box`. El único dibujo no representado antes era `notification-lock-screen-failed` (144 × 144).

Se añadieron una imagen original y 773 enlaces relativos. Las 665 imágenes iniciales coinciden byte a byte con el contenido original y no se sobrescribieron. El [informe completo](reports/nirvana-comparison.md) detalla la comparación y las variantes adicionales.

## Origen y extracción

Recursos obtenidos de `deepin-desktop-community-25.2.0-amd64.iso`, imágenes `live/filesystem.squashfs` y `live/filesystem-extra.squashfs`. Se recopilan Nirvana, el fallback Bloom y los recursos independientes de componentes Deepin; no se exportan las otras familias visuales (Flow, Vintage, etc.) ni recursos incrustados únicamente en binarios.

Los iconos de Deepin venían en contenedores DCI, un formato que solo entiende Deepin. Se extrajeron una vez a imágenes sueltas; este repositorio ya no guarda esa extracción ni el extractor. Los nombres que ya tienen SVG usan ese vector sin cambios; los que no, tienen sus PNG ya hechos en `raster/` (el de 512 px es el original; `tools/make_raster.py` regenera los demás tamaños). Los datos no se convierten a SVG de forma automática. Los informes de `reports/` documentan las rutas, sumas SHA-256 y recuperaciones de la extracción original. La última versión que incluía `dci-extracted/` y `tools/extract_dci.py` es el commit `d204d9f9`.

La adaptación automática de color y las animaciones DCI de DTK no existen en este tema XDG estático.

## Autoría y licencias

Los recursos originales pertenecen a Deepin/UnionTech y a sus respectivos autores. Consultar los avisos conservados en `licenses/` e `interface-icons/COPYRIGHT`. No se asigna una licencia única nueva a las distintas colecciones. Procedencia original: [deepin-desktop-theme](https://github.com/linuxdeepin/deepin-desktop-theme) y [deepin-icon-theme](https://github.com/linuxdeepin/deepin-icon-theme).

Los iconos de interfaz (acciones, estados, símbolos, ajustes, dispositivos y emblemas) están dibujados en este repositorio, en `tools/nirvana_*.py`.
Los de Opera GX, Developer y Beta parten del icono de Opera de Deepin (`tools/nirvana_opera.py`). Los logotipos son marcas de sus dueños.

## Tema instalable

Detalles del tema claro/oscuro, el constructor y el PKGBUILD en [THEME.md](THEME.md).
Las comprobaciones están en [VALIDATION.md](VALIDATION.md).
