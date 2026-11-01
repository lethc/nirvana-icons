# Iconos de interfaz de Deepin

Colección original de acciones y estados de Bloom, usada como herencia por Nirvana.
Procedencia: `deepin-desktop-community-25.2.0-amd64.iso`, `live/filesystem.squashfs`.
Paquete de origen: `deepin-icon-theme` (2026.02.27).

## Contenido

- `bloom/actions/{16,22,24,64}/`: copiar, cortar, pegar, renombrar, propiedades, navegación y demás acciones.
- `bloom/status/`: indicadores de estado, notificaciones y variantes simbólicas/claras/oscuras presentes en el original.
- `metadata/`: índices originales, inventario y procedencia de los cuatro destinos recuperados.

Se conserva la colección completa de estas dos categorías: algunos iconos de estado tienen color. Los SVG son originales, sin vectorización ni cambios de color. Los nombres alternativos mantienen sus enlaces simbólicos relativos; todos resuelven dentro de esta carpeta. Hay 2.538 entradas `.svg` y un alias original sin extensión (`wireless-symbolic-dark`).

El ISO incluye cuatro alias `draw-triangle*.svg` con destinos ausentes. Se han completado `status/20/arrow-{up,down,left,right}.svg` con las copias originales de Bloom Classic incluidas en el mismo ISO. Sus rutas exactas se documentan en `metadata/recovered-targets.json`.

Esta carpeta es una colección de recursos; los índices completos del tema están en `metadata/` como referencia. No instala ni activa un tema. El cambio de color claro/oscuro depende del renderizador y de la integración GTK/Qt/Quickshell que utilice los iconos.

## Autoría y licencia

Copyright 2015–2022 Deepin Technology Co., Ltd.
Origen: https://github.com/linuxdeepin/deepin-icon-theme

Licencia GPL-3.0-or-later, según el archivo `copyright` del paquete del ISO. Se incluyen `COPYRIGHT` y el texto de la licencia en `LICENSE-GPL-3.0.txt`.
