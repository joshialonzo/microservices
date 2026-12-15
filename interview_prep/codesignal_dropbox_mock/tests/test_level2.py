import unittest
from solution import InMemoryDB

class TestLevel2(unittest.TestCase):
    def setUp(self):
        self.db = InMemoryDB()
        self.db.set("u1", "name", "Josue")
        self.db.set("u1", "city", "Merida")
        self.db.set("u1", "country", "MX")
        self.db.set("u1", "code", "97000")

    def test_scan_prefix_sorted(self):
        self.assertEqual(self.db.scan("u1", "co"),
                         ["code(97000)", "country(MX)"])

    def test_scan_empty_prefix_all(self):
        self.assertEqual(self.db.scan("u1", ""),
                         ["city(Merida)", "code(97000)", "country(MX)", "name(Josue)"])

    def test_scan_no_match(self):
        self.assertEqual(self.db.scan("u1", "zz"), [])

    def test_scan_missing_record(self):
        self.assertEqual(self.db.scan("nope", ""), [])

    def test_scan_after_delete(self):
        self.db.delete("u1", "country")
        self.assertEqual(self.db.scan("u1", "co"), ["code(97000)"])

    def test_scan_full_field_name_as_prefix(self):
        self.assertEqual(self.db.scan("u1", "name"), ["name(Josue)"])
        self.assertEqual(self.db.scan("u1", "names"), [])
