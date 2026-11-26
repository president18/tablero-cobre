#!/usr/bin/env bash
# Actualiza el resumen del Tablero del Cobre publicado (index.html cifrado).
# Uso: TABLERO_PWD=... tools/actualizar.sh ruta/resumen.json
#      TABLERO_PWD=... tools/actualizar.sh --pagina ruta/pagina-sin-cifrar.html   (publicar una versión nueva completa)
set -euo pipefail
cd "$(dirname "$0")/.."
: "${TABLERO_PWD:?Falta TABLERO_PWD}"
SALT=20dfba9d70fbf490d1f0947b6625fefb   # fijo: si cambia, todos pierden "Recordarme"
SC="npx -y staticrypt@3.5.4"
TMP=$(mktemp -d)
if [ "${1:-}" = "--pagina" ]; then
  cp "$2" "$TMP/index.html"
else
  JSON="$1"
  cp index.html "$TMP/enc.html"
  (cd "$TMP" && $SC enc.html -p "$TABLERO_PWD" -s "$SALT" --decrypt -d dec >/dev/null)
  mv "$TMP/dec/enc.html" "$TMP/index.html"
  python3 tools/reemplazar_resumen.py "$TMP/index.html" "$JSON"
fi
grep -q 'id="resumen"' "$TMP/index.html" || { echo "La página no tiene el bloque de resumen"; exit 1; }
(cd "$TMP" && $SC index.html -p "$TABLERO_PWD" -s "$SALT" --short -d out --remember 30 \
  --template-title "Tablero del Cobre · Procables" --template-instructions "Escribe la contraseña para ver el tablero." \
  --template-button "Entrar" --template-placeholder "Contraseña" --template-remember "Recordarme en este equipo" \
  --template-error "Contraseña incorrecta" --template-color-primary "#b4602f" --template-color-secondary "#0b0e14" >/dev/null)
# comprobación: se puede descifrar y sigue igual
(cd "$TMP" && mkdir chk && cp out/index.html chk/e.html && cd chk && $SC e.html -p "$TABLERO_PWD" -s "$SALT" --decrypt -d d >/dev/null && cmp -s d/e.html ../index.html) \
  || { echo "Falló la comprobación de cifrado; no se publicó nada"; exit 1; }
cp "$TMP/out/index.html" index.html
rm -rf "$TMP"
echo "index.html listo para commit"
