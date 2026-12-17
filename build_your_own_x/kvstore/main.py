class KVStore:
    def __init__(self):
        self._store = {}

    def set(self, record_id, field, value):
        self._store.setdefault(record_id, {})[field] = value

    def get(self, record_id, field):
        # valor o None
        return self._store.get(record_id, {}).get(field)

    def delete(self, record_id, field):
        # True si existía, False si no
        record = self._store.get(record_id)
        if record is None or field not in record:
            return False
        del record[field]
        return True

    def exists(self, record_id):
        # True si tiene al menos un campo
        return record_id in self._store and bool(self._store[record_id])
