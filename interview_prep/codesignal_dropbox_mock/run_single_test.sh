#!/bin/bash
# Uso: bash run_single_test.sh "test_overwrite"
cd "$(dirname "$0")"
NAME="$1"
if [[ "$NAME" == *.* ]]; then
  python3 -m unittest "tests.${NAME}" -v
else
  python3 -m unittest discover -s tests -p "test_level*.py" -k "$NAME" -v
fi
