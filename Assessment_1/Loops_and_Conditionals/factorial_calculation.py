"""Calculate the factorial of a non-negative integer using a while loop."""


def calculate_factorial(number: int) -> int | str:
    """Return the factorial of number, or an error message for negative inputs."""
    if number < 0:
        return "Factorial is undefined for negative numbers."
    if number in (0, 1):
        return 1

    factorial = 1
    while number > 1:
        factorial *= number
        number -= 1
    return factorial


if __name__ == "__main__":
    try:
        user_input = int(input("Enter a number to calculate its factorial: "))
        result = calculate_factorial(user_input)
        print(f"The factorial of {user_input} is: {result}")
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
