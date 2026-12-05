from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Point:
    x: int
    y: int


@dataclass
class SquareV1:
    top_left: Point
    top_right: Point
    bottom_left: Point
    bottom_right: Point

    def expand(self) -> None:
        self.top_right = Point(self.top_right.x + 1, self.top_right.y)
        self.bottom_right = Point(self.bottom_right.x + 1, self.bottom_right.y + 1)
        self.bottom_left = Point(self.bottom_left.x, self.bottom_left.y + 1)

    def canonical(self) -> frozenset[Point]:
        return frozenset(
            (self.top_left, self.top_right, self.bottom_left, self.bottom_right)
        )


@dataclass(frozen=True)
class Candidate:
    start_x: int
    start_y: int
    x_offset: int
    y_offset: int

    def calculate_corners(self) -> tuple[Point, Point, Point, Point]:
        p1 = Point(self.start_x, self.start_y)
        p2 = Point(self.start_x + self.x_offset, self.start_y + self.y_offset)
        p3 = Point(self.start_x - self.y_offset, self.start_y + self.x_offset)
        p4 = Point(p2.x - self.y_offset, p2.y + self.x_offset)
        return (p1, p2, p3, p4)


class Forest:
    def __init__(self, grid: list[str]):
        self.height = len(grid)
        self.width = len(grid[0]) if grid else 0
        self.trees: list[list[bool]] = [[c == "#" for c in row] for row in grid]

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def square_in_bounds(self, square: SquareV1) -> bool:
        return all(
            self.in_bounds(p.x, p.y)
            for p in (
                square.top_left,
                square.top_right,
                square.bottom_left,
                square.bottom_right,
            )
        )

    def is_tree(self, x: int, y: int) -> bool:
        return self.trees[y][x]

    def is_square_of_trees(self, square: SquareV1) -> bool:
        if len(square.canonical()) < 4:
            return False
        if not self.square_in_bounds(square):
            return False

        return all(
            self.is_tree(p.x, p.y)
            for p in (
                square.top_left,
                square.top_right,
                square.bottom_left,
                square.bottom_right,
            )
        )

    def run(self) -> int:
        res = 0
        for y, row in enumerate(self.trees):
            for x, cell in enumerate(row):
                if cell:
                    s = SquareV1(
                        top_left=Point(x, y),
                        top_right=Point(x, y),
                        bottom_left=Point(x, y),
                        bottom_right=Point(x, y),
                    )
                    s.expand()
                    while self.square_in_bounds(s):
                        if self.is_square_of_trees(s):
                            res += 1
                        s.expand()
        return res


def pt_1(grid: list[str]) -> int:
    f = Forest(grid)
    return f.run()


def pt_2(grid: list[str]) -> int:
    f = Forest(grid)
    tree_points = [
        Point(x, y)
        for y, row in enumerate(f.trees)
        for x, has_tree in enumerate(row)
        if has_tree
    ]

    unique_squares: set[frozenset[Point]] = set()

    for p1 in tree_points:
        for p2 in tree_points:
            if p1 == p2:
                continue
            dx = p2.x - p1.x
            dy = p2.y - p1.y
            candidate = Candidate(p1.x, p1.y, dx, dy)
            square = SquareV1(*candidate.calculate_corners())
            if f.is_square_of_trees(square):
                unique_squares.add(square.canonical())

    return len(unique_squares)


def main():
    path: Path = Path() / "inputs" / "day_3.txt"
    inputs: str = path.read_text(encoding="utf-8")
    grid: list[str] = inputs.splitlines()
    print(pt_1(grid))
    print(pt_2(grid))


if __name__ == "__main__":
    main()
