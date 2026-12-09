from .doubly_linked_list import DoublyLinkedList

class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value: int) -> None:
        super().add_at_beginning(value)
        self.head.previous_node = self.tail
        self.tail.next_node = self.head

    def add_at_end(self, value: int) -> None:
        super().add_at_end(value)
        self.head.previous_node = self.tail
        self.tail.next_node = self.head

    def remove_from_beginning(self) -> int | None:
        removed = super().remove_from_beginning()
        if removed is None:
            return None

        if self.count_elements() == 0:
            return removed

        self.head.previous_node = self.tail
        self.tail.next_node = self.head
        return removed

    def remove_from_end(self) -> int | None:
        removed = super().remove_from_end()
        if removed is None:
            return None

        if self.count_elements() == 0:
            return removed

        self.head.previous_node = self.tail
        self.tail.next_node = self.head
        return removed

    def remove_value(self, value: int) -> int | None:
        removed = super().remove_value(value)
        if removed is None:
            return None

        if self.head.previous_node is None:
            self.head = self.tail.next_node
        elif self.tail.next_node is None:
            self.tail = self.head.previous_node

        return removed


