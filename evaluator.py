from stack import Stack


def apply_operator(operator, left, right=None):
    if operator == "u-":
        return -left

    if operator == "u+":
        return +left

    if operator == "+":
        return left + right

    if operator == "-":
        return left - right

    if operator == "*":
        return left * right

    if operator == "/":
        return left / right

    if operator == "^":
        return left ** right

    raise ValueError("Invalid operator")


def evaluate_postfix(postfix):
    stack = Stack()

    for token in postfix:
        if token not in ("+", "-", "*", "/", "^", "u+", "u-"):
            stack.push(float(token))

        elif token in ("u+", "u-"):
            operand = stack.pop()
            stack.push(apply_operator(token, operand))

        else:
            right = stack.pop()
            left = stack.pop()
            stack.push(apply_operator(token, left, right))

    if stack.size() != 1:
        raise ValueError("Invalid expression")

    return stack.pop()


def evaluate_prefix(prefix):
    stack = Stack()

    for token in reversed(prefix):
        if token not in ("+", "-", "*", "/", "^", "u+", "u-"):
            stack.push(float(token))

        elif token in ("u+", "u-"):
            operand = stack.pop()
            stack.push(apply_operator(token, operand))

        else:
            left = stack.pop()
            right = stack.pop()
            stack.push(apply_operator(token, left, right))

    if stack.size() != 1:
        raise ValueError("Invalid expression")

    return stack.pop()