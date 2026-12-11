import unittest

from list_app.lists.stack_lifo import StackLIFO


class TestStackLIFO(unittest.TestCase):
    def setUp(self) -> None:
        self.stack = StackLIFO()

    def test_new_stack_is_empty(self) -> None:
        self.assertIsNone(self.stack.pop())

    def test_stack_is_lifo(self) -> None:
        for value in (3, 4, 7):
            self.stack.push(value)

        self.assertEqual(self.stack.pop(), 7)
        self.assertEqual(self.stack.pop(), 4)
        self.assertEqual(self.stack.pop(), 3)
        self.assertIsNone(self.stack.pop())

    def test_reuse_after_becoming_empty(self) -> None:
        self.stack.push(3)
        self.assertEqual(self.stack.pop(), 3)

        self.stack.push(5)
        self.assertEqual(self.stack.pop(), 5)
        self.assertIsNone(self.stack.pop())
