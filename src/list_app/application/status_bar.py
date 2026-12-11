from imgui_bundle import imgui, ImVec4

def show(store):
    context_size = imgui.get_content_region_avail()

    imgui.begin_child(
        str_id="status_bar",
        size=context_size,
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    | imgui.ChildFlags_.borders
    )
    if store.status_bar_msg == "":
        imgui.end_child()
        return

    if store.status_bar_type == 0:
        imgui.text_colored(ImVec4(255, 255, 255, 255), "[INFO]")
    elif store.status_bar_type >= 1:
        imgui.text_colored(ImVec4(0, 255, 0, 255), "[SUCCESS]")
    else:
        imgui.text_colored(ImVec4(255, 0, 0, 255), "[FAIL]")

    imgui.same_line()
    imgui.text_colored(ImVec4(0,255,255,255), store.status_bar_action)
    imgui.same_line()
    imgui.text(store.status_bar_msg)

    imgui.end_child()

    pass