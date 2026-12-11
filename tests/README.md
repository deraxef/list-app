# Tests

Tests use only the public input/output API of each class. Internal attributes
such as `head`, `tail`, and `_size` are never inspected.

## Run all implemented classes

```bash
uv run python -m unittest discover -s tests -t . -v
```

## Run one class file

```bash
uv run python -m unittest tests.lists.test_singly_linked_list -v
```

## Run one test class

```bash
uv run python -m unittest tests.lists.test_singly_linked_list.TestSinglyLinkedList -v
```

## Run one test method

```bash
uv run python -m unittest tests.lists.test_singly_linked_list.TestSinglyLinkedList.test_add_at_beginning -v
```
