from itertools import product
from pathlib import Path


def perform_instruction(instruction: str, value: int) -> str:

    if "*" in instruction:
        instruction = instruction[1:]
        return str(int(instruction) * value)

    if "/" in instruction:
        value = int(value) // int(instruction[1:])
        return str(value)

    if "->" in instruction:
        parts = instruction.split("->")
        return str(value).replace(parts[0].strip(), parts[1].strip()).strip()

    if instruction == "oct":
        return oct(value)[2:]

    if instruction == "bksp":
        if len(str(value)) == 1:
            return "0"
        return str(value)[:-1]

    if value == 0:
        return instruction
    return str(value) + instruction


def pt_1(instructions: str) -> int:
    parsed_instructions = [
        instr.strip("[").strip("]") for instr in instructions.split()
    ]
    result = set()

    for instruction_permutation in product(parsed_instructions, repeat=3):
        value = 0
        for instr in instruction_permutation:
            value = perform_instruction(instr, int(value))
        result.add(int(value))
    return sum(result)


def main() -> None:
    path = Path("inputs") / "day_5.txt"
    instructions = path.read_text(encoding="utf-8")
    print(pt_1(instructions))


if __name__ == "__main__":
    main()
