# Infix Calculator

A Python-based mathematical expression calculator using Stack data structure.

## Features

- Convert Infix expressions to Postfix notation.
- Convert Infix expressions to Prefix notation.
- Evaluate Postfix expressions using Stack.
- Evaluate Prefix expressions using Stack.
- Support arithmetic operators: +, -, *, /, ^
- Support parentheses and operator precedence.
- Support floating-point and multi-digit numbers.

## Project Structure

- main.py: Main program.
- stack.py: Stack implementation.
- converter.py: Infix to Postfix and Prefix conversion.
- evaluator.py: Expression evaluation.

## How to Run

Make sure Python is installed.

Run the following command:

python main.py

## Example

Input:
3 + 4 * 2

Output:
Infix:   3 + 4 * 2
Postfix: 3 4 2 * +
Prefix:  + 3 * 4 2
Result:  11.0