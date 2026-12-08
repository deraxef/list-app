from .node import Node

# Add:    |[3]|[2]|[1]|[0]|
# Head -> |   |   |   | 4 |<- Tail
# Head -> |   |   | 7 | 4 |<- Tail (at_beginning)
# Head -> |   | 7 | 4 | 3 |<- Tail (at_end)
#
# Remove: |[3]|[2]|[1]|[0]|
# Head -> | 9 | 7 | 4 | 3 |<- Tail
# Head -> |   | 7 | 4 | 3 |<- Tail (at_beginning)
# Head -> |   |   | 7 | 4 |<- Tail (at_end)


class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size: int = 0

    def add_at_beginning(self, value: int) -> None:
        new_node = Node(value=value, next_node=self.head)

        if self.tail is None:
            self.tail = new_node

        self._size += 1
        self.head = new_node

    def add_at_end(self, value: int) -> None:
        new_node = Node(value=value)

        if self.head is None:
            self.head = new_node
        else:
            self.tail.next_node = new_node

        self._size += 1
        self.tail = new_node


    def remove_from_beginning(self) -> int | None:
        if self.head is None:
            return None
        elif self.head.next_node is None:
            value = self.head.value
            self.head, self.tail = None, None
            self._size = 0
            return value

        self._size -= 1
        value, self.head = self.head.value, self.head.next_node
        return value


    def remove_from_end(self) -> int | None:
        if self.head is None or self.tail is None:
            return None
        elif self.head.next_node is None:
            value = self.tail.value
            self.head, self.tail = None, None
            self._size = 0
            return value

        self._size -= 1

        # new_tail: Node | None = (
        #     self.tail.previous_node
        #     if self.tail.previous_node is not None
        #     else None
        # )

        current_node: Node = self.head

        while (next_node := current_node.next_node) is not self.tail:
            # noinspection PyTypeChecker
            current_node = next_node

        value = self.tail.value
        current_node.next_node = None
        self.tail = current_node
        return value

    def remove_value(self, value: int) -> int | None:
        if self.head is None:
            return None

        current_node: Node = self.head

        if current_node.value == value:
            if self._size == 1:
                self.head, self.tail = None, None
            else:
                self.head = current_node.next_node
            self._size -= 1
            return value

        while (next_node := current_node.next_node) is not None:
            if next_node.value == value:
                if next_node is self.tail:
                    self.tail = current_node
                    current_node.next_node = None
                else:
                    current_node.next_node = next_node.next_node
                    next_node.next_node = None
                self._size -= 1
                return value

            # noinspection PyTypeChecker
            current_node = current_node.next_node

        return None


    def find(self, value: int) -> Node | None:
        if self.head is None:
            return None

        current_node: Node | None = self.head

        while current_node is not None:
            if current_node.value == value:
                return current_node
            current_node = current_node.next_node

        return None

    def count_elements(self) -> int:
        return self._size

    def display(self) -> None:
        pass

    def to_list(self) -> list[int]:
        new_list: list = []

        current_node: Node | None = self.head

        while current_node is not None:
            new_list.append(current_node.value)
            current_node = current_node.next_node

        return new_list

    def to_list_reverse(self) -> list[int]:
        return self.to_list()[::-1]
