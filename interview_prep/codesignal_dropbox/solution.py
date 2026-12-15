"""Tu solucion. Implementa los metodos; no cambies las firmas."""


# This DB is a dictionary where key is the primary key and value is the actual row
class InMemoryDB:
    def __init__(self):
        self._db = dict()

    def set(self, record_id, field, value):
        """Guarda un campo de un registro. Sobrescribe si ya existia."""
        record = self._db.setdefault(record_id, {})
        record[field] = value

    def get(self, record_id, field):
        """Devuelve el valor, o None si el registro o el campo no existen."""
        return self._db.get(record_id, {}).get(field)

    def delete(self, record_id, field):
        """True si existia y lo borro, False si no existia."""
        record = self.get(record_id, field)
        if record is None:
            return False

        del self._db.get(record_id, {})[field]
        return True

    def exists(self, record_id):
        """True solo si el registro tiene al menos un campo."""
        return bool(self._db.get(record_id, {}))
