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
        field = self.get(record_id, field)
        if field is None:
            return False
        del self._store[record_id][field]
        return True

    def exists(self, record_id):
        # True si tiene al menos un campo
        return record_id in self._store and bool(self._store[record_id])
