"""Print numbers from 1 to 10 using a while loop."""


def print_numbers(start: int = 1, end: int = 10) -> None:
    """Print integers from start to end inclusive using a while loop."""
    number = start
    while number <= end:
        print(number)
        number += 1


if __name__ == "__main__":
    print_numbers()
