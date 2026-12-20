from converter import infix_to_postfix, infix_to_prefix
from evaluator import evaluate_postfix, evaluate_prefix


def main():
    print("Infix Calculator")
    print("----------------")

    expression = input("Enter an infix expression: ")

    try:
        postfix = infix_to_postfix(expression)
        prefix = infix_to_prefix(expression)

        postfix_result = evaluate_postfix(postfix)
        prefix_result = evaluate_prefix(prefix)

        print("\nResults:")
        print("Infix:  ", expression)
        print("Postfix:", " ".join(postfix))
        print("Prefix: ", " ".join(prefix))
        print("Result: ", postfix_result)

        if postfix_result != prefix_result:
            print("Warning: Evaluation results do not match!")

    except (ValueError, IndexError, ZeroDivisionError, OverflowError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()