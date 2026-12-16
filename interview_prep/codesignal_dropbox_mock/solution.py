class InMemoryDB:
    """Simulacro martes 15-dic. Implementa nivel por nivel; ver README.md."""

    def __init__(self):
        self._db = dict()

    def set_field(self, record_id, field, value):
        record = self._db.setdefault(record_id, {})
        record[field] = value

    # Nivel 1
    def set(self, record_id, field, value):
        self.set_field(record_id, field, value)
        record = self._db.setdefault(record_id, {})
        if "ttl" in record or "timestamp" in record:
            del record["timestamp"]
            del record["ttl"]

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
        self.set_field(record_id, "timestamp", timestamp)
        self.set_field(record_id, "ttl", ttl)
        self.set_field(record_id, field, value)

    def get_at(self, record_id, field, timestamp):
        record = self._db.get(record_id, {})
        if not record:
            return None

        record_timestamp = record.get("timestamp")
        record_ttl = record.get("ttl")

        if record_timestamp is None or record_ttl is None:
            return record.get(field)

        if timestamp < record_timestamp + record_ttl:
            return record.get(field)
        else:
            return None

    def delete_at(self, record_id, field, timestamp):
        record = self._db.get(record_id, {})
        if record is None:
            return False

        _field = record.get(field)
        if _field is None:
            return False

        record_timestamp = record.get("timestamp")
        record_ttl = record.get("ttl")

        unbounded = record_timestamp is None or record_ttl is None
        if unbounded:
            del record[field]
            return True

        alive = timestamp < record_timestamp + record_ttl
        del record[field]
        if alive:
            return True
        return False

    def exists_at(self, record_id, timestamp):
        record = self._db.get(record_id, {})
        if not record:
            return False

        record_timestamp = record.get("timestamp")
        record_ttl = record.get("ttl")
        if record_timestamp is None or record_ttl is None:
            return True

        alive = timestamp < record_timestamp + record_ttl
        if not alive:
            return False

        return True

    def scan_at(self, record_id, prefix, timestamp):
        raise NotImplementedError

    # Nivel 4
    def backup(self, timestamp):
        raise NotImplementedError

    def restore(self, backup_timestamp, current_timestamp):
        raise NotImplementedError
