#!/bin/bash
# Regenera las 5 versiones del logo Black Rose. Uso: bash generar.sh  (desde esta carpeta)
# Necesita VectorCraft (solo para convertir el texto a curvas).
set -e; cd "$(dirname "$0")"; C=/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli; T=$(mktemp -d)
gen() { python3 blackrose_logo.py "$T/$1.svg" "$2"; "$C" convert "$T/$1.svg" "../$1.svg" --outline-text >/dev/null; echo "listo $1"; }
gen black-rose-logo ""
gen black-rose-emblema "emblema"
gen black-rose-plata "tinta:#D8D8D8:#0B0B0C"
gen black-rose-rosa "tinta:#D88898:#0B0B0C"
gen black-rose-negro "tinta:#0B0B0C:#FFFFFF"
