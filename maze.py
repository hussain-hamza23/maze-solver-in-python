from cell import Cell
from graphics import Window
import time
import random


class Maze:
    def __init__(
        self,
        x1: int,
        y1: int,
        num_rows: int,
        num_cols: int,
        cell_size_x: int,
        cell_size_y: int,
        win: Window = None,  # type: ignore
        seed: int = None,  # type: ignore
    ):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__window = win

        self.__cells: list[list[Cell]] = []
        self.__create_cells()
        self.__break_entrance_and_exit()
        if seed is not None:
            random.seed(seed)
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()

    def __create_cells(self) -> None:
        self.__cells = [
            [Cell(self.__window) for j in range(self.__num_rows)]
            for i in range(self.__num_cols)
        ]

        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)

    def __draw_cell(self, i: int, j: int) -> None:
        start_x: int = self.__x1 + i * self.__cell_size_x
        start_y: int = self.__y1 + j * self.__cell_size_y
        self.__cells[i][j].draw(
            start_x, start_y, start_x + self.__cell_size_x, start_y + self.__cell_size_y
        )
        self.__animate()

    def __animate(self) -> None:
        if self.__window is None:
            return
        self.__window.redraw()
        time.sleep(0.05)

    def __break_entrance_and_exit(self) -> None:
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)

    def __break_walls_r(self, i: int, j: int):
        self.__cells[i][j].visited = True

        while True:
            directions = []
            if i > 0 and not self.__cells[i - 1][j].visited:
                # left cell
                directions.append((i - 1, j))
            if i < self.__num_cols - 1 and not self.__cells[i + 1][j].visited:
                # right cell
                directions.append((i + 1, j))
            if j > 0 and not self.__cells[i][j - 1].visited:
                # top cell
                directions.append((i, j - 1))
            if j < self.__num_rows - 1 and not self.__cells[i][j + 1].visited:
                # bottom cell
                directions.append((i, j + 1))

            if len(directions) == 0:
                self.__draw_cell(i, j)
                return

            next_cell = directions[random.randrange(0, len(directions))]

            if next_cell[0] == i - 1:
                # left cell
                self.__cells[i][j].has_left_wall = False
                self.__cells[i - 1][j].has_right_wall = False
            elif next_cell[0] == i + 1:
                # right cell
                self.__cells[i][j].has_right_wall = False
                self.__cells[i + 1][j].has_left_wall = False
            elif next_cell[1] == j - 1:
                # top cell
                self.__cells[i][j].has_top_wall = False
                self.__cells[i][j - 1].has_bottom_wall = False
            elif next_cell[1] == j + 1:
                # bottom cell
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[i][j + 1].has_top_wall = False

            self.__break_walls_r(next_cell[0], next_cell[1])

    def __reset_cells_visited(self) -> None:
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__cells[i][j].visited = False

    def __solve_r(self, i: int, j: int) -> bool:
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True
        self.__animate()
        self.__cells[i][j].visited = True
        if not self.__cells[i][j].has_left_wall and not self.__cells[i - 1][j].visited:
            self.__cells[i][j].draw_move(self.__cells[i - 1][j])
            if self.__solve_r(i - 1, j):
                return True
            self.__cells[i][j].draw_move(self.__cells[i - 1][j], undo=True)
        if not self.__cells[i][j].has_right_wall and not self.__cells[i + 1][j].visited:
            self.__cells[i][j].draw_move(self.__cells[i + 1][j])
            if self.__solve_r(i + 1, j):
                return True
            self.__cells[i][j].draw_move(self.__cells[i + 1][j], undo=True)
        if not self.__cells[i][j].has_top_wall and not self.__cells[i][j - 1].visited:
            self.__cells[i][j].draw_move(self.__cells[i][j - 1])
            if self.__solve_r(i, j - 1):
                return True
            self.__cells[i][j].draw_move(self.__cells[i][j - 1], undo=True)
        if (
            not self.__cells[i][j].has_bottom_wall
            and not self.__cells[i][j + 1].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i][j + 1])
            if self.__solve_r(i, j + 1):
                return True
            self.__cells[i][j].draw_move(self.__cells[i][j + 1], undo=True)
        return False

    def solve(self) -> bool:
        return self.__solve_r(0, 0)
