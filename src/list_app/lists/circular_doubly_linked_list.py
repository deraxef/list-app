from imgui_bundle import imgui

from .doubly_linked_list import DoublyLinkedList
from list_app.application.drawing import draw_wrap_arrow
from .node import Node


class CircularDoublyLinkedList(DoublyLinkedList):
    def _draw_links(
        self,
        draw_list: imgui.ImDrawList,
        nodes: list[Node],
        positions: list[imgui.ImVec2],
    ) -> None:
        super()._draw_links(draw_list, nodes, positions)

        if len(positions) < 2:
            return

        color = imgui.get_color_u32(imgui.Col_.text)

        # Next-pointer wrap: tail -> head.
        draw_wrap_arrow(
            draw_list,
            positions[-1],
            positions[0],
            color,
            depth=28.0,
            start_x_fraction=0.35,
            end_x_fraction=0.35,
        )

        # Previous-pointer wrap: head -> tail.
        draw_wrap_arrow(
            draw_list,
            positions[0],
            positions[-1],
            color,
            depth=54.0,
            start_x_fraction=0.65,
            end_x_fraction=0.65,
        )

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


