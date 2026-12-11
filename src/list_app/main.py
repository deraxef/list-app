from .application.app import App
from .lists.circular_doubly_linked_list import CircularDoublyLinkedList
from .lists.circular_singly_linked_list import CircularSinglyLinkedList
from .lists.doubly_linked_list import DoublyLinkedList
from .lists.queue_fifo import QueueFIFO
from .lists.singly_linked_list import SinglyLinkedList
from .lists.stack_lifo import StackLIFO


def main():
    app = App()
    app.configure("lists_option", {
        "Singly Linked List": SinglyLinkedList,
        "Doubly Linked List": DoublyLinkedList,
        "Circular Singly Linked List": CircularSinglyLinkedList,
        "Circular Doubly Linked List": CircularDoublyLinkedList,
        "Queue FIFO": QueueFIFO,
        "Stack LIFO": StackLIFO,
    })
    app.run()
