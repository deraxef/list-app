from collections.abc import Iterator

from imgui_bundle import imgui

from list_app.lists.node import Node

NODE_WIDTH = 64.0
NODE_HEIGHT = 38.0
NODE_GAP = 48.0
DIAGRAM_TOP_MARGIN = 24.0
ARROW_HEAD_LENGTH = 10.0
ARROW_HEAD_HALF_WIDTH = 5.0


def node_positions(origin: imgui.ImVec2, count: int) -> list[imgui.ImVec2]:
    """Return the top-left corner of each node box in a horizontal chain."""
    step = NODE_WIDTH + NODE_GAP
    return [
        imgui.ImVec2(origin.x + index * step, origin.y)
        for index in range(count)
    ]


def iter_nodes(head: Node | None) -> Iterator[Node]:
    """Walk a linked list, stopping safely when a cycle is reached."""
    seen: set[int] = set()
    node = head

    while node is not None and id(node) not in seen:
        yield node
        seen.add(id(node))
        node = node.next_node


def draw_node(
    draw_list: imgui.ImDrawList,
    top_left: imgui.ImVec2,
    value: int,
) -> None:
    bottom_right = imgui.ImVec2(top_left.x + NODE_WIDTH, top_left.y + NODE_HEIGHT)

    fill_color = imgui.get_color_u32(imgui.Col_.frame_bg)
    border_color = imgui.get_color_u32(imgui.Col_.border)
    text_color = imgui.get_color_u32(imgui.Col_.text)

    draw_list.add_rect_filled(top_left, bottom_right, fill_color, rounding=6.0)
    draw_list.add_rect(top_left, bottom_right, border_color, rounding=6.0, thickness=1.5)

    text = str(value)
    text_size = imgui.calc_text_size(text)
    text_pos = imgui.ImVec2(
        top_left.x + (NODE_WIDTH - text_size.x) * 0.5,
        top_left.y + (NODE_HEIGHT - text_size.y) * 0.5,
    )
    draw_list.add_text(text_pos, text_color, text)


def draw_arrow(
    draw_list: imgui.ImDrawList,
    start: imgui.ImVec2,
    end: imgui.ImVec2,
    color: int,
    thickness: float = 2.0,
) -> None:
    delta_x = end.x - start.x
    delta_y = end.y - start.y
    length = (delta_x * delta_x + delta_y * delta_y) ** 0.5

    if length < 0.001:
        return

    unit_x = delta_x / length
    unit_y = delta_y / length

    base = imgui.ImVec2(
        end.x - unit_x * ARROW_HEAD_LENGTH,
        end.y - unit_y * ARROW_HEAD_LENGTH,
    )
    draw_list.add_line(start, base, color, thickness)

    normal_x = -unit_y
    normal_y = unit_x
    left = imgui.ImVec2(
        base.x + normal_x * ARROW_HEAD_HALF_WIDTH,
        base.y + normal_y * ARROW_HEAD_HALF_WIDTH,
    )
    right = imgui.ImVec2(
        base.x - normal_x * ARROW_HEAD_HALF_WIDTH,
        base.y - normal_y * ARROW_HEAD_HALF_WIDTH,
    )
    draw_list.add_triangle_filled(end, left, right, color)


def draw_elbow_arrow(
    draw_list: imgui.ImDrawList,
    points: list[imgui.ImVec2],
    color: int,
    thickness: float = 2.0,
) -> None:
    if len(points) < 2:
        return

    for start, end in zip(points[:-2], points[1:-1]):
        draw_list.add_line(start, end, color, thickness)

    draw_arrow(draw_list, points[-2], points[-1], color, thickness)


def draw_wrap_arrow(
    draw_list: imgui.ImDrawList,
    start_node: imgui.ImVec2,
    end_node: imgui.ImVec2,
    color: int,
    depth: float,
    start_x_fraction: float = 0.5,
    end_x_fraction: float = 0.5,
    thickness: float = 2.0,
) -> None:
    """Draw a connection from below one node, under the chain, into another."""
    start = imgui.ImVec2(
        start_node.x + NODE_WIDTH * start_x_fraction,
        start_node.y + NODE_HEIGHT,
    )
    end = imgui.ImVec2(
        end_node.x + NODE_WIDTH * end_x_fraction,
        end_node.y + NODE_HEIGHT,
    )

    points = [
        start,
        imgui.ImVec2(start.x, start.y + depth),
        imgui.ImVec2(end.x, end.y + depth),
        end,
    ]
    draw_elbow_arrow(draw_list, points, color, thickness)
