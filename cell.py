from graphics import Line, Point, Window


class Cell:
    def __init__(self, window: Window = None):  # type: ignore
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.visited = False
        self.__x1 = -1
        self.__y1 = -1
        self.__x2 = -1
        self.__y2 = -1
        self.__window = window

    def __draw_white(self, newX1: int, newY1: int, newX2: int, newY2: int):
        if self.__window is None:
            return
        self.__window.draw_line(
            Line(Point(newX1, newY1), Point(newX2, newY2)), "#d9d9d9"
        )

    def draw(self, newX1: int, newY1: int, newX2: int, newY2: int):
        self.__x1 = newX1
        self.__y1 = newY1
        self.__x2 = newX2
        self.__y2 = newY2

        if self.__window is None:
            return

        if self.has_left_wall:
            self.__window.draw_line(
                Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2)), "black"
            )
        else:
            self.__draw_white(self.__x1, self.__y1, self.__x1, self.__y2)
        if self.has_right_wall:
            self.__window.draw_line(
                Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2)), "black"
            )
        else:
            self.__draw_white(self.__x2, self.__y1, self.__x2, self.__y2)
        if self.has_top_wall:
            self.__window.draw_line(
                Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1)), "black"
            )
        else:
            self.__draw_white(self.__x1, self.__y1, self.__x2, self.__y1)
        if self.has_bottom_wall:
            self.__window.draw_line(
                Line(Point(self.__x1, self.__y2), Point(self.__x2, self.__y2)), "black"
            )
        else:
            self.__draw_white(self.__x1, self.__y2, self.__x2, self.__y2)

    def draw_move(self, to_cell, undo: bool = False):
        if self.__window is None:
            return
        color: str = "red" if not undo else "gray"
        self.__window.draw_line(
            Line(
                Point((self.__x1 + self.__x2) // 2, (self.__y1 + self.__y2) // 2),
                Point(
                    (to_cell.__x1 + to_cell.__x2) // 2,
                    (to_cell.__y1 + to_cell.__y2) // 2,
                ),
            ),
            color,
        )
