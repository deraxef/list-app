from typing import Any

from imgui_bundle import immapp, imgui, ImVec4

from . import title, canvas, status_bar, configurator

class Store:
    """
    Empty object to create dynamically containers of values
    """
    pass

class App:
    store = Store()

    def _root(self) -> None:
        title.show()
        configurator.show(self.store)
        canvas.show(self.store)
        status_bar.show()

    def run(self) -> None:
        immapp.run(
            self._root,
            window_title="Simple List Visualizer",
            window_size=(820, 460),
            fps_idle=5.0
        )

    def configure(self, var_name: str, value: Any) -> None:
        if hasattr(self.store, var_name):
            # TODO: Error message
            return

        setattr(self.store, var_name, value)