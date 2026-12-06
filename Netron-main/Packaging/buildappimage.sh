#!/usr/bin/env bash
# buildappimage.sh — wrap the Netron executable into a portable AppImage.
#
#   ./Packaging/buildappimage.sh                          # -> dist/Netron-x86_64.AppImage
#   ./Packaging/buildappimage.sh path/to/bin out.AppImage
#
# If the executable is missing it is built first with Packaging/buildexe.sh.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
cd "$ROOT"

BIN="${1:-dist/Netron}"
OUT="${2:-dist/Netron-x86_64.AppImage}"

if [ ! -x "$BIN" ]; then
  echo "==> $BIN missing, running Packaging/buildexe.sh"
  "$HERE/buildexe.sh"
fi
[ -x "$BIN" ] || { echo "error: $BIN not found" >&2; exit 1; }

# appimagetool, cached outside the project.
TOOL="$HOME/.cache/netron-appimage-tool/appimagetool.AppImage"
if [ ! -x "$TOOL" ]; then
  mkdir -p "$(dirname "$TOOL")"
  echo "==> Downloading appimagetool"
  curl -fsSL --retry 3 -o "$TOOL" \
    https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage
  chmod +x "$TOOL"
fi

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
APPDIR="$WORK/Netron.AppDir"
mkdir -p "$APPDIR/usr/bin"

install -m755 "$BIN" "$APPDIR/usr/bin/netron"

cat >"$APPDIR/AppRun" <<'EOF'
#!/bin/sh
HERE="${APPDIR:-$(dirname "$(readlink -f "$0")")}"
exec "$HERE/usr/bin/netron" "$@"
EOF
chmod 755 "$APPDIR/AppRun"

cat >"$APPDIR/netron.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Netron
Comment=Open source cyber security tool
Exec=netron
Icon=netron
Terminal=true
Categories=Network;Security;
Keywords=security;network;netron;
StartupNotify=false
EOF

# 256x256 icon: cyan "N" on a dark tile.
command -v magick >/dev/null 2>&1 || {
  echo "error: ImageMagick (magick) is required to generate the icon" >&2
  exit 1
}
FONT="$(fc-match -f '%{file}' 'sans:bold' 2>/dev/null || true)"
magick -size 236x236 xc:'#0b0f17' -fill '#00e5ff' ${FONT:+-font "$FONT"} \
  -pointsize 170 -gravity center -annotate +0+8 'N' \
  -bordercolor '#00e5ff' -border 10 "$APPDIR/netron.png"
ln -s netron.png "$APPDIR/.DirIcon"

mkdir -p "$(dirname "$OUT")"
echo "==> Building $OUT"
ARCH=x86_64 APPIMAGE_EXTRACT_AND_RUN=1 "$TOOL" --no-appstream "$APPDIR" "$OUT"
echo "==> Done: $(cd "$(dirname "$OUT")" && pwd)/$(basename "$OUT")"
