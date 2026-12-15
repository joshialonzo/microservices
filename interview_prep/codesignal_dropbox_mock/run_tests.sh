#!/bin/bash
# Uso: bash run_tests.sh          -> nivel 1
#      bash run_tests.sh level2   -> nivel 2 (level3, level4)
cd "$(dirname "$0")"
LEVEL="${1:-level1}"
python3 -m unittest "tests.test_${LEVEL}" -v
