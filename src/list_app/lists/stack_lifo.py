from .singly_linked_list import SinglyLinkedList


class StackLIFO:
    def __init__(self):
        self._stack: SinglyLinkedList = SinglyLinkedList()

    def push(self, value) -> None:
        self._stack.add_at_beginning(value)

    def pop(self) -> int | None:
        return self._stack.remove_from_beginning()

    def peek(self) -> int | None:
        if self._stack.head is None:
            return None
        return self._stack.head.value
