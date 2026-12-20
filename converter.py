import re
from stack import Stack


PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "u+": 3,
    "u-": 3,
    "^": 4
}

RIGHT_ASSOCIATIVE = {"^", "u+", "u-"}


def tokenize(expression):
    pattern = r"\d+(?:\.\d+)?|[()+\-*/^]"
    tokens = re.findall(pattern, expression.replace(" ", ""))

    if "".join(tokens) != expression.replace(" ", ""):
        raise ValueError("Invalid expression")

    result = []
    previous = None

    for token in tokens:
        if token in ("+", "-"):
            if previous is None or previous in ("(", "+", "-", "*", "/", "^", "u+", "u-"):
                token = "u" + token

        result.append(token)
        previous = token

    return result


def infix_to_postfix(expression):
    tokens = tokenize(expression)
    stack = Stack()
    output = []

    for token in tokens:
        if re.fullmatch(r"\d+(?:\.\d+)?", token):
            output.append(token)

        elif token == "(":
            stack.push(token)

        elif token == ")":
            while not stack.is_empty() and stack.peek() != "(":
                output.append(stack.pop())

            if stack.is_empty():
                raise ValueError("Mismatched parentheses")

            stack.pop()

        else:
            while not stack.is_empty() and stack.peek() != "(":
                top = stack.peek()

                if (
                    PRECEDENCE[top] > PRECEDENCE[token]
                    or (
                        PRECEDENCE[top] == PRECEDENCE[token]
                        and token not in RIGHT_ASSOCIATIVE
                    )
                ):
                    output.append(stack.pop())
                else:
                    break

            stack.push(token)

    while not stack.is_empty():
        token = stack.pop()

        if token == "(":
            raise ValueError("Mismatched parentheses")

        output.append(token)

    return output


def postfix_to_prefix(postfix):
    stack = Stack()

    for token in postfix:
        if token not in PRECEDENCE:
            stack.push([token])

        elif token in ("u+", "u-"):
            operand = stack.pop()
            stack.push([token] + operand)

        else:
            right = stack.pop()
            left = stack.pop()
            stack.push([token] + left + right)

    if stack.size() != 1:
        raise ValueError("Invalid expression")

    return stack.pop()


def infix_to_prefix(expression):
    postfix = infix_to_postfix(expression)
    return postfix_to_prefix(postfix)