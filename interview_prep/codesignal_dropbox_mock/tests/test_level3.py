import unittest
from solution import InMemoryDB

class TestLevel3(unittest.TestCase):
    def setUp(self):
        self.db = InMemoryDB()

    def test_get_at_before_expiry(self):
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.assertEqual(self.db.get_at("u1", "token", 100), "abc")
        self.assertEqual(self.db.get_at("u1", "token", 109), "abc")

    def test_exact_expiry_instant_is_gone(self):
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.assertIsNone(self.db.get_at("u1", "token", 110))
        self.assertIsNone(self.db.get_at("u1", "token", 999))

    def test_plain_set_never_expires(self):
        self.db.set("u1", "name", "Josue")
        self.assertEqual(self.db.get_at("u1", "name", 10**9), "Josue")

    def test_exists_at(self):
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.assertTrue(self.db.exists_at("u1", 105))
        self.assertFalse(self.db.exists_at("u1", 110))
        self.assertFalse(self.db.exists_at("nope", 105))

    def test_exists_at_mixed_fields(self):
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.db.set("u1", "name", "Josue")
        self.assertTrue(self.db.exists_at("u1", 500))

    def test_delete_at_live_and_expired(self):
        self.db.set_with_ttl("u1", "a", "1", 100, 10)
        self.db.set_with_ttl("u1", "b", "2", 100, 10)
        self.assertTrue(self.db.delete_at("u1", "a", 105))
        self.assertFalse(self.db.delete_at("u1", "b", 110))
        self.assertFalse(self.db.delete_at("u1", "missing", 105))

    def test_scan_at_only_live(self):
        self.db.set_with_ttl("u1", "code", "97000", 100, 10)
        self.db.set("u1", "country", "MX")
        self.db.set("u1", "city", "Merida")
        self.assertEqual(self.db.scan_at("u1", "co", 105),
                         ["code(97000)", "country(MX)"])
        self.assertEqual(self.db.scan_at("u1", "co", 110), ["country(MX)"])

    def test_plain_set_clears_ttl(self):
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.db.set("u1", "token", "xyz")
        self.assertEqual(self.db.get_at("u1", "token", 500), "xyz")

    def test_new_ttl_replaces_expiry(self):
        self.db.set_with_ttl("u1", "token", "abc", 100, 10)
        self.db.set_with_ttl("u1", "token", "xyz", 105, 10)
        self.assertEqual(self.db.get_at("u1", "token", 112), "xyz")
        self.assertIsNone(self.db.get_at("u1", "token", 115))
