import random
import unittest

from bubble_sort import bubble_sort


class TestBubbleSort(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(bubble_sort([]), [])

    def test_single(self):
        self.assertEqual(bubble_sort([42]), [42])

    def test_already_sorted(self):
        self.assertEqual(bubble_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(bubble_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        self.assertEqual(bubble_sort([3, 1, 2, 3, 1]), [1, 1, 2, 3, 3])

    def test_negative_and_float(self):
        self.assertEqual(bubble_sort([0, -1.5, 3, -7, 2.2]), [-7, -1.5, 0, 2.2, 3])

    def test_strings(self):
        self.assertEqual(bubble_sort(["pear", "apple", "fig"]), ["apple", "fig", "pear"])

    def test_does_not_modify_input(self):
        data = [3, 1, 2]
        bubble_sort(data)
        self.assertEqual(data, [3, 1, 2])

    def test_random_against_sorted(self):
        rng = random.Random(0)
        for _ in range(100):
            data = [rng.randint(-100, 100) for _ in range(rng.randint(0, 50))]
            self.assertEqual(bubble_sort(data), sorted(data))


if __name__ == "__main__":
    unittest.main()
