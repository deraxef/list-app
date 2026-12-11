from imgui_bundle import imgui

from list_app.application.drawing import (
    DIAGRAM_TOP_MARGIN,
    NODE_HEIGHT,
    NODE_WIDTH,
    draw_arrow,
    draw_node,
    iter_nodes,
    node_positions,
)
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
    TOP_MARGIN = DIAGRAM_TOP_MARGIN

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
        elif self._size == 1:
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
        elif self._size == 1:
            value = self.tail.value
            self.head, self.tail = None, None
            self._size = 0
            return value

        self._size -= 1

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

        checked_node = current_node
        for _ in range(1, self._size):
            checked_node = checked_node.next_node
            if checked_node.value == value:
                if checked_node is self.tail:
                    self.tail = current_node
                    current_node.next_node = None
                else:
                    current_node.next_node = checked_node.next_node

                self._size -= 1
                return value

            # noinspection PyTypeChecker
            current_node = checked_node

        return None


    def find(self, value: int) -> Node | None:
        if self.head is None:
            return None

        current_node: Node | None = self.head

        for _ in range(0, self._size):
            if current_node.value == value:
                return current_node
            current_node = current_node.next_node

        return None

    def count_elements(self) -> int:
        return self._size

    def display(
        self,
        origin: imgui.ImVec2 | None = None,
        canvas_height: float | None = None,
    ) -> None:
        draw_list = imgui.get_window_draw_list()

        if origin is None:
            origin = imgui.get_cursor_screen_pos()

        if canvas_height is None:
            top_margin = self.TOP_MARGIN
        else:
            top_margin = max(self.TOP_MARGIN, (canvas_height - NODE_HEIGHT) * 0.5)

        origin = imgui.ImVec2(origin.x, origin.y + top_margin)

        nodes = list(iter_nodes(self.head))

        if not nodes:
            text_size = imgui.calc_text_size("Empty list")
            draw_list.add_text(
                imgui.ImVec2(origin.x, origin.y + (NODE_HEIGHT - text_size.y) * 0.5),
                imgui.get_color_u32(imgui.Col_.text_disabled),
                "Empty list",
            )
            return

        positions = node_positions(origin, len(nodes))

        for node, position in zip(nodes, positions):
            draw_node(draw_list, position, node.value)

        self._draw_links(draw_list, nodes, positions)
        self._draw_markers(draw_list, positions)

    def _draw_links(
        self,
        draw_list: imgui.ImDrawList,
        nodes: list[Node],
        positions: list[imgui.ImVec2],
    ) -> None:
        color = imgui.get_color_u32(imgui.Col_.text)
        y_offset = NODE_HEIGHT * 0.5

        for index in range(len(nodes) - 1):
            start = imgui.ImVec2(
                positions[index].x + NODE_WIDTH,
                positions[index].y + y_offset,
            )
            end = imgui.ImVec2(
                positions[index + 1].x,
                positions[index + 1].y + y_offset,
            )
            draw_arrow(draw_list, start, end, color)

    def _draw_markers(
        self,
        draw_list: imgui.ImDrawList,
        positions: list[imgui.ImVec2],
    ) -> None:
        color = imgui.get_color_u32(imgui.Col_.text_disabled)

        if len(positions) == 1:
            self._draw_label_above(draw_list, positions[0], "head / tail", color)
            return

        self._draw_label_above(draw_list, positions[0], "head", color)
        self._draw_label_above(draw_list, positions[-1], "tail", color)

    @staticmethod
    def _draw_label_above(
        draw_list: imgui.ImDrawList,
        position: imgui.ImVec2,
        text: str,
        color: int,
    ) -> None:
        text_size = imgui.calc_text_size(text)
        text_pos = imgui.ImVec2(
            position.x + (NODE_WIDTH - text_size.x) * 0.5,
            position.y - text_size.y - 6.0,
        )

        # Opaque chip so links (e.g. circular loops) cannot hide the label.
        padding = imgui.ImVec2(4.0, 2.0)
        draw_list.add_rect_filled(
            imgui.ImVec2(text_pos.x - padding.x, text_pos.y - padding.y),
            imgui.ImVec2(
                text_pos.x + text_size.x + padding.x,
                text_pos.y + text_size.y + padding.y,
            ),
            imgui.get_color_u32(imgui.Col_.window_bg),
            rounding=3.0,
        )
        draw_list.add_text(text_pos, color, text)

    def to_list(self) -> list[int]:
        new_list: list[int] = []

        current_node = self.head

        for _ in range(0, self._size):
            new_list.append(current_node.value)
            current_node = current_node.next_node

        return new_list

    def to_list_reverse(self) -> list[int]:
        return self.to_list()[::-1]
