from collections.abc import Iterator
from enum import Enum
from itertools import cycle
from pathlib import Path


class Waypoints(Enum):
    RED = "r"
    ORANGE = "o"
    YELLOW = "y"
    GREEN = "g"
    BLUE = "b"
    VIOLET = "v"


def parse_waypoints(values: str) -> Iterator[str]:
    yield from values


def cycle_waypoints() -> Iterator[tuple[int, Waypoints]]:
    yield from enumerate(cycle(Waypoints))


def main():
    path: Path = Path() / "inputs" / "day_2.txt"
    inputs: str = path.read_text(encoding="utf-8")

    waypoint_instruction = parse_waypoints(inputs)
    target_waypoint = next(waypoint_instruction, None)

    for i, waypoint in cycle_waypoints():
        if waypoint.value == target_waypoint and i != 0:
            # We're only interested in
            # the next waypoint
            target_waypoint = next(waypoint_instruction, None)
            if target_waypoint is None:
                return i

    return -1


if __name__ == "__main__":
    res = main()
    print(res)
