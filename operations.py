def ADD(n):
    return n + 1


def SUB(n):
    return n - 1


def ZER(n):
    return n == 0


test = False


class Operator:
    def __init__(self, instructions, input):
        self.memory = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0, "F": 0, "G": 0, "H": 0}
        values = input.split(",")
        for i in range(len(values)):
            self.memory[chr(65 + i)] = int(values[i])
        self.instructions = instructions

    def execute(self, instructions):
        end = len(instructions)
        idx = 0

        if test:
            print(f"Initial Memory: {self.memory}")
            print(f"end in {end}")

        while idx != end:
            if test:
                print(f"Executing instruction at index {idx}")
            instruction = instructions[idx]
            data = instruction.split(" ")

            operation = data[1]
            mem_idx = data[2]
            go_to = int(data[3])
            else_go_to = int(data[4]) if len(data) > 4 else None

            if operation == "ZER":
                if ZER(self.memory[mem_idx]):
                    idx = go_to
                else:
                    idx = else_go_to
            else:
                self.memory[mem_idx] = (
                    ADD(self.memory[mem_idx])
                    if operation == "ADD"
                    else SUB(self.memory[mem_idx])
                )
                idx = go_to

    def show_result(self, data, memory_index, inputs, expect):
        for input, exp in zip(inputs, expect):
            operator = Operator(data, input)
            operator.execute(data)
            print(
                f"Input: {input} -> Output: {operator.memory[memory_index]} (ok: {exp == operator.memory[memory_index]})"
            )
            print(f"Memory: {operator.memory}")
            print("-" * 40)
