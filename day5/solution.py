# I will try to map each instruction to a function that will perform the
# corresponding operation on a stack of numbers. The stack will be represented
# as a list, and the functions will manipulate this list according to the
# instructions


def map_instruction_to_function(instruction: str):
    if instruction.isdigit():
        return lambda stack: stack.append(int(instruction)) if len(stack) <= 3 else None
    elif instruction.startswith("*"):
        multiplier = int(instruction[1:])
        return lambda stack: multiply(stack, multiplier)
    elif instruction.startswith("/"):
        divisor = int(instruction[1:])
        return lambda stack: divide(stack, divisor)
    elif "->" in instruction:
        old, new = instruction.split("->")
        return lambda stack: replace(stack, old, new)
    elif instruction == "bksp":
        return lambda stack: stack.pop() if stack else None
    elif instruction == "oct":
        return lambda stack: convert_to_octal(stack)


def multiply(stack: list[int], multiplier: int):
    element = list_to_int(stack) * multiplier
    if element > 9999:
        return
    stack.clear()
    stack.extend(int_to_list(element))


def list_to_int(stack: list[int]) -> int:
    return int("".join(map(str, stack))) if stack else 0


def int_to_list(num: int) -> list[int]:
    return [int(digit) for digit in str(num)] if num != 0 else [0]


def divide(stack: list[int], divisor: int):
    element = list_to_int(stack) // divisor
    stack.clear()
    stack.extend(int_to_list(element))


def convert_to_octal(stack: list[int]):
    element = list_to_int(stack)
    octal_value = oct(element)[2:]  # Convert to octal and remove '0o' prefix
    if int(octal_value) > 9999:  # Check if the octal value exceeds 4 digits
        return
    stack.clear()
    stack.extend(int_to_list(int(octal_value)))  # Convert octal string back to


def replace(stack: list[int], old, new):
    # This function will replace all instances of old value with the new value in the stack
    old = int(old)
    new = int(new)
    for i in range(len(stack)):
        if stack[i] == old:
            stack[i] = new


def press(stack: list[int], instruction: str) -> list[int]:
    # make a copy of the stack to avoid modifying the original stack
    new_stack = stack.copy()
    map_instruction_to_function(instruction)(new_stack)
    # Ensure the stack is in the correct format (no leading zeros)
    return int_to_list(list_to_int(new_stack))


def part1(instructions: list[str], max_presses: int = 3) -> int:
    unique_numbers = set()

    # here we will take all the combinaisons of the instructions with limit of 3
    def apply_instructions(stack: list[int], presses: int):
        if presses >= max_presses:
            return
        for instruction in instructions:
            new_stack = press(stack, instruction)
            unique_numbers.add(list_to_int(new_stack))
            apply_instructions(new_stack, presses + 1)

    apply_instructions([0], 0)
    return sum(unique_numbers)


def part2(instructions: list[str]) -> int:
    seen = {0}
    to_explore = [[0]]
    # here the recursion wont work because we need to explore all the possibilities
    while to_explore:
        current_stack = to_explore.pop()
        for instruction in instructions:
            new_stack = press(current_stack, instruction)
            new_number = list_to_int(new_stack)
            if new_number not in seen:
                seen.add(new_number)
                to_explore.append(new_stack)
    return sum(seen)


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input = f.read().strip()
        instructions = [token.strip("[]") for token in input.split()]
        print(part1(instructions))
        print(part2(instructions))
