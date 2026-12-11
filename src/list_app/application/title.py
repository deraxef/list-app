from imgui_bundle import imgui, ImVec2


def show():
    context_size = imgui.get_content_region_avail()

    imgui.begin_child(
        str_id="title",
        size=ImVec2(context_size.x, 40),
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    | imgui.ChildFlags_.borders
    )

    current_pos = imgui.get_cursor_pos()
    imgui.push_font(None, 22)
    imgui.set_cursor_pos(ImVec2(current_pos.x + 5, current_pos.y))
    imgui.text("Simple List Visualizer")
    imgui.pop_font()

    imgui.end_child()
    pass