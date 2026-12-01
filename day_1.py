import math
from collections import Counter
from pathlib import Path


def main():
    path: Path = Path() / "inputs" / "day_1.txt"
    content: str = path.read_text(encoding="utf-8")
    values: list[int] = [int(x) for x in content.split()]
    c: Counter[int] = Counter(values)
    most_common: list[tuple[int, int]] = c.most_common(3)
    most_common_product: int = math.prod([x[0] for x in most_common])

    print(f"Most common product: {most_common_product}")

    least_common: list[tuple[int, int]] = c.most_common()[::-1][:3]
    least_common_product: int = math.prod([x[0] for x in least_common])
    print(f"Least common product: {least_common_product}")


if __name__ == "__main__":
    main()
