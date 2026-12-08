#!/usr/bin/env bash
# Install the Nirvana icon themes, like the installers of other icon themes.
#
#   ./install.sh                  install every theme (and the Bloom cursors) into
#                                 ~/.local/share/icons
#   ./install.sh -t dark          only the dark variant (and the themes it needs)
#   ./install.sh -d /usr/share/icons   system-wide (run it with sudo)
#   ./install.sh -r               uninstall
#
# From a checkout it builds the themes with tools/install_theme.py (Python 3.12+,
# no other dependency). Outside a checkout, for example when this file was
# downloaded alone, it fetches the prebuilt release archive instead, so the only
# requirements are bash, tar and curl or wget.
set -euo pipefail

NAME=nirvana-icons
RELEASE_URL=${NIRVANA_ICONS_URL:-https://github.com/lethc/nirvana-icons/releases/latest/download}
HERE=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)

DEST=${XDG_DATA_HOME:-$HOME/.local/share}/icons
VARIANT=all
REMOVE=0
ARCHIVE=
STAGE=

usage() {
  cat <<USAGE
Usage: install.sh [options]

  -d, --dest DIR       icons directory (default: $DEST)
  -t, --theme NAME     light, dark or all (default: all)
  -r, --remove         uninstall instead of installing
  -a, --archive FILE   install this release archive (FILE.sha256 is checked
                       when it exists) instead of building or downloading
  -u, --url URL        directory that holds $NAME.tar.xz (default: GitHub
                       releases of lethc/nirvana-icons; env NIRVANA_ICONS_URL)
  -h, --help           show this help

light and dark each install Nirvana, Nirvana-Fallback and Nirvana-Interface
too, because they build on them, and Bloom, the original Deepin cursors (a
cursor theme: pick it in your cursor settings). Only themes this script
installed are ever replaced or removed; a folder with the same name that it did
not create is left alone and the script stops.
USAGE
}

die() { printf 'install.sh: %s\n' "$*" >&2; exit 1; }
say() { printf '%s\n' "$*"; }

while (($#)); do
  case $1 in
    -d|--dest)    (($# > 1)) || die "$1 needs a value"; DEST=$2; shift 2 ;;
    -t|--theme)   (($# > 1)) || die "$1 needs a value"; VARIANT=$2; shift 2 ;;
    -a|--archive) (($# > 1)) || die "$1 needs a value"; ARCHIVE=$2; shift 2 ;;
    -u|--url)     (($# > 1)) || die "$1 needs a value"; RELEASE_URL=$2; shift 2 ;;
    -r|--remove)  REMOVE=1; shift ;;
    -h|--help)    usage; exit 0 ;;
    --)           shift; break ;;
    *)            usage >&2; die "unknown option: $1" ;;
  esac
done

case $VARIANT in
  light) THEMES=(Nirvana Nirvana-Fallback Nirvana-Interface Nirvana-Light Bloom); REMOVABLE=(Nirvana-Light) ;;
  dark)  THEMES=(Nirvana Nirvana-Fallback Nirvana-Interface Nirvana-Dark Bloom);  REMOVABLE=(Nirvana-Dark) ;;
  all)   THEMES=(Nirvana Nirvana-Fallback Nirvana-Interface Nirvana-Light Nirvana-Dark Bloom)
         REMOVABLE=("${THEMES[@]}") ;;
  *)     die "unknown theme '$VARIANT' (use light, dark or all)" ;;
esac
ALL_THEMES=(Nirvana Nirvana-Fallback Nirvana-Interface Nirvana-Light Nirvana-Dark Bloom)

cleanup() { [[ -n $STAGE && -d $STAGE ]] && rm -rf -- "$STAGE"; return 0; }
trap cleanup EXIT

refresh_cache() {
  command -v gtk-update-icon-cache >/dev/null 2>&1 || return 0
  local theme
  for theme in "$@"; do
    [[ $theme == Bloom ]] && continue # cursors only: no icon directories to cache
    gtk-update-icon-cache -f -t "$DEST/$theme" >/dev/null 2>&1 \
      || say "warning: gtk-update-icon-cache failed for $theme"
  done
}

managed() { [[ -f $DEST/$1/.nirvana-package ]]; }

remove_themes() {
  local theme removed=0
  for theme in "${REMOVABLE[@]}"; do
    [[ -e $DEST/$theme || -L $DEST/$theme ]] || continue
    managed "$theme" || die "$DEST/$theme was not installed by this script; not removing it"
  done
  for theme in "${REMOVABLE[@]}"; do
    [[ -e $DEST/$theme ]] || continue
    rm -rf -- "${DEST:?}/$theme"
    say "Removed $DEST/$theme"
    removed=1
  done
  ((removed)) || say "Nothing to remove in $DEST"
}

