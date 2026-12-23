from langchain_core.tools import tool


@tool
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers.

    Args:
        a: First number.
        b: Second number.
    """
    print(f"Executing multiplication: {a} * {b}")

    return a * b


@tool
def add(a: float, b: float) -> float:
    """
    Add two numbers.

    Args:
        a: First number.
        b: Second number.
    """
    print(f"Executing addition: {a} + {b}")

    return a + b