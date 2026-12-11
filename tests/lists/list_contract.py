import unittest


class ListContractTests:
    """Shared behavior tests for linked-list implementations.

    Subclasses set ``list_class`` to the class under test. Tests only use the
    public input/output API; internal attributes such as ``head``, ``tail`` and
    ``_size`` are never inspected.
    """

    list_class = None

    def setUp(self) -> None:
        self.list = self.list_class()

    def assert_contents(self, values: list[int]) -> None:
        self.assertEqual(self.list.to_list(), list(values))
        self.assertEqual(self.list.to_list_reverse(), list(reversed(values)))
        self.assertEqual(self.list.count_elements(), len(values))

    def fill_from_end(self, *values: int) -> None:
        for value in values:
            self.list.add_at_end(value)

    def test_starts_empty(self) -> None:
        self.assert_contents([])
        self.assertIsNone(self.list.remove_from_beginning())
        self.assertIsNone(self.list.remove_from_end())
        self.assertIsNone(self.list.remove_value(1))
        self.assertIsNone(self.list.find(1))

    def test_add_at_beginning(self) -> None:
        self.list.add_at_beginning(3)
        self.assert_contents([3])

        self.list.add_at_beginning(4)
        self.list.add_at_beginning(7)
        self.list.add_at_beginning(9)
        self.assert_contents([9, 7, 4, 3])

    def test_add_at_end(self) -> None:
        self.list.add_at_end(3)
        self.assert_contents([3])

        self.list.add_at_end(4)
        self.list.add_at_end(7)
        self.list.add_at_end(9)
        self.assert_contents([3, 4, 7, 9])

    def test_add_at_both_ends(self) -> None:
        self.list.add_at_beginning(4)
        self.list.add_at_end(3)
        self.list.add_at_beginning(9)
        self.list.add_at_end(7)

        self.assert_contents([9, 4, 3, 7])

    def test_remove_from_beginning(self) -> None:
        self.fill_from_end(3, 4, 7)

        self.assertEqual(self.list.remove_from_beginning(), 3)
        self.assert_contents([4, 7])

        self.assertEqual(self.list.remove_from_beginning(), 4)
        self.assert_contents([7])

        self.assertEqual(self.list.remove_from_beginning(), 7)
        self.assert_contents([])

        self.assertIsNone(self.list.remove_from_beginning())

    def test_remove_from_end(self) -> None:
        self.fill_from_end(3, 4, 7)

        self.assertEqual(self.list.remove_from_end(), 7)
        self.assert_contents([3, 4])

        self.assertEqual(self.list.remove_from_end(), 4)
        self.assert_contents([3])

        self.assertEqual(self.list.remove_from_end(), 3)
        self.assert_contents([])

        self.assertIsNone(self.list.remove_from_end())

    def test_remove_value_at_head_middle_and_tail(self) -> None:
        self.fill_from_end(3, 4, 7, 9)

        self.assertEqual(self.list.remove_value(3), 3)
        self.assert_contents([4, 7, 9])

        self.assertEqual(self.list.remove_value(7), 7)
        self.assert_contents([4, 9])

        self.assertEqual(self.list.remove_value(9), 9)
        self.assert_contents([4])

        self.assertEqual(self.list.remove_value(4), 4)
        self.assert_contents([])

    def test_remove_from_end_after_removing_tail_value(self) -> None:
        self.fill_from_end(3, 4, 7)

        self.assertEqual(self.list.remove_value(7), 7)
        self.assertEqual(self.list.remove_from_end(), 4)
        self.assert_contents([3])

    def test_reuse_after_removing_only_value(self) -> None:
        self.list.add_at_end(5)

        self.assertEqual(self.list.remove_value(5), 5)
        self.list.add_at_beginning(6)
        self.list.add_at_end(7)
        self.assertEqual(self.list.remove_from_end(), 7)
        self.assert_contents([6])

    def test_remove_value_missing(self) -> None:
        self.fill_from_end(3, 4, 7)

        self.assertIsNone(self.list.remove_value(99))
        self.assert_contents([3, 4, 7])

    def test_remove_value_removes_first_occurrence(self) -> None:
        self.fill_from_end(3, 4, 3, 7)

        self.assertEqual(self.list.remove_value(3), 3)
        self.assert_contents([4, 3, 7])

    def test_remove_value_only_element_match(self) -> None:
        self.list.add_at_end(5)

        self.assertEqual(self.list.remove_value(5), 5)
        self.assert_contents([])

    def test_remove_value_only_element_mismatch(self) -> None:
        self.list.add_at_end(5)

        self.assertIsNone(self.list.remove_value(99))
        self.assert_contents([5])

    def test_find(self) -> None:
        self.fill_from_end(3, 4, 7)

        found = self.list.find(4)
        self.assertIsNotNone(found)
        self.assertEqual(found.value, 4)

        self.assertIsNone(self.list.find(99))

    def test_reuse_after_becoming_empty(self) -> None:
        self.fill_from_end(3, 4)

        self.assertEqual(self.list.remove_from_beginning(), 3)
        self.assertEqual(self.list.remove_from_beginning(), 4)
        self.assert_contents([])

        self.list.add_at_end(5)
        self.assert_contents([5])

        self.list.add_at_beginning(6)
        self.assert_contents([6, 5])
