import unittest

from list_app.lists.doubly_linked_list import DoublyLinkedList

from .list_contract import ListContractTests


class TestDoublyLinkedList(ListContractTests, unittest.TestCase):
    list_class = DoublyLinkedList
