from http.cookiejar import cut_port_re

from lists.node import Node

# Add:
# Head -> 3 <- Tail
# Head -> 4 | 3 <- Tail
# Head -> 7 | 4 | 3 <- Tail
# Head -> 9 | 7 | 4 | 3 <- Tail
# Remove
# Head -> 7 | 4 | 3 <- Tail
# Head -> 7 | 4 <- Tail


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self, value: int):
        new_node = Node(value=value, next_node=self.head)
        self._size += 1
        if self._size <= 0:
            self.tail = new_node

        self.head = new_node

    def add_at_end(self, value: int):
        new_node = Node(value=value)
        self._size += 1
        if self._size <= 0:
            self.head = new_node
        else:
            self.tail.next_node = new_node

        self.tail = new_node


    def remove_from_beginning(self):
        if self._size <= 0:
            return
        elif self._size == 1:
            self.head = None
            self.tail = None
            self._size = 0
            return

        self._size -= 1

        self.head, self.head.next_node = self.head.next_node, None


    def remove_from_end(self):
        if self._size <= 0:
            return
        elif self._size == 1:
            self.head = None
            self.tail = None
            self._size = 0
            return

        self._size -= 1

        current_node = self.head
        while current_node.next_node is not None:
            current_node = current_node.next_node

        self.tail = current_node
        current_node.next_node = None

    def remove_value(self, value: int):
        if self._size <= 0:
            return

        current_node: Node = self.head

        if current_node == value:
            self.head = current_node.next_node
            self._size -= 1
            return

        while current_node.next_node is not None:
            current_next_node = current_node.next_node

            if current_next_node.value == value:
                if current_next_node.next_node is None:
                    self.tail = current_next_node
                else:
                    current_node.next_node = current_next_node.next_node
                self._size -= 1
                break

    def find(self, value: int) -> Node | None:
        if self._size <= 0:
            return None

        current_node: Node | None = self.head

        while current_node is not None:
            if current_node.value == value:
                return current_node
            current_node = current_node.next_node

        return None

    def count_elements(self) -> int:
        return self._size

    def display(self):
        pass

    def to_list(self):
        new_list: list = []

        current_node: Node | None = self.head

        while current_node is not None:
            new_list.append(current_node.value)
            current_node = current_node.next_node

        return new_list

    def to_list_reverse(self):
        new_list: list = []

        current_node: Node | None = self.head

        while current_node is not None:
            new_list.insert(0, current_node.value)
            current_node = current_node.next_node

        return new_list
