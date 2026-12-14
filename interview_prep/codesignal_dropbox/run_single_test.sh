#!/bin/bash
# Igual que en CodeSignal: bash run_single_test.sh "<test_case_name>"
# Ejemplo: bash run_single_test.sh "test_falsy_string_values"
#          bash run_single_test.sh "test_level1.TestLevel1.test_overwrite"
cd "$(dirname "$0")"
NAME="$1"
if [[ "$NAME" == *.* ]]; then
  python3 -m unittest "tests.${NAME}" -v
else
  # Busca el test por nombre en todos los niveles
  python3 -m unittest discover -s tests -p "test_level*.py" -k "$NAME" -v
fi
