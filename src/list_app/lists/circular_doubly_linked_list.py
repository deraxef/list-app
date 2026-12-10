from imgui_bundle import imgui

from .doubly_linked_list import DoublyLinkedList
from list_app.application.drawing import DIAGRAM_TOP_MARGIN, draw_loop_arrow
from .node import Node


class CircularDoublyLinkedList(DoublyLinkedList):
    # Leave room above the chain for the next-pointer loop and the head/tail labels.
    TOP_MARGIN = DIAGRAM_TOP_MARGIN + 32.0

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

        # Next-pointer loop: tail -> head, above the chain.
        draw_loop_arrow(
            draw_list,
            positions[-1],
            positions[0],
            color,
            above=True,
            start_x_fraction=0.8,
            end_x_fraction=0.2,
        )

        # Previous-pointer loop: head -> tail, below the chain.
        draw_loop_arrow(
            draw_list,
            positions[0],
            positions[-1],
            color,
            above=False,
            start_x_fraction=0.2,
            end_x_fraction=0.8,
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

        if self.head is self.tail:
            self.head = None
            self.head = None
            self._size = 0
            return removed

        if self.head.previous_node is None:
            self.head = self.tail.next_node
        elif self.tail.next_node is None:
            self.tail = self.head.previous_node

        return removed


