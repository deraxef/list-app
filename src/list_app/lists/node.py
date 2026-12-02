from dataclasses import dataclass

@dataclass
class Node:
    value: int
    next_node: "Node | None" = None
    previous_node: "Node | None" = None

