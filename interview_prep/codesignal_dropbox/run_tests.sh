#!/bin/bash
# Equivalente al boton de correr tests: corre el nivel que pidas.
# Uso: bash run_tests.sh          -> corre el nivel 1
#      bash run_tests.sh level2   -> corre el nivel 2 (cuando exista)
cd "$(dirname "$0")"
LEVEL="${1:-level1}"
python3 -m unittest "tests.test_${LEVEL}" -v
