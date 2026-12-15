import unittest
from solution import InMemoryDB

class TestLevel4(unittest.TestCase):
    def setUp(self):
        self.db = InMemoryDB()

    def test_backup_counts_live_records(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u2", "name", "Lupita")
        self.db.set_with_ttl("u3", "token", "abc", 100, 10)
        self.assertEqual(self.db.backup(105), 3)
        self.assertEqual(self.db.backup(110), 2)

    def test_restore_brings_back_deleted(self):
        self.db.set("u1", "name", "Josue")
        self.db.backup(100)
        self.db.delete("u1", "name")
        self.db.set("u2", "name", "Extra")
        self.assertTrue(self.db.restore(100, 200))
        self.assertEqual(self.db.get("u1", "name"), "Josue")
        self.assertFalse(self.db.exists("u2"))

    def test_restore_missing_backup(self):
        self.db.set("u1", "name", "Josue")
        self.assertFalse(self.db.restore(999, 200))
        self.assertEqual(self.db.get("u1", "name"), "Josue")

    def test_restore_preserves_remaining_ttl(self):
        # Al respaldar en 105 quedan 5 segundos de vida (expiraba en 110).
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.db.backup(105)
        self.assertTrue(self.db.restore(105, 1000))
        self.assertEqual(self.db.get_at("u1", "token", 1004), "abc")
        self.assertIsNone(self.db.get_at("u1", "token", 1005))

    def test_expired_at_backup_not_restored(self):
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.db.set("u1", "name", "Josue")
        self.db.backup(110)
        self.assertTrue(self.db.restore(110, 500))
        self.assertIsNone(self.db.get_at("u1", "token", 500))
        self.assertEqual(self.db.get_at("u1", "name", 500), "Josue")

    def test_backup_is_deep_copy(self):
        self.db.set("u1", "name", "Josue")
        self.db.backup(100)
        self.db.set("u1", "name", "Changed")
        self.db.restore(100, 200)
        self.assertEqual(self.db.get("u1", "name"), "Josue")

    def test_same_backup_twice_and_rebackup(self):
        self.db.set("u1", "name", "Josue")
        self.db.backup(100)
        self.db.delete("u1", "name")
        self.db.restore(100, 200)
        self.db.delete("u1", "name")
        self.assertTrue(self.db.restore(100, 300))
        self.assertEqual(self.db.get("u1", "name"), "Josue")
        # Respaldar de nuevo en el mismo timestamp reemplaza.
        self.db.set("u1", "name", "Nuevo")
        self.db.backup(100)
        self.db.delete("u1", "name")
        self.db.restore(100, 400)
        self.assertEqual(self.db.get("u1", "name"), "Nuevo")
