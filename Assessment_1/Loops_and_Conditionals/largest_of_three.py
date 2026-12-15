"""Determine the largest among three numbers using conditional statements."""


def find_largest(num1: float, num2: float, num3: float) -> float:
    """Return the largest of three numbers."""
    if num1 >= num2 and num1 >= num3:
        return num1
    if num2 >= num1 and num2 >= num3:
        return num2
    return num3


if __name__ == "__main__":
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        num3 = float(input("Enter the third number: "))
        largest = find_largest(num1, num2, num3)
        print(f"The largest number among {num1}, {num2}, and {num3} is: {largest}")
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
