#!/bin/bash
# Render + verificación de cada par, en orden. uso: bash lote_render.sh 02 03 ...
cd "$(dirname "$0")"
for i in "$@"; do
  d=../pares/$i
  echo "=== $i $(date +%T)"
  python render.py $d/params.json > $d/render.log 2>&1 || { echo "RENDER_FALLA $i"; tail -3 $d/render.log; continue; }
  python verificar.py $d/params.json 2>&1 | grep -v -i warning > $d/verificacion.log
  grep -E "FALLA|TODO OK|HAY FALLAS|Traceback|Error" $d/verificacion.log | sed "s/^/$i /"
done
echo FIN_LOTE
