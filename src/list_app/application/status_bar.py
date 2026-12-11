from imgui_bundle import imgui, ImVec4

from list_app.lists.singly_linked_list import SinglyLinkedList


def show(store):
    context_size = imgui.get_content_region_avail()

    imgui.begin_child(
        str_id="status_bar",
        size=context_size,
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    | imgui.ChildFlags_.borders
    )


    head_str = None
    tail_str = None
    size_of_list = 0

    if isinstance(store.current_list, SinglyLinkedList):
        size_of_list = store.current_list.count_elements()
        tail_str = (
            str(store.current_list.tail.value)
            if store.current_list.tail is not None
            else "None"
        )
        head_str = (
            str(store.current_list.head.value)
            if store.current_list.head is not None
            else "None"
        )
    else:
        size_of_list = store.current_list._items.count_elements()
        tail_str = (
            str(store.current_list._items.tail.value)
            if store.current_list._items.tail is not None
            else "None"
        )
        head_str = (
            str(store.current_list._items.head.value)
            if store.current_list._items.head is not None
            else "None"
        )

    imgui.text_colored(ImVec4(255, 255, 255, 255), f"(Head: {head_str} | Tail: {tail_str} | Size: {size_of_list})")
    imgui.same_line()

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