import unittest

from list_app.lists.circular_doubly_linked_list import CircularDoublyLinkedList

from .list_contract import ListContractTests


class TestCircularDoublyLinkedList(ListContractTests, unittest.TestCase):
    list_class = CircularDoublyLinkedList
