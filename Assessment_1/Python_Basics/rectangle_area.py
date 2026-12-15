"""Calculate the area of a rectangle given its length and width."""


def calculate_rectangle_area(length: float, width: float) -> float:
    """Return the area of a rectangle."""
    return length * width


if __name__ == "__main__":
    try:
        length = float(input("Enter the length of the rectangle: "))
        width = float(input("Enter the width of the rectangle: "))
        area = calculate_rectangle_area(length, width)
        print(f"The area of the rectangle with length {length} and width {width} is: {area}")
    except ValueError:
        print("Invalid input. Please enter valid numeric values.")
