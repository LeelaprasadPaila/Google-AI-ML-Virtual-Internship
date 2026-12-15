"""Find the second-largest element in a list of numbers."""


def second_largest_element(items: list[int]) -> int | str:
    """Return the second-largest element in a list, or an error message if < 2 items."""
    if len(items) < 2:
        return "List must have at least two elements."
    sorted_list = sorted(items, reverse=True)
    return sorted_list[1]


if __name__ == "__main__":
    try:
        input_list = [int(x) for x in input("Enter elements of the list separated by space: ").split()]
        result = second_largest_element(input_list)
        print(f"The second largest element in the list is: {result}")
    except ValueError:
        print("Invalid input. Please enter a list of integers.")
