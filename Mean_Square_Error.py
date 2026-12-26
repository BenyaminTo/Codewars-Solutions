def solution(array_a, array_b):
    difPow2 = []
    for i in range(len(array_a)):
        difPow2.append((array_a[i] - array_b[i]) ** 2)

    return sum(difPow2) / len(array_a)

#########################################################################################
if __name__ == "__main__":
    import unittest

    class MeanSquareErrorTests(unittest.TestCase):
        def test_equal_arrays(self):
            self.assertEqual(solution([1, 2, 3], [1, 2, 3]), 0)

        def test_positive_and_negative_differences(self):
            self.assertAlmostEqual(solution([-1, -2, -3], [1, 2, 3]), 56 / 3)

        def test_mixed_values(self):
            self.assertEqual(solution([10, 20, 10, 2], [10, 25, 5, -2]), 16.5)

        def test_decimal_values(self):
            self.assertEqual(solution([1.5, 2.5], [0.5, 1.5]), 1)

        def test_result_is_symmetric(self):
            array_a = [1, 2, 3]
            array_b = [4, 5, 6]

            self.assertEqual(solution(array_a, array_b), solution(array_b, array_a))
            self.assertEqual(solution(array_a, array_b), 9)

    unittest.main()
