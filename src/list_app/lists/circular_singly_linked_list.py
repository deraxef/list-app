from imgui_bundle import imgui

from list_app.application.drawing import draw_wrap_arrow
from .node import Node
from .singly_linked_list import SinglyLinkedList


class CircularSinglyLinkedList(SinglyLinkedList):
    def _draw_links(
        self,
        draw_list: imgui.ImDrawList,
        nodes: list[Node],
        positions: list[imgui.ImVec2],
    ) -> None:
        super()._draw_links(draw_list, nodes, positions)

        if len(positions) < 2:
            return

        draw_wrap_arrow(
            draw_list,
            positions[-1],
            positions[0],
            imgui.get_color_u32(imgui.Col_.text),
            depth=28.0,
            start_x_fraction=0.35,
            end_x_fraction=0.35,
        )

    def add_at_beginning(self, value: int) -> None:
        super().add_at_beginning(value)
        self.tail.next_node = self.head

    def add_at_end(self, value: int) -> None:
        super().add_at_end(value)
        self.tail.next_node = self.head

    def remove_from_beginning(self) -> int | None:
        removed = super().remove_from_beginning()
        if removed is None:
            return None

        if self.count_elements() == 0:
            return removed

        self.tail.next_node = self.head
        return removed

    def remove_from_end(self) -> int | None:
        removed = super().remove_from_end()
        if removed is None:
            return None

        if self.count_elements() == 0:
            return removed

        self.tail.next_node = self.head
        return removed

    def remove_value(self, value: int) -> int | None:
        value = super().remove_value(value)
        if value is None:
            return None

        if self.tail is None:
            return value

        if self.tail.next_node is None:
            self.tail.next_node = self.head

        return value