"""Generate an array of 10 equally spaced values between 1 and 100 using np.linspace."""

import numpy as np


def generate_linspace_array(start: float = 1, stop: float = 100, num: int = 10) -> np.ndarray:
    """Return `num` evenly spaced samples over [start, stop]."""
    return np.linspace(start, stop, num)


if __name__ == "__main__":
    result_array = generate_linspace_array()
    print(f"Array of 10 equally spaced values between 1 and 100:\n{result_array}")
