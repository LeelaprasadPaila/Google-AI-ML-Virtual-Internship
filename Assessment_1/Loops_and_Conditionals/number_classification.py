"""Classify a number as positive, negative, or zero using if-elif-else."""


def classify_number(number: float) -> str:
    """Return whether the number is positive, negative, or zero."""
    if number > 0:
        return f"{number} is a positive number."
    if number < 0:
        return f"{number} is a negative number."
    return "The entered number is zero."


if __name__ == "__main__":
    try:
        number = float(input("Enter a number: "))
        print(classify_number(number))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
