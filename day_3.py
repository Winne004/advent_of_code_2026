from dataclasses import dataclass
from pathlib import Path


@dataclass
class Square:
    top_left: tuple[int, int]
    top_right: tuple[int, int]
    bottom_left: tuple[int, int]
    bottom_right: tuple[int, int]

    def expand(self) -> None:
        self.top_right: tuple[int, int] = (self.top_right[0], self.top_right[1] + 1)
        self.bottom_right: tuple[int, int] = (
            self.bottom_right[0] + 1,
            self.bottom_right[1] + 1,
        )
        self.bottom_left: tuple[int, int] = (
            self.bottom_left[0] + 1,
            self.bottom_left[1],
        )


class Forest:
    def __init__(self, grid: list[str]):

        self.height = len(grid)
        self.width = len(grid[0])
        self.trees: list[list[bool]] = [[c == "#" for c in row] for row in grid]

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def square_in_bounds(self, square: Square) -> bool:
        x1, y1 = square.top_left
        x2, y2 = square.top_right
        x3, y3 = square.bottom_left
        x4, y4 = square.bottom_right

        return (
            self.in_bounds(x1, y1)
            and self.in_bounds(x2, y2)
            and self.in_bounds(x3, y3)
            and self.in_bounds(x4, y4)
        )

    def is_tree(self, x: int, y: int) -> bool:

        return self.trees[y][x]

    def is_square_of_trees(self, square: Square) -> bool:
        x1, y1 = square.top_left
        x2, y2 = square.top_right
        x3, y3 = square.bottom_left
        x4, y4 = square.bottom_right

        return (
            self.is_tree(x1, y1)
            and self.is_tree(x2, y2)
            and self.is_tree(x3, y3)
            and self.is_tree(x4, y4)
        )

    def run(self):
        res = 0
        for y, row in enumerate(self.trees):
            for x, cell in enumerate(row):
                if cell:
                    s = Square(
                        top_left=(x, y),
                        top_right=(x, y),
                        bottom_left=(x, y),
                        bottom_right=(x, y),
                    )
                    s.expand()
                    while self.square_in_bounds(s):
                        if self.is_square_of_trees(s):
                            res += 1
                        s.expand()
        return res


def pt_1(grid: list[str]):
    f = Forest(grid)
    return f.run()


def main():
    path: Path = Path() / "inputs" / "day_3.txt"
    inputs: str = path.read_text(encoding="utf-8")
    grid: list[str] = inputs.splitlines()
    print(grid)
    return pt_1(grid)


if __name__ == "__main__":
    res = main()
    print(res)
