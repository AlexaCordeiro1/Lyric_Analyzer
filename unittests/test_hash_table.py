# Unit tests for hash_table.py

import unittest
from hash_table import HashTable

DEFAULT_CAPACITY = 8
DEFAULT_ALPHA = 0.5

class TestHashTable(unittest.TestCase):

    def test_create(self):
        t = HashTable(8,1)
        self.assertIsNotNone(t)
        self.assertEqual(t.capacity, 8)
        self.assertEqual(t.size, 0)
        self.assertEqual(t.alpha, 1)
        self.assertEqual(t.buckets.count(None), 8)

    def test_djb_hash(self):
         t = HashTable()
         self.assertEqual(t.djb_hash("a"), 177670)
         self.assertEqual(t.djb_hash("love"), t.djb_hash("love"))

    def test_lookup(self):
        t = HashTable()
        t.insert("love", 1)
        t.insert("rain", 2)
        self.assertEqual(t.lookup("love"), 1)
        self.assertEqual(t.lookup("rain"), 2)
        self.assertEqual(t.size, 2)

    def test_locate(self):
        t = HashTable(8, 1)
        expected = t.djb_hash("honeydew") % t.capacity
        t.buckets[expected] = ["honeydew", 100]
        self.assertEqual(t.locate("honeydew"), expected)

    def test_update_existing_key(self):
        t = HashTable()
        t.insert("love", 1)
        t.insert("love", 5)
        self.assertEqual(t.lookup("love"),5)
        self.assertEqual(t.size, 1)
    
    def test_missing_key(self):
        t = HashTable()
        self.assertEqual(t.lookup("nothing"), -1)
    
    def test_resize(self):
        t = HashTable(8, 0.5)
        for i in range(20):
            t.insert("word" + str(i), i)
        self.assertGreater(t.capacity, 8)
        self.assertEqual(t.size, 20)
        for i in range(20):
            self.assertEqual(t.lookup("word"+str(i)), i)

    def test_load_factor_is_under_alpha(self):
        t = HashTable(8, 0.5)
        for i in range(50):
            t.insert("word" + str(i), i)
            self.assertLessEqual(t.size / t.capacity, t.alpha)

    
if __name__ == "__main__":
        unittest.main()