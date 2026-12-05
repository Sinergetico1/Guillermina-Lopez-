#!/bin/bash
cd "$(dirname "$0")"
for i in "$@"; do d=../pares/$i; python verificar.py $d/params.json 2>&1 | grep -v -i warning > $d/verificacion.log; grep -E "FALLA|TODO OK|HAY FALLAS|Traceback" $d/verificacion.log | sed "s/^/$i /"; done; echo FIN_REVERIF
