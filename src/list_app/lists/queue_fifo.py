from imgui_bundle import imgui

from .singly_linked_list import SinglyLinkedList


class QueueFIFO:
    def __init__(self):
        self.items: SinglyLinkedList = SinglyLinkedList()

    def enqueue(self, value: int) -> None:
        self.items.add_at_end(value)

    def dequeue(self) -> int | None:
        return self.items.remove_from_beginning()

    def peek(self) -> int | None:
        if self.items.head is None:
            return None
        return self.items.head.value

    def display(
        self,
        origin: imgui.ImVec2 | None = None,
        canvas_height: float | None = None,
    ) -> None:
        self.items.display(origin, canvas_height)
