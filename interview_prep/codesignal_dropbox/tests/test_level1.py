import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from solution import InMemoryDB


class TestLevel1(unittest.TestCase):
    def setUp(self):
        self.db = InMemoryDB()

    def test_missing_record(self):
        self.assertIsNone(self.db.get("u1", "name"))
        self.assertFalse(self.db.exists("u1"))
        self.assertFalse(self.db.delete("u1", "name"))

    def test_add_and_read(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u1", "city", "Merida")
        self.assertEqual(self.db.get("u1", "name"), "Josue")
        self.assertEqual(self.db.get("u1", "city"), "Merida")
        self.assertTrue(self.db.exists("u1"))

    def test_overwrite(self):
        self.db.set("u1", "city", "Merida")
        self.db.set("u1", "city", "Caucel")
        self.assertEqual(self.db.get("u1", "city"), "Caucel")

    def test_falsy_string_values(self):
        self.db.set("u2", "balance", "0")
        self.db.set("u2", "note", "")
        self.assertEqual(self.db.get("u2", "balance"), "0")
        self.assertEqual(self.db.get("u2", "note"), "")
        self.assertTrue(self.db.exists("u2"))

    def test_delete_one_field_keeps_record(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u1", "city", "Merida")
        self.assertTrue(self.db.delete("u1", "name"))
        self.assertIsNone(self.db.get("u1", "name"))
        self.assertTrue(self.db.exists("u1"))
        self.assertFalse(self.db.delete("u1", "name"))

    def test_delete_last_field_removes_record(self):
        self.db.set("u1", "city", "Merida")
        self.assertTrue(self.db.delete("u1", "city"))
        self.assertFalse(self.db.exists("u1"))

    def test_records_are_independent(self):
        self.db.set("u1", "balance", "100")
        self.db.set("u2", "balance", "0")
        self.assertEqual(self.db.get("u1", "balance"), "100")
        self.assertEqual(self.db.get("u2", "balance"), "0")


if __name__ == "__main__":
    unittest.main()
