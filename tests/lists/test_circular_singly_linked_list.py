import unittest

from list_app.lists.circular_singly_linked_list import CircularSinglyLinkedList

from .list_contract import ListContractTests


class TestCircularSinglyLinkedList(ListContractTests, unittest.TestCase):
    list_class = CircularSinglyLinkedList
