from typing import Any

from imgui_bundle import immapp, imgui, ImVec4

from . import title, canvas, status_bar, configurator

class Store:
    """
    Empty object to create dynamically containers of values
    """
    pass

class App:
    def __init__(self):
        self.store = Store()

    def _root(self) -> None:
        viewport = imgui.get_main_viewport()
        imgui.set_next_window_pos(viewport.pos)
        imgui.set_next_window_size(viewport.size)
        imgui.begin(
            name="root",
            p_open=None,
            flags=imgui.WindowFlags_.no_resize
                | imgui.WindowFlags_.no_title_bar
                | imgui.WindowFlags_.no_move
                | imgui.WindowFlags_.no_saved_settings
                | imgui.WindowFlags_.no_scrollbar
        )
        title.show()
        configurator.show(self.store)
        canvas.show(self.store)
        status_bar.show(self.store)
        imgui.end()

    def run(self) -> None:
        #
        immapp.run(
            self._root,
            window_title="Simple List Visualizer",
            window_size=(820, 460),
            fps_idle=5.0,
        )

    def configure(self, var_name: str, value: Any) -> None:
        if hasattr(self.store, var_name):
            # TODO: Error message
            return

        setattr(self.store, var_name, value)