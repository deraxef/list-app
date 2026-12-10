from imgui_bundle import imgui

from .singly_linked_list import SinglyLinkedList


class StackLIFO:
    def __init__(self):
        self.items: SinglyLinkedList = SinglyLinkedList()

    def push(self, value) -> None:
        self.items.add_at_beginning(value)

    def pop(self) -> int | None:
        return self.items.remove_from_beginning()

    def display(
        self,
        origin: imgui.ImVec2 | None = None,
        canvas_height: float | None = None,
    ) -> None:
        self.items.display(origin, canvas_height)
