# Ambiente local tipo CodeSignal

Replica en tu Mac el entorno de practica de CodeSignal: un solo proyecto que
crece por niveles, tests visibles que no se editan, un archivo sandbox para
tus casos, y los mismos comandos para correr todo o un solo test.

## Requisitos
- macOS con Python 3.10 o superior (`python3 --version`). Sin librerias
  externas: solo la libreria estandar (unittest). No hace falta venv.

## Instalacion (una sola vez)
Esta practica vive en el directorio fijado por Josue el 14-dic-2026:

`/Users/josue-alonzo-chavarria/Development/learning/microservices/interview_prep/dropbox_codesignal`

1. Descomprime `dropbox-codesignal-interview-prep.zip` dentro de
   `/Users/josue-alonzo-chavarria/Development/learning/microservices/interview_prep`.
   Queda creada la carpeta `dropbox_codesignal/`.
2. Abre Terminal y entra:
   `cd /Users/josue-alonzo-chavarria/Development/learning/microservices/interview_prep/dropbox_codesignal`

## Uso, igual que en la plataforma
- **Correr los tests del nivel actual:** `bash run_tests.sh`
  (otro nivel: `bash run_tests.sh level2`)
- **Correr un solo test:** `bash run_single_test.sh "test_overwrite"`
- **Modo Terminal vs Structured:** `-v` ya viene puesto (reporte por test,
  como Structured). Tus `print()` salen en la terminal, como en In Terminal.
- **Tu codigo:** solo editas `solution.py`. Los `tests/test_levelN.py` no se
  tocan, igual que en CodeSignal.
- **Tus casos propios:** van en `tests/sandbox_test.py`, editable. Corre con
  los demas si lo incluyes: `python3 -m unittest tests.sandbox_test -v`.

## Reglas de desbloqueo (autoimpuestas, como el examen real)
1. No abras el archivo de tests del nivel siguiente hasta tener el nivel
   actual completo en verde.
2. "Submit" en local = correr el nivel completo y ver todos los tests en OK
   antes de avanzar. Anota tu tiempo por nivel.
3. Nivel atorado mas de 25 minutos: anota donde te trabaste y avanza.
4. Nada de reset: si quieres empezar de cero, copia la carpeta con otro
   nombre. En el examen el boton de reset borra todo tu codigo.

## Agregar un nivel nuevo
Crea `tests/test_level2.py` (y asi sucesivamente) importando la misma
`solution.py`. La solucion crece por capas sobre el mismo archivo, sin
reescribir los niveles anteriores: esa es la habilidad que mide el examen.
