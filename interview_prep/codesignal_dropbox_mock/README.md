# Simulacro completo — martes 15-dic, 11:00 AM (90 minutos)

Un solo proyecto que crece por niveles, como el examen del miércoles.
**Lee solo la sección del nivel en el que estás.** La siguiente se abre cuando
el nivel actual esté en verde completo (tu "submit"). No abras los tests de un
nivel antes de llegar a él.

## Reglas de la corrida
- Reloj: 90 minutos desde que abres el Nivel 1. Sin IA, sin Copilot, sin ayuda.
- Reparto sugerido: Nivel 1 → 15 min, Nivel 2 → 20 min, Nivel 3 → 25 min,
  Nivel 4 → 30 min. Si un nivel te atora, déjalo en verde parcial no: un nivel
  solo cuenta completo. Mejor asegurar el anterior y avanzar.
- Antes de codear cada nivel, lee sus tests completos. Ahí está la especificación real.
- Corre tests tras cada método: `bash run_tests.sh level1` (level2, level3, level4)
  o uno solo: `bash run_single_test.sh "test_overwrite"`.
- `tests/sandbox_test.py` es tuyo, para casos propios. No cuenta.
- Al terminar (o al cumplirse los 90), anota tu tiempo por nivel y commit + push.
  Revisamos errores juntos después, en este chat.

Datos siempre como strings, salvo timestamps y TTL, que son enteros.

---

## Nivel 1 — Operaciones básicas
Implementa en `solution.py` la clase `InMemoryDB`:

- `set(record_id, field, value)` — guarda un campo de un registro (crea el
  registro si no existe; sobrescribe si el campo ya existía).
- `get(record_id, field)` — el valor, o `None` si el registro o el campo no existen.
- `delete(record_id, field)` — `True` si existía y lo borró, `False` si no.
  Al borrar el último campo, el registro deja de existir.
- `exists(record_id)` — `True` si el registro tiene al menos un campo.

Ojo: `"0"` y `""` son valores reales, no ausencia.

## Nivel 2 — Consultas por prefijo
Sobre la misma clase, agrega:

- `scan(record_id, prefix)` — lista de strings `"field(value)"` de los campos
  del registro cuyo nombre empieza con `prefix`, ordenados por nombre de campo.
  Registro inexistente o sin coincidencias: lista vacía. Prefijo vacío: todos.

## Nivel 3 — Tiempo de vida (TTL)
Agrega versiones con reloj. Un campo guardado con TTL vive desde `timestamp`
hasta `timestamp + ttl`, sin incluir ese instante final: en el instante exacto
de expiración ya no existe.

- `set_with_ttl(record_id, field, value, timestamp, ttl)` — como `set`, pero el
  campo expira en `timestamp + ttl`.
- `get_at(record_id, field, timestamp)` — el valor si existe y no ha expirado
  en `timestamp`; si no, `None`. Un campo guardado con `set` normal nunca expira.
- `delete_at(record_id, field, timestamp)` — `True` solo si el campo existía y
  no había expirado en `timestamp`.
- `exists_at(record_id, timestamp)` — `True` si el registro tiene al menos un
  campo vivo en `timestamp`.
- `scan_at(record_id, prefix, timestamp)` — como `scan`, solo campos vivos.

Sobrescribir con `set` quita cualquier TTL anterior; sobrescribir con
`set_with_ttl` pone el TTL nuevo.

## Nivel 4 — Respaldo y restauración
- `backup(timestamp)` — guarda una copia del estado vivo en `timestamp`
  (los campos ya expirados en ese instante no entran) y devuelve cuántos
  registros tienen al menos un campo vivo. Puede haber varios respaldos,
  cada uno identificado por su timestamp. Respaldar dos veces en el mismo
  timestamp reemplaza el respaldo anterior de ese instante.
- `restore(backup_timestamp, current_timestamp)` — reemplaza todo el estado
  actual por el respaldo de `backup_timestamp` y devuelve `True`. Si no hay
  respaldo en ese timestamp, no cambia nada y devuelve `False`.
  Los TTL se conservan como tiempo restante: un campo al que le quedaban
  10 segundos al respaldar, tras restaurar expira 10 segundos después de
  `current_timestamp`. Los campos sin TTL siguen sin expirar.
  Los respaldos mismos sobreviven a una restauración (puedes restaurar el
  mismo respaldo dos veces).
