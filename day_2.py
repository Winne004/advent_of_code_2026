from collections.abc import Iterator, Sequence
from dataclasses import dataclass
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


SCORE_MAP: dict[str, int] = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


@dataclass(order=True)
class WaypointValue:
    number: int
    colour: Waypoints


def parse_waypoints(values: Sequence) -> Iterator[str]:
    yield from values


def cycle_waypoints() -> Iterator[tuple[int, Waypoints]]:
    yield from enumerate(cycle(Waypoints))


def pt_1(inputs: Sequence) -> int:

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


def pt_2(inputs: str) -> int:
    reference_values: list[WaypointValue] = [
        WaypointValue(
            number=SCORE_MAP[waypoint],
            colour=Waypoints(waypoint),
        )
        for waypoint in parse_waypoints(inputs)
    ]
    reference_values.sort(reverse=True)
    input: list[str] = [waypoint.colour.value for waypoint in reference_values]
    return pt_1(input)


def main():
    path: Path = Path() / "inputs" / "day_2.txt"
    inputs: str = path.read_text(encoding="utf-8")

    print(pt_1(inputs))

    print(pt_2(inputs))


if __name__ == "__main__":
    res = main()