fetch() { # URL FILE
  if command -v curl >/dev/null 2>&1; then
    curl --fail --location --silent --show-error --output "$2" -- "$1"
  elif command -v wget >/dev/null 2>&1; then
    wget --quiet --output-document="$2" -- "$1"
  else
    die "curl or wget is needed to download $NAME"
  fi
}

verify_checksum() { # ARCHIVE
  local sum=$1.sha256 expected actual
  [[ -f $sum ]] || return 0
  read -r expected _ <"$sum"
  actual=$(sha256sum -- "$1"); actual=${actual%% *}
  [[ $actual == "$expected" ]] || die "checksum mismatch for $1"
}

# Refuse anything that could write outside the staging directory or is not a
# plain file, directory or symlink.
check_listing() { # ARCHIVE
  local entry top allowed
  while IFS= read -r entry; do
    [[ $entry == /* || $entry == ../* || $entry == */../* || $entry == */.. || $entry == .. ]] \
      && die "unsafe path in archive: $entry"
    top=${entry#./}; top=${top%%/*}; allowed=0
    for t in "${ALL_THEMES[@]}"; do [[ $top == "$t" ]] && allowed=1; done
    ((allowed)) || die "unexpected entry in archive: $entry"
  done < <(tar -tf "$1")
  if tar -tvf "$1" | cut -c1 | grep -qv '[-dl]'; then
    die "the archive holds special files or hard links"
  fi
}

check_tree() { # DIR
  local root real
  root=$(cd -- "$1" && pwd -P)
  if [[ -n $(find "$1" -xtype l -print -quit) ]]; then
    die "the archive holds a broken symlink: $(find "$1" -xtype l -print -quit)"
  fi
  while IFS= read -r real; do
    [[ $real == "$root"/* ]] || die "a symlink in the archive leaves it: $real"
  done < <(find "$1" -type l -print0 | xargs -0 -r readlink -f --)
  local theme
  for theme in "${THEMES[@]}"; do
    [[ -f $1/$theme/index.theme ]] || die "the archive lacks $theme"
    [[ -f $1/$theme/.nirvana-package ]] || die "$theme is not marked as a Nirvana package"
  done
}

obtain_archive() { # prints the archive path
  if [[ -n $ARCHIVE ]]; then
    [[ -f $ARCHIVE ]] || die "no such archive: $ARCHIVE"
    printf '%s\n' "$ARCHIVE"
  elif [[ -f $HERE/tools/install_theme.py ]]; then
    command -v python3 >/dev/null 2>&1 || die "python3 is needed to build from a checkout"
    say "Building the themes from $HERE ..." >&2
    python3 "$HERE/tools/install_theme.py" --source "$HERE" --pack "$STAGE/$NAME.tar" >&2
    printf '%s\n' "$STAGE/$NAME.tar"
  else
    say "Downloading $RELEASE_URL/$NAME.tar.xz ..." >&2
    fetch "$RELEASE_URL/$NAME.tar.xz" "$STAGE/$NAME.tar.xz"
    fetch "$RELEASE_URL/$NAME.tar.xz.sha256" "$STAGE/$NAME.tar.xz.sha256" \
      || say "warning: no checksum published next to the archive" >&2
    printf '%s\n' "$STAGE/$NAME.tar.xz"
  fi
}

install_themes() {
  local archive theme
  mkdir -p -- "$DEST"
  STAGE=$(mktemp -d "$DEST/.nirvana-install-XXXXXX")
  archive=$(obtain_archive)
  verify_checksum "$archive"
  check_listing "$archive"
  mkdir -- "$STAGE/new"
  tar -xf "$archive" -C "$STAGE/new" --no-same-owner --no-same-permissions
  chmod -R u+rwX,go+rX,go-w -- "$STAGE/new"
  check_tree "$STAGE/new"
  for theme in "${THEMES[@]}"; do
    if [[ -e $DEST/$theme || -L $DEST/$theme ]]; then
      managed "$theme" || die "$DEST/$theme exists and was not installed by this script; refusing to replace it"
    fi
  done
  local done_list=()
  swap() {
    for theme in "${THEMES[@]}"; do
      if [[ -e $DEST/$theme ]]; then mv -- "$DEST/$theme" "$STAGE/old-$theme"; fi
      done_list+=("$theme")
      mv -- "$STAGE/new/$theme" "$DEST/$theme"
    done
  }
  if ! swap; then
    for theme in "${done_list[@]}"; do
      rm -rf -- "${DEST:?}/$theme"
      if [[ -e $STAGE/old-$theme ]]; then mv -- "$STAGE/old-$theme" "$DEST/$theme"; fi
    done
    die "could not install; the previous themes were put back"
  fi
  refresh_cache "${THEMES[@]}"
  say "Installed ${THEMES[*]} in $DEST"
  say "Pick it in your desktop's icon settings, e.g. Nirvana-Light or Nirvana-Dark."
  say "Bloom holds the original Deepin cursors: pick it in your cursor settings."
}

if ((REMOVE)); then
  remove_themes
else
  install_themes
fi
