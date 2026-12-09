from .singly_linked_list import SinglyLinkedList


class QueueFIFO:
    def __init__(self):
        self._queue: SinglyLinkedList = SinglyLinkedList()

    def enqueue(self, value: int) -> None:
        self._queue.add_at_end(value)

    def dequeue(self) -> int | None:
        return self._queue.remove_from_beginning()

    def peek(self) -> int | None:
        if self._queue.head is None:
            return None
        return self._queue.head.value
