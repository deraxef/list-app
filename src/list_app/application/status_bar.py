from imgui_bundle import imgui, ImVec2

def show():
    context_size = imgui.get_content_region_avail()

    imgui.begin_child(
        str_id="status_bar",
        size=context_size,
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    ^ imgui.ChildFlags_.borders
    )

    imgui.text("hello status_bar!")

    imgui.end_child()

    pass