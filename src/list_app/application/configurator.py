from imgui_bundle import imgui, ImVec2, imgui_kit

from list_app.lists.queue_fifo import QueueFIFO
from list_app.lists.singly_linked_list import SinglyLinkedList


def show(store):
    context_size = imgui.get_content_region_avail()
    frame_padding = imgui.get_style().frame_padding

    imgui.begin_child(
        str_id="configurator",
        size=ImVec2(context_size.x * 0.35, context_size.y - 40),
        child_flags=imgui.ChildFlags_.always_use_window_padding
                    | imgui.ChildFlags_.borders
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
        if hasattr(store, "canvas_offset"):
            store.canvas_offset = ImVec2(0.0, 0.0)

    imgui.spacing()
    imgui.spacing()
    imgui.separator()

    if not hasattr(store, "int_number"):
        store.int_number = 0

    imgui.label_text("##input", "Input Value")
    _, store.int_number = imgui.input_int("##input", store.int_number)

    imgui.spacing()
    imgui.spacing()

    if not hasattr(store, "status_bar_msg"):
        store.status_bar_msg = ""

    if not hasattr(store, "status_bar_action"):
        store.status_bar_msg = ""

    if not hasattr(store, "status_bar_type"):
        store.status_bar_type = 0

    if isinstance(store.current_list, SinglyLinkedList):
        imgui_kit.begin_group_panel("Add")

        context_size = imgui.get_content_region_avail()
        button_size_0 = ImVec2((context_size.x * 0.5) - (frame_padding.x * 4), 22)
        if imgui.button("At beginning", button_size_0):
            store.current_list.add_at_beginning(store.int_number)
            store.status_bar_msg = f"Added value '{store.int_number}' to list as head."
            store.status_bar_action = "[EXECUTE -> Add -> At beginning]"
            store.status_bar_type = 1
        if imgui.button("At end", button_size_0):
            store.current_list.add_at_end(store.int_number)
            store.status_bar_msg = f"Added value '{store.int_number}' to list as tail."
            store.status_bar_action = "[EXECUTE -> Add -> At end]"
            store.status_bar_type = 1

        imgui_kit.end_group_panel()
        imgui.same_line()
        imgui_kit.begin_group_panel("Action")

        context_size = imgui.get_content_region_avail()
        button_size_1 = ImVec2(context_size.x - (frame_padding.x * 2), 22)
        if imgui.button("Find", button_size_1):
            result = store.current_list.find(store.int_number)
            store.status_bar_action = "[EXECUTE -> Action -> Find]"
            if result is not None:
                store.status_bar_msg = f"Found number member of value '{result.value}' in a list."
                store.status_bar_type = 1
            else:
                store.status_bar_msg = f"Can't find a member of value '{store.int_number}' in a list!"
                store.status_bar_type = -1
        if imgui.button("Remove value", button_size_1):
            result = store.current_list.remove_value(store.int_number)
            store.status_bar_action = "[EXECUTE -> Action -> Remove value]"
            if result is not None:
                store.status_bar_msg = f"Removed value '{result}' from a list."
                store.status_bar_type = 1
            else:
                store.status_bar_msg = f"Can't remove a value '{store.int_number}' from empty list!"
                store.status_bar_type = -1

        imgui_kit.end_group_panel()
        imgui.spacing()
        imgui.spacing()
        imgui.separator()
        imgui_kit.begin_group_panel("Remove")

        context_size = imgui.get_content_region_avail()
        button_size_2 = ImVec2(context_size.x - (frame_padding.x * 2), 22)
        if imgui.button("From beginning", button_size_2):
            result = store.current_list.remove_from_beginning()
            store.status_bar_action = "[EXECUTE -> Remove -> From beginning]"
            if result is not None:
                store.status_bar_msg = f"Removed value '{result}' from beginning of a list."
                store.status_bar_type = 1
            else:
                store.status_bar_msg = f"Can't remove a value '{store.int_number}' from empty list!"
                store.status_bar_type = -1
        if imgui.button("From end", button_size_2):
            result = store.current_list.remove_from_end()
            store.status_bar_action = "[EXECUTE -> Remove -> From end]"
            if result is not None:
                store.status_bar_msg = f"Removed value '{result}' from end of a list."
                store.status_bar_type = 1
            else:
                store.status_bar_msg = f"Can't remove a value '{store.int_number}' from empty list!"
                store.status_bar_type = -1

        imgui_kit.end_group_panel()
    elif isinstance(store.current_list, QueueFIFO):
        imgui_kit.begin_group_panel("Action")

        context_size = imgui.get_content_region_avail()
        button_size = ImVec2(context_size.x - (frame_padding.x * 2), 22)
        if imgui.button("Enqueue", button_size):
            store.current_list.enqueue(store.int_number)
            store.status_bar_msg = f"Enqueued value '{store.int_number}' in queue."
            store.status_bar_action = "[EXECUTE -> Action -> Enqueue]"
            store.status_bar_type = 1
        if imgui.button("Dequeue", button_size):
            result = store.current_list.dequeue()
            store.status_bar_action = "[EXECUTE -> Action -> Dequeue]"
            if result is not None:
                store.status_bar_msg = f"Dequeue value '{result}' from a queue."
                store.status_bar_type = 1
            else:
                store.status_bar_msg = f"Can't dequeue a value '{store.int_number}' from empty queue!"
                store.status_bar_type = -1
        if imgui.button("Peek", button_size):
            result = store.current_list.peek()
            store.status_bar_action = "[EXECUTE -> Action -> Peek]"
            if result is not None:
                store.status_bar_msg = f"Peek value is '{result}'."
                store.status_bar_type = 1
            else:
                store.status_bar_msg = f"Can't peek a value from empty queue!"
                store.status_bar_type = -1

        imgui_kit.end_group_panel()
    else:
        imgui_kit.begin_group_panel("Action")

        context_size = imgui.get_content_region_avail()
        button_size = ImVec2(context_size.x - (frame_padding.x * 2), 22)
        if imgui.button("Push", button_size):
            store.current_list.push(store.int_number)
            store.status_bar_msg = f"Pushed value '{store.int_number}' to stack."
            store.status_bar_action = "[EXECUTE -> Action -> Push]"
            store.status_bar_type = 1
        if imgui.button("Pop", button_size):
            result = store.current_list.pop()
            store.status_bar_action = "[EXECUTE -> Action -> Pop]"
            if result is not None:
                store.status_bar_msg = f"Popped value '{result}' from a stack."
                store.status_bar_type = 1
            else:
                store.status_bar_msg = f"Can't pop a value '{store.int_number}' from empty stack!"
                store.status_bar_type = -1

        imgui_kit.end_group_panel()


    imgui.end_child()
