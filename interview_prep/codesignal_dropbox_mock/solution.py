class InMemoryDB:
    """Simulacro martes 15-dic. Implementa nivel por nivel; ver README.md."""

    def __init__(self):
        self._db = dict()

    # Nivel 1
    def set(self, record_id, field, value):
        record = self._db.setdefault(record_id, {})
        record[field] = value

    def get(self, record_id, field):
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

    # Nivel 2
    def scan(self, record_id, prefix):
        if not self.exists(record_id):
            return []

        matches = []
        record = self._db.get(record_id)
        for key, value in record.items():
            if prefix in key:
                matches.append(f"{key}({value})")
        matches.sort()
        return matches

    # Nivel 3
    def set_with_ttl(self, record_id, field, value, timestamp, ttl):
        raise NotImplementedError

    def get_at(self, record_id, field, timestamp):
        raise NotImplementedError

    def delete_at(self, record_id, field, timestamp):
        raise NotImplementedError

    def exists_at(self, record_id, timestamp):
        raise NotImplementedError

    def scan_at(self, record_id, prefix, timestamp):
        raise NotImplementedError

    # Nivel 4
    def backup(self, timestamp):
        raise NotImplementedError

    def restore(self, backup_timestamp, current_timestamp):
        raise NotImplementedError
