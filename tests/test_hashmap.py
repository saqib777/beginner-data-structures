import unittest
from data_structures.hashmap import HashMap

class TestHashMap(unittest.TestCase):
    def test_operations(self):
        hm = HashMap()
        hm.set("a", 1)
        self.assertEqual(hm.get("a"), 1)
        hm.delete("a")
        self.assertIsNone(hm.get("a"))
