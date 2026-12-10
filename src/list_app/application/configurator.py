from imgui_bundle import imgui, ImVec2, imgui_kit

from list_app.lists.circular_singly_linked_list import CircularSinglyLinkedList
from list_app.lists.doubly_linked_list import DoublyLinkedList
from list_app.lists.queue_fifo import QueueFIFO
from list_app.lists.singly_linked_list import SinglyLinkedList
from list_app.lists.stack_lifo import StackLIFO



def show(store):
    context_size = imgui.get_content_region_avail()

    imgui.begin_child(
        str_id="configurator",
        size=ImVec2(context_size.x * 0.35, context_size.y - 40),
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    ^ imgui.ChildFlags_.borders
    )

    imgui.separator_text("Configurator")
    imgui.spacing()
    imgui.spacing()

    options = [*store.lists_option.keys()]

    if not hasattr(store, "current_option"):
        store.current_option = 0

    imgui.label_text("##list_type", "List Type")
    changed, store.current_option = imgui.combo("##list_type", store.current_option, options)

    if not hasattr(store, "current_list") or changed:
        store.current_list = next( v for i, v in enumerate(store.lists_option.values()) if i == store.current_option)()

    imgui.spacing()
    imgui.spacing()
    imgui.separator()

    if not hasattr(store, "int_number"):
        store.int_number = 0

    imgui.label_text("##input", "Input Value")
    _, store.int_number = imgui.input_int("##input", store.int_number)

    imgui.spacing()
    imgui.spacing()

    if isinstance(store.current_list, SinglyLinkedList):
        imgui_kit.begin_group_panel("Add")

        context_size = imgui.get_content_region_avail()
        button_size_0 = ImVec2(context_size.x * 0.43, 22)
        if imgui.button("At beginning", button_size_0):
            store.current_list.add_at_beginning(store.int_number)
        if imgui.button("At end", button_size_0):
            store.current_list.add_at_end(store.int_number)

        imgui_kit.end_group_panel()
        imgui.same_line()
        imgui_kit.begin_group_panel("Actions")

        context_size = imgui.get_content_region_avail()
        button_size_1 = ImVec2(context_size.x * 0.94, 22)
        if imgui.button("Find", button_size_1):
            store.current_list.find(store.int_number)
        if imgui.button("Remove value", button_size_1):
            store.current_list.remove_value(store.int_number)

        imgui_kit.end_group_panel()
        imgui.spacing()
        imgui.spacing()
        imgui.separator()
        imgui_kit.begin_group_panel("Remove")

        context_size = imgui.get_content_region_avail()
        button_size_2 = ImVec2(context_size.x * 0.972, 22)
        if imgui.button("From beginning", button_size_2):
            store.current_list.remove_from_beginning()
        if imgui.button("From end", button_size_2):
            store.current_list.remove_from_end()

        imgui_kit.end_group_panel()
    elif isinstance(store.current_list, QueueFIFO):
        imgui_kit.begin_group_panel("Action")

        context_size = imgui.get_content_region_avail()
        button_size = ImVec2(context_size.x * 0.972, 22)
        if imgui.button("Enqueue", button_size):
            store.current_list.enqueue(store.int_number)
        if imgui.button("Dequeue", button_size):
            store.current_list.dequeue()
        if imgui.button("Peek", button_size):
            store.current_list.peek()

        imgui_kit.end_group_panel()
    else:
        imgui_kit.begin_group_panel("Action")

        context_size = imgui.get_content_region_avail()
        button_size = ImVec2(context_size.x * 0.972, 22)
        if imgui.button("Push", button_size):
            store.current_list.push(store.int_number)
        if imgui.button("Pop", button_size):
            store.current_list.pop()

        imgui_kit.end_group_panel()


    imgui.end_child()
