import unittest

from list_app.lists.queue_fifo import QueueFIFO


class TestQueueFIFO(unittest.TestCase):
    def setUp(self) -> None:
        self.queue = QueueFIFO()

    def test_new_queue_is_empty(self) -> None:
        self.assertIsNone(self.queue.peek())
        self.assertIsNone(self.queue.dequeue())

    def test_queue_is_fifo(self) -> None:
        for value in (3, 4, 7):
            self.queue.enqueue(value)

        self.assertEqual(self.queue.peek(), 3)
        self.assertEqual(self.queue.dequeue(), 3)
        self.assertEqual(self.queue.dequeue(), 4)
        self.assertEqual(self.queue.dequeue(), 7)
        self.assertIsNone(self.queue.dequeue())

    def test_peek_does_not_remove(self) -> None:
        self.queue.enqueue(3)
        self.queue.enqueue(4)

        self.assertEqual(self.queue.peek(), 3)
        self.assertEqual(self.queue.peek(), 3)
        self.assertEqual(self.queue.dequeue(), 3)
        self.assertEqual(self.queue.peek(), 4)

    def test_reuse_after_becoming_empty(self) -> None:
        self.queue.enqueue(3)
        self.assertEqual(self.queue.dequeue(), 3)

        self.queue.enqueue(5)
        self.assertEqual(self.queue.peek(), 5)
        self.assertEqual(self.queue.dequeue(), 5)
        self.assertIsNone(self.queue.dequeue())
