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



    imgui.end_child()
    pass