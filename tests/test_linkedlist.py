import unittest
from data_structures.linkedlist import LinkedList

class TestLinkedList(unittest.TestCase):
    def test_operations(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        self.assertTrue(ll.find(2))
        ll.delete(1)
        self.assertFalse(ll.find(1))
