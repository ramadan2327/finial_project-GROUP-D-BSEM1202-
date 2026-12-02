class Stack:
    """A simple stack: Last-In-First-Out (LIFO)."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """Add an item to the top of the stack."""
        self.items.append(item)

    def pop(self):
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack")
        return self.items.pop()

    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Cannot peek at an empty stack")
        return self.items[-1]

    def is_empty(self):
        """Return True if the stack has no items."""
        return len(self.items) == 0


def precedence(op):
    """Return how strongly an operator binds. Higher = goes first."""
    if op == '+' or op == '-':
        return 1
    if op == '*' or op == '/':
        return 2
    return 0   # for '(' and anything else


def apply_operation(numbers, operators):
    """Do one calculation: pop an operator and two numbers, push the result."""
    op = operators.pop()
    right = numbers.pop()   # first pop = RIGHT side
    left = numbers.pop()    # second pop = LEFT side

    if op == '+':
        result = left + right
    elif op == '-':
        result = left - right
    elif op == '*':
        result = left * right
    elif op == '/':
        if right == 0:
            raise ZeroDivisionError("Division by zero")
        result = left / right

    numbers.push(result)


def evaluate(expression):
    """Evaluate one math expression using two stacks."""
    numbers = Stack()
    operators = Stack()
    i = 0

    while i < len(expression):
        ch = expression[i]

        # Skip spaces
        if ch == ' ':
            i += 1
            continue

        # Rule 1: a number -> read all its digits, then push
        if ch.isdigit() or ch == '.':
            start = i
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                i += 1
            numbers.push(float(expression[start:i]))
            continue

        # Rule 3: opening bracket -> push
        if ch == '(':
            operators.push(ch)

        # Rule 4: closing bracket -> calculate until we find '('
        elif ch == ')':
            while not operators.is_empty() and operators.peek() != '(':
                apply_operation(numbers, operators)
            if operators.is_empty():
                raise ValueError("Mismatched brackets")
            operators.pop()   # remove the '('

        # Rule 2: an operator -> calculate anything of equal/higher rank first
        elif ch in '+-*/':
            while (not operators.is_empty()
                   and precedence(operators.peek()) >= precedence(ch)):
                apply_operation(numbers, operators)
            operators.push(ch)

        else:
            raise ValueError(f"Invalid character: {ch}")

        i += 1

    # Rule 5: end of expression -> calculate everything left
    while not operators.is_empty():
        if operators.peek() == '(':
            raise ValueError("Mismatched brackets")
        apply_operation(numbers, operators)

    return numbers.pop()

def format_result(value):
    """Show 13.0 as 13, but keep 3.5 as 3.5."""
    if value == int(value):
        return str(int(value))
    return str(value)
def process_file(input_path, output_path):
    """Read expressions from input_path, write results to output_path."""
    with open(input_path, "r") as infile:
        lines = infile.read().splitlines()

    output_lines = []

    for line in lines:
        text = line.strip()

        # Separator line (only dashes) -> copy it as it is
        if text != "" and set(text) == {"-"}:
            output_lines.append(text)

        # Blank line -> keep it blank
        elif text == "":
            output_lines.append("")

        # Otherwise it is an expression -> evaluate it
        else:
            try:
                result = evaluate(text)
                output_lines.append(format_result(result))
            except (ValueError, ZeroDivisionError, IndexError) as e:
                output_lines.append("Error: " + str(e))

    with open(output_path, "w") as outfile:
        outfile.write("\n".join(output_lines) + "\n")

    print("Done. Results written to", output_path)


# ---------- RUN THE PROGRAM ----------
process_file("input.txt", "output.txt")