# nirvana-icons

Iconos originales de Deepin/Nirvana, imágenes extraídas de DCI y recreaciones SVG.

| Directorio | Contenido |
|---|---|
| `icons/` | 1.439 nombres Nirvana en WebP: 666 imágenes físicas y 773 alias relativos. Las 665 imágenes iniciales se conservan sin cambios. |
| `svg/` | Recreaciones vectoriales realizadas a partir de las imágenes de referencia. |
| `dci-extracted/nirvana/` | Contenido original de los DCI Nirvana, incluidos tamaños, estados, escalas y capas. |
| `dci-extracted/bloom/` | Contenido DCI de Bloom, el tema que hereda Nirvana. |
| `interface-icons/` | Acciones y estados originales de Bloom en SVG, con sus alias y atribución. |
| `theme-icons/bloom/` | Iconos originales de aplicaciones, dispositivos, emblemas, tipos de archivo y carpetas/lugares, con todos sus tamaños. |
| `cursor-icons/bloom/` | Cursores Xcursor originales, incluidas sus animaciones y alias. |
| `component-icons/` | Imágenes extraídas de DCI del dock, controles del sistema, OSD, shell y recursos compartidos, separadas por imagen base/extra. |
| `reports/` | Comparación, inventarios, procedencia, variantes, hashes y recuperaciones documentadas. |
| `licenses/` | Avisos originales de los paquetes propietarios disponibles en el ISO. |
| `tools/extract_dci.py` | Extractor DCI v1 reutilizable, sin dependencia de DTK. |

## Comparación con el ISO

La carpeta inicial tenía 665 nombres frente a los 1.439 DCI de Nirvana: faltaban 774 nombres. De ellos, 771 eran alias del ISO. Otros dos nombres (`uos-activator` y `safebox`) tenían exactamente las mismas imágenes que `deepin-license-activator` y `folder-safe-box`. El único dibujo no representado antes era `notification-lock-screen-failed` (144 × 144).

Se añadieron una imagen original y 773 enlaces relativos. Las 665 imágenes iniciales coinciden byte a byte con el contenido original y no se sobrescribieron. El [informe completo](reports/nirvana-comparison.md) detalla la comparación y las variantes adicionales.

## Origen y extracción

Recursos obtenidos de `deepin-desktop-community-25.2.0-amd64.iso`, imágenes `live/filesystem.squashfs` y `live/filesystem-extra.squashfs`. Se recopilan Nirvana, el fallback Bloom y los recursos independientes de componentes Deepin; no se exportan las otras familias visuales (Flow, Vintage, etc.) ni recursos incrustados únicamente en binarios.

Los DCI se desempaquetan preservando los bytes de sus imágenes y su estructura por tamaño/estado/escala/capa. Sus enlaces internos son relativos y locales al repositorio. Los contenedores idénticos comparten una extracción mediante enlaces. Los datos DCI no se convierten a SVG. Las máscaras `.alpha8` conservan sus datos originales y, cuando corresponde, incluyen vistas PNG auxiliares claras/oscuras en `component-icons/_alpha-previews/`.

```bash
python3 tools/extract_dci.py entrada.dci directorio-de-salida
```

El extractor no sobrescribe destinos. `--recover` requiere Pillow y permite recuperar bloques WebP íntegros de contenedores con metadatos dañados. Las recuperaciones aplicadas y las correcciones de alias incompletos del ISO se documentan en `reports/`.

El código y los recursos aquí presentes no instalan ni activan un tema. La adaptación automática de color, la composición de capas y las animaciones DCI dependen de la integración con la aplicación o el renderizador.

## Autoría y licencias

Los recursos originales pertenecen a Deepin/UnionTech y a sus respectivos autores. Consultar los avisos conservados en `licenses/` e `interface-icons/COPYRIGHT`. No se asigna una licencia única nueva a las distintas colecciones. Procedencia original: [deepin-desktop-theme](https://github.com/linuxdeepin/deepin-desktop-theme) y [deepin-icon-theme](https://github.com/linuxdeepin/deepin-icon-theme).

## Tema instalable

El [tema Nirvana claro/oscuro](THEME.md) combina las imágenes originales y
los recursos de interfaz en un paquete XDG compatible con GTK, Qt y Quickshell.
Incluye constructor, instalador de usuario y PKGBUILD. Los resultados locales
se guardan en `dist/`; las recreaciones `svg/` quedan excluidas y sin cambios.
Las comprobaciones están en [VALIDATION.md](VALIDATION.md).
