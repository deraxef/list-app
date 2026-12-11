from collections.abc import Iterator
from math import ceil

from imgui_bundle import imgui

from list_app.lists.node import Node

NODE_WIDTH = 64.0
NODE_HEIGHT = 38.0
NODE_GAP = 48.0
DIAGRAM_TOP_MARGIN = 24.0
ARROW_HEAD_LENGTH = 10.0
ARROW_HEAD_HALF_WIDTH = 5.0
GRID_STEP = 24.0
GRID_MAJOR_EVERY = 5
LOOP_ARROW_DEPTH = 64.0


def draw_grid(
    draw_list: imgui.ImDrawList,
    top_left: imgui.ImVec2,
    size: imgui.ImVec2,
    offset: imgui.ImVec2,
) -> None:
    """Draw a subtle, world-aligned grid inside the given rectangle."""
    if size.x <= 0.0 or size.y <= 0.0:
        return

    bottom_right = imgui.ImVec2(top_left.x + size.x, top_left.y + size.y)
    minor_color = imgui.get_color_u32(imgui.Col_.text_disabled, 0.10)
    major_color = imgui.get_color_u32(imgui.Col_.text_disabled, 0.22)

    draw_list.push_clip_rect(top_left, bottom_right, True)

    first_x = ceil((top_left.x - (top_left.x + offset.x)) / GRID_STEP)
    x = top_left.x + offset.x + first_x * GRID_STEP
    line_index = first_x
    while x <= bottom_right.x:
        color = major_color if line_index % GRID_MAJOR_EVERY == 0 else minor_color
        draw_list.add_line(
            imgui.ImVec2(x, top_left.y),
            imgui.ImVec2(x, bottom_right.y),
            color,
        )
        x += GRID_STEP
        line_index += 1

    first_y = ceil((top_left.y - (top_left.y + offset.y)) / GRID_STEP)
    y = top_left.y + offset.y + first_y * GRID_STEP
    line_index = first_y
    while y <= bottom_right.y:
        color = major_color if line_index % GRID_MAJOR_EVERY == 0 else minor_color
        draw_list.add_line(
            imgui.ImVec2(top_left.x, y),
            imgui.ImVec2(bottom_right.x, y),
            color,
        )
        y += GRID_STEP
        line_index += 1

    draw_list.pop_clip_rect()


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


def _draw_arrow_head(
    draw_list: imgui.ImDrawList,
    tip: imgui.ImVec2,
    unit_x: float,
    unit_y: float,
    color: int,
) -> None:
    base = imgui.ImVec2(
        tip.x - unit_x * ARROW_HEAD_LENGTH,
        tip.y - unit_y * ARROW_HEAD_LENGTH,
    )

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
    draw_list.add_triangle_filled(tip, left, right, color)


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
    _draw_arrow_head(draw_list, end, unit_x, unit_y, color)


def draw_curved_arrow(
    draw_list: imgui.ImDrawList,
    start: imgui.ImVec2,
    control1: imgui.ImVec2,
    control2: imgui.ImVec2,
    end: imgui.ImVec2,
    color: int,
    thickness: float = 2.0,
) -> None:
    """Draw a cubic Bezier curve with an arrowhead following its end tangent."""
    tangent_x = end.x - control2.x
    tangent_y = end.y - control2.y
    length = (tangent_x * tangent_x + tangent_y * tangent_y) ** 0.5

    if length < 0.001:
        draw_arrow(draw_list, start, end, color, thickness)
        return

    unit_x = tangent_x / length
    unit_y = tangent_y / length

    base = imgui.ImVec2(
        end.x - unit_x * ARROW_HEAD_LENGTH,
        end.y - unit_y * ARROW_HEAD_LENGTH,
    )
    draw_list.add_bezier_cubic(start, control1, control2, base, color, thickness)
    _draw_arrow_head(draw_list, end, unit_x, unit_y, color)


def draw_loop_arrow(
    draw_list: imgui.ImDrawList,
    start_node: imgui.ImVec2,
    end_node: imgui.ImVec2,
    color: int,
    *,
    above: bool,
    depth: float = LOOP_ARROW_DEPTH,
    start_x_fraction: float = 0.5,
    end_x_fraction: float = 0.5,
    thickness: float = 2.0,
) -> None:
    """Draw a smooth loop connection above or below a horizontal node chain."""
    edge_y = start_node.y if above else start_node.y + NODE_HEIGHT
    direction = -1.0 if above else 1.0

    start = imgui.ImVec2(
        start_node.x + NODE_WIDTH * start_x_fraction,
        edge_y,
    )
    end = imgui.ImVec2(
        end_node.x + NODE_WIDTH * end_x_fraction,
        edge_y,
    )

    control1 = imgui.ImVec2(start.x, edge_y + direction * depth)
    control2 = imgui.ImVec2(end.x, edge_y + direction * depth)

    draw_curved_arrow(draw_list, start, control1, control2, end, color, thickness)
