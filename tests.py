import time
import unittest
from maze import Maze


class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),  # type: ignore
            num_cols,
            f"Expected {num_cols} columns, got {len(m1._Maze__cells)}",  # type: ignore
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),  # type: ignore
            num_rows,
            f"Expected {num_rows} rows, got {len(m1._Maze__cells[0])}",  # type: ignore
        )

    def test_maze_draw_cell(self):
        m1 = Maze(0, 0, 1, 1, 10, 10)
        m1._Maze__draw_cell(0, 0)  # type: ignore
        cell = m1._Maze__cells[0][0]  # type: ignore
        self.assertEqual(cell._Cell__x1, 0)  # type: ignore
        self.assertEqual(cell._Cell__y1, 0)  # type: ignore
        self.assertEqual(cell._Cell__x2, 10)  # type: ignore
        self.assertEqual(cell._Cell__y2, 10)  # type: ignore

    def test_maze_animate_no_window(self):
        m1 = Maze(0, 0, 1, 1, 10, 10)
        start_time = time.time()  # type: ignore
        m1._Maze__animate()  # type: ignore
        end_time = time.time()  # type: ignore
        self.assertLess(
            end_time - start_time,
            0.1,
            "Animate should return immediately if no window is set",
        )

    def test_maze_break_entrance_and_exit(self):
        num_cols = 5
        num_rows = 5
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        m1._Maze__break_entrance_and_exit()  # type: ignore
        entrance_cell = m1._Maze__cells[0][0]  # type: ignore
        exit_cell = m1._Maze__cells[num_cols - 1][num_rows - 1]  # type: ignore
        self.assertFalse(
            entrance_cell.has_top_wall,
            "Entrance cell should have top wall removed",
        )
        self.assertFalse(
            exit_cell.has_bottom_wall,
            "Exit cell should have bottom wall removed",
        )

    def test_reset_cells_visited(self):
        num_cols = 5
        num_rows = 5
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        for i in range(num_cols):
            for j in range(num_rows):
                m1._Maze__cells[i][j].visited = True  # type: ignore
        m1._Maze__reset_cells_visited()  # type: ignore
        for i in range(num_cols):
            for j in range(num_rows):
                self.assertFalse(
                    m1._Maze__cells[i][j].visited,  # type: ignore
                    f"Cell ({i}, {j}) should be reset to not visited",
                )


if __name__ == "__main__":
    unittest.main()
