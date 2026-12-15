"""Perform set difference operations using both `-` and `.difference()`."""


def set_difference(set1: set, set2: set) -> tuple[set, set]:
    """Return the set difference (set1 - set2) using operator and method."""
    difference_operator = set1 - set2
    difference_method = set1.difference(set2)
    return difference_operator, difference_method


if __name__ == "__main__":
    set_a = {1, 2, 3, 4, 5}
    set_b = {3, 4, 5, 6, 7}

    result_operator, result_method = set_difference(set_a, set_b)
    print(f"Set Difference using - operator: {result_operator}")
    print(f"Set Difference using difference() method: {result_method}")
