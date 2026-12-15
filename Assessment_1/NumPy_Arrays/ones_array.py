"""Create a NumPy array filled with ones of a given shape."""

import numpy as np


def create_ones_array(shape: str | tuple[int, ...]) -> np.ndarray | str:
    """Return a NumPy ones array for the given shape, or an error message."""
    try:
        if isinstance(shape, str):
            parsed_shape = tuple(int(dim.strip()) for dim in shape.split(",") if dim.strip())
        else:
            parsed_shape = tuple(map(int, shape))
        if not parsed_shape:
            raise ValueError("Empty shape")
        return np.ones(parsed_shape)
    except ValueError:
        return "Invalid shape. Please enter valid dimensions as comma-separated integers."


if __name__ == "__main__":
    shape_input = input("Enter the shape of the array (comma-separated values, e.g. 2,3): ")
    result_array = create_ones_array(shape_input)
    if isinstance(result_array, np.ndarray):
        print(f"Array of ones with shape {result_array.shape}:\n{result_array}")
    else:
        print(result_array)
