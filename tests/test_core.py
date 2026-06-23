import unittest

from game_of_life.core import (
    compute_next_generation,
    count_live_neighbors,
    create_empty_grid,
    format_grid,
)


class TestCoreTemplate(unittest.TestCase):
    def test_create_empty_grid_dimensions(self):
        grid = create_empty_grid(3, 4)
        self.assertEqual(3, len(grid))
        self.assertEqual(4, len(grid[0]))
        self.assertTrue(all(cell == 0 for row in grid for cell in row))

    def test_count_live_neighbors_counts_adjacent_cells(self):
        grid = [
            [0, 1, 0],
            [1, 1, 0],
            [0, 0, 1],
        ]
        self.assertEqual(3, count_live_neighbors(grid, 1, 1))

    def test_format_grid_uses_display_characters(self):
        grid = [[1, 0], [0, 1]]
        rendered = format_grid(grid, alive="X", dead="-")
        self.assertEqual("X -\n- X", rendered)

    def test_compute_next_generation_requires_learner_logic(self):
        with self.assertRaises(NotImplementedError):
            compute_next_generation([[0]])


if __name__ == "__main__":
    unittest.main()
