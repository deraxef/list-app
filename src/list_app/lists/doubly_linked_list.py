from .singly_linked_list import SinglyLinkedList


class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value: int) -> None:
        old_head_node = self.head
        super().add_at_beginning(value)
        if old_head_node is not None:
            old_head_node.previous_node = self.head

    def add_at_end(self, value: int) -> None:
        old_tail_node = self.tail
        super().add_at_end(value)
        if old_tail_node is not None:
            self.tail.previous_node = old_tail_node

    def remove_from_beginning(self) -> int | None:
        old_head_node = self.head
        removed: int | None = super().remove_from_beginning()

        if removed is None:
            return None
        if old_head_node.next_node is None:
            return removed

        old_head_node.next_node.previous_node = None
        return removed

    def remove_from_end(self) -> int | None:
        old_node = self.tail
        removed: int | None = super().remove_from_end()

        if removed is None:
            return None

        old_node.previous_node = None
        return removed

    def remove_value(self, value: int) -> int | None:
        old_node = super().find(value)

        if old_node is None:
            return None

        next_node = old_node.next_node
        prev_node = old_node.previous_node

        old_node.next_node, old_node.previous_node = None, None

        if next_node is None: # Is tail
            if prev_node is None:
                self.tail = None
                self._size -= 1
                return value
            prev_node.next_node = None
            self.tail = old_node
            self._size -= 1
            return value
        elif prev_node is None: # Is head
            next_node.previous_node = None
            self.head = next_node
            self._size -= 1
            return value

        prev_node.next_node = next_node
        next_node.previous_node = prev_node
        self._size -= 1
        return value


