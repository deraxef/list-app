from imgui_bundle import imgui, ImVec2, imgui_kit

from list_app.application.drawing import draw_grid

PAN_HINT_TEXT = "Drag to pan  |  Double-click to reset"


def _draw_pan_hint(draw_list: imgui.ImDrawList, top_left: ImVec2, size: ImVec2) -> None:
    text_size = imgui.calc_text_size(PAN_HINT_TEXT)
    padding = ImVec2(8.0, 4.0)
    margin = 10.0

    badge_width = text_size.x + padding.x * 2.0
    badge_height = text_size.y + padding.y * 2.0

    if badge_width + margin * 2.0 > size.x or badge_height + margin * 2.0 > size.y:
        return

    bottom_right = ImVec2(top_left.x + size.x, top_left.y + size.y)
    badge_min = ImVec2(
        bottom_right.x - badge_width - margin,
        bottom_right.y - badge_height - margin,
    )
    badge_max = ImVec2(badge_min.x + badge_width, badge_min.y + badge_height)

    draw_list.push_clip_rect(top_left, bottom_right, True)
    draw_list.add_rect_filled(
        badge_min,
        badge_max,
        imgui.get_color_u32(imgui.Col_.child_bg, 0.85),
        rounding=6.0,
    )
    draw_list.add_rect(
        badge_min,
        badge_max,
        imgui.get_color_u32(imgui.Col_.border, 0.8),
        rounding=6.0,
        thickness=1.0,
    )
    draw_list.add_text(
        ImVec2(badge_min.x + padding.x, badge_min.y + padding.y),
        imgui.get_color_u32(imgui.Col_.text_disabled),
        PAN_HINT_TEXT,
    )
    draw_list.pop_clip_rect()


def show(store):
    imgui.same_line()

    context_size = imgui.get_content_region_avail()

    imgui.begin_child(
        str_id="canvas",
        size=ImVec2(context_size.x, context_size.y - 40),
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    ^ imgui.ChildFlags_.borders
    )

    imgui_kit.begin_group_panel("Visualizer")

    if not hasattr(store, "canvas_offset"):
        store.canvas_offset = ImVec2(0.0, 0.0)

    canvas_origin = imgui.get_cursor_screen_pos()
    canvas_size = imgui.get_content_region_avail()

    # The group panel frames its content with 2 * FramePadding on each outer
    # edge. Reserve that room, otherwise its frame overflows the child.
    frame_padding = imgui.get_style().frame_padding
    canvas_size = ImVec2(
        max(0.0, canvas_size.x - frame_padding.x * 2.0),
        max(0.0, canvas_size.y - frame_padding.y * 2.0),
    )

    imgui.invisible_button("##canvas_pan", canvas_size)

    if imgui.is_item_active() and imgui.is_mouse_dragging(imgui.MouseButton_.left):
        mouse_delta = imgui.get_io().mouse_delta
        store.canvas_offset = ImVec2(
            store.canvas_offset.x + mouse_delta.x,
            store.canvas_offset.y + mouse_delta.y,
        )

    if imgui.is_item_hovered() and imgui.is_mouse_double_clicked(imgui.MouseButton_.left):
        store.canvas_offset = ImVec2(0.0, 0.0)

    if imgui.is_item_hovered() or imgui.is_item_active():
        imgui.set_mouse_cursor(imgui.MouseCursor_.hand)

    draw_list = imgui.get_window_draw_list()
    draw_grid(draw_list, canvas_origin, canvas_size, store.canvas_offset)

    current_list = getattr(store, "current_list", None)
    if current_list is not None and hasattr(current_list, "display"):
        draw_list.push_clip_rect(
            canvas_origin,
            ImVec2(canvas_origin.x + canvas_size.x, canvas_origin.y + canvas_size.y),
            True,
        )
        current_list.display(
            ImVec2(
                canvas_origin.x + store.canvas_offset.x,
                canvas_origin.y + store.canvas_offset.y,
            ),
            canvas_size.y,
        )
        draw_list.pop_clip_rect()

    _draw_pan_hint(draw_list, canvas_origin, canvas_size)

    imgui_kit.end_group_panel()

    imgui.end_child()
