"""Tests Nivel 1 — KVStore: set, get, delete, exists.

Corre con pytest o con unittest (ver instrucciones en el chat).
El test que caza el bug de delete es test_delete_does_not_confuse_field_and_value.
"""

import unittest

from main import KVStore


class TestSetGet(unittest.TestCase):
    def setUp(self):
        self.db = KVStore()

    def test_set_and_get(self):
        self.db.set("u1", "name", "Josue")
        self.assertEqual(self.db.get("u1", "name"), "Josue")

    def test_get_missing_record_returns_none(self):
        self.assertIsNone(self.db.get("u9", "name"))

    def test_get_missing_field_returns_none(self):
        self.db.set("u1", "name", "Josue")
        self.assertIsNone(self.db.get("u1", "email"))

    def test_set_overwrites_value(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u1", "name", "Alonzo")
        self.assertEqual(self.db.get("u1", "name"), "Alonzo")

    def test_records_are_independent(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u2", "name", "Lupita")
        self.assertEqual(self.db.get("u1", "name"), "Josue")
        self.assertEqual(self.db.get("u2", "name"), "Lupita")

    def test_multiple_fields_one_record(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u1", "city", "Merida")
        self.assertEqual(self.db.get("u1", "name"), "Josue")
        self.assertEqual(self.db.get("u1", "city"), "Merida")


class TestDelete(unittest.TestCase):
    def setUp(self):
        self.db = KVStore()

    def test_delete_existing_returns_true_and_removes(self):
        self.db.set("u1", "name", "Josue")
        self.assertTrue(self.db.delete("u1", "name"))
        self.assertIsNone(self.db.get("u1", "name"))

    def test_delete_missing_field_returns_false(self):
        self.db.set("u1", "name", "Josue")
        self.assertFalse(self.db.delete("u1", "email"))

    def test_delete_missing_record_returns_false(self):
        self.assertFalse(self.db.delete("u9", "name"))

    def test_delete_twice_second_returns_false(self):
        self.db.set("u1", "name", "Josue")
        self.assertTrue(self.db.delete("u1", "name"))
        self.assertFalse(self.db.delete("u1", "name"))

    def test_delete_does_not_confuse_field_and_value(self):
        # El valor de "a" es "b", y tambien existe un campo llamado "b".
        # delete("u1", "a") debe borrar el campo "a", NO el campo "b".
        self.db.set("u1", "a", "b")
        self.db.set("u1", "b", "x")
        self.assertTrue(self.db.delete("u1", "a"))
        self.assertIsNone(self.db.get("u1", "a"))
        self.assertEqual(self.db.get("u1", "b"), "x")

    def test_delete_leaves_other_fields_intact(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u1", "city", "Merida")
        self.db.delete("u1", "name")
        self.assertEqual(self.db.get("u1", "city"), "Merida")


class TestExists(unittest.TestCase):
    def setUp(self):
        self.db = KVStore()

    def test_exists_after_set(self):
        self.db.set("u1", "name", "Josue")
        self.assertTrue(self.db.exists("u1"))

    def test_exists_missing_record(self):
        self.assertFalse(self.db.exists("u9"))

    def test_exists_false_after_deleting_all_fields(self):
        self.db.set("u1", "name", "Josue")
        self.db.delete("u1", "name")
        self.assertFalse(self.db.exists("u1"))

    def test_exists_true_with_one_field_left(self):
        self.db.set("u1", "name", "Josue")
        self.db.set("u1", "city", "Merida")
        self.db.delete("u1", "name")
        self.assertTrue(self.db.exists("u1"))


if __name__ == "__main__":
    unittest.main()
