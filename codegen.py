class CodeGenerator:
    def __init__(self):
        self.temp_count = 0
        self.code = []

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def generate(self, expression):
        """
        Generate Three Address Code for a simple expression
        Example input: a = b + c * d
        """

        lhs, rhs = expression.split("=")
        lhs = lhs.strip()
        rhs = rhs.strip()

        tokens = rhs.split()

        stack = []

        # Operator precedence
        precedence = {"*": 2, "/": 2, "+": 1, "-": 1}

        # Convert infix to postfix (Shunting Yard)
        output = []
        ops = []

        for token in tokens:
            if token.isalnum():
                output.append(token)
            elif token in precedence:
                while ops and precedence.get(ops[-1], 0) >= precedence[token]:
                    output.append(ops.pop())
                ops.append(token)

        while ops:
            output.append(ops.pop())

        # Generate TAC from postfix
        for token in output:
            if token.isalnum():
                stack.append(token)
            else:
                op2 = stack.pop()
                op1 = stack.pop()
                temp = self.new_temp()
                self.code.append(f"{temp} = {op1} {token} {op2}")
                stack.append(temp)

        # Final assignment
        self.code.append(f"{lhs} = {stack.pop()}")

    def display(self):
        print("\nThree Address Code:\n")
        for line in self.code:
            print(line)


if __name__ == "__main__":
    cg = CodeGenerator()

    expr = input("Enter expression (e.g., a = b + c * d): ")
    cg.generate(expr)

    cg.display()