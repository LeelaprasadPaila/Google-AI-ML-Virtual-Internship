"""Generate NumPy arrays using np.arange for even numbers and decimal steps."""

import numpy as np


def even_numbers_array() -> np.ndarray:
    """Return even numbers from 2 to 20 inclusive."""
    return np.arange(2, 21, 2)


def half_step_array() -> np.ndarray:
    """Return numbers from 1 to 10 inclusive with a step size of 0.5."""
    return np.arange(1, 10.5, 0.5)


if __name__ == "__main__":
    print(f"Array containing even numbers from 2 to 20:\n{even_numbers_array()}")
    print(f"\nArray containing numbers from 1 to 10 with a step size of 0.5:\n{half_step_array()}")
