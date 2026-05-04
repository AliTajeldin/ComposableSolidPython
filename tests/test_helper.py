import unittest
from csp.helper import rel_points_to_abs

class TestHelper(unittest.TestCase):
    def test_rel_points_to_abs_basic_relative(self):
        """Test basic relative point accumulation."""
        points = [(1, 2), (3, 4), (5, 6)]
        result = rel_points_to_abs(points)
        expected = [(1, 2), (4, 6), (9, 12)]
        self.assertEqual(result, expected)

    def test_rel_points_to_abs_with_none_reset(self):
        """Test that None resets the current position."""
        points = [(1, 2), (1, 1), None, (3, 4)]
        result = rel_points_to_abs(points)
        expected = [(1, 2), (2, 3), (3, 4)]
        self.assertEqual(result, expected)

    def test_rel_points_to_abs_multiple_none(self):
        """Test multiple None values resetting position."""
        points = [(1, 2), None, (3, 4), None, (5, 6)]
        result = rel_points_to_abs(points)
        expected = [(1, 2), (3, 4), (5, 6)]
        self.assertEqual(result, expected)

    def test_rel_points_to_abs_empty_sequence(self):
        """Test empty input sequence."""
        points = []
        result = rel_points_to_abs(points)
        expected = []
        self.assertEqual(result, expected)

    def test_rel_points_to_abs_only_none(self):
        """Test sequence with only None."""
        points = [None, None]
        result = rel_points_to_abs(points)
        expected = []
        self.assertEqual(result, expected)

if __name__ == "__main__":
    unittest.main()