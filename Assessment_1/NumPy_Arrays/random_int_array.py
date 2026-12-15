"""Create a 2D NumPy array initialized with random integers."""

import numpy as np


def create_random_int_array(
    rows: int | str,
    cols: int | str,
    min_value: int | str = 0,
    max_value: int | str = 100,
) -> np.ndarray | str:
    """Return a 2D NumPy array of random integers in [min_value, max_value]."""
    try:
        r, c = int(rows), int(cols)
        low, high = int(min_value), int(max_value)
        return np.random.randint(low, high + 1, size=(r, c))
    except ValueError:
        return "Invalid input. Please enter valid integer values."


if __name__ == "__main__":
    rows_input = input("Enter the number of rows: ")
    cols_input = input("Enter the number of columns: ")
    min_value_input = input("Enter the minimum random integer value: ")
    max_value_input = input("Enter the maximum random integer value: ")

    result_array = create_random_int_array(
        rows_input, cols_input, min_value_input, max_value_input
    )
    if isinstance(result_array, np.ndarray):
        print(f"2D Array of random integers:\n{result_array}")
    else:
        print(result_array)
