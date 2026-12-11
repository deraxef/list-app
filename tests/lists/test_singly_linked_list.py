import unittest

from list_app.lists.singly_linked_list import SinglyLinkedList

from .list_contract import ListContractTests


class TestSinglyLinkedList(ListContractTests, unittest.TestCase):
    list_class = SinglyLinkedList
