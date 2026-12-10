from imgui_bundle import imgui, ImVec2

def show(store):
    imgui.same_line()

    context_size = imgui.get_content_region_avail()

    imgui.begin_child(
        str_id="canvas",
        size=ImVec2(context_size.x, context_size.y - 40),
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    ^ imgui.ChildFlags_.borders
    )

    if not hasattr(store, "canvas_offset"):
        store.canvas_offset = ImVec2(0.0, 0.0)

    canvas_origin = imgui.get_cursor_screen_pos()
    canvas_size = imgui.get_content_region_avail()

    imgui.invisible_button("##canvas_pan", canvas_size)

    if imgui.is_item_active() and imgui.is_mouse_dragging(imgui.MouseButton_.left):
        mouse_delta = imgui.get_io().mouse_delta
        store.canvas_offset = ImVec2(
            store.canvas_offset.x + mouse_delta.x,
            store.canvas_offset.y + mouse_delta.y,
        )

    if imgui.is_item_hovered() and imgui.is_mouse_double_clicked(imgui.MouseButton_.left):
        store.canvas_offset = ImVec2(0.0, 0.0)

    current_list = getattr(store, "current_list", None)
    if current_list is not None and hasattr(current_list, "display"):
        current_list.display(ImVec2(
            canvas_origin.x + store.canvas_offset.x,
            canvas_origin.y + store.canvas_offset.y,
        ))

    imgui.end_child()
