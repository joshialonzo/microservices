"""Archivo sandbox EDITABLE: escribe aqui tus casos propios.

Corre junto con los demas tests pero, como en CodeSignal, es solo para ti.
Los tests oficiales de cada nivel (test_levelN.py) NO se editan.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from solution import InMemoryDB


class TestSandbox(unittest.TestCase):
    def test_my_own_case(self):
        db = InMemoryDB()
        # Escribe tu caso aqui.
        pass


if __name__ == "__main__":
    unittest.main()
