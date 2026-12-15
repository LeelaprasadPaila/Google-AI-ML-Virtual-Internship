"""Convert distance from miles to kilometers."""

MILES_TO_KM_FACTOR = 1.60934


def miles_to_kilometers(miles: float) -> float:
    """Convert a distance in miles to kilometers."""
    return miles * MILES_TO_KM_FACTOR


if __name__ == "__main__":
    try:
        miles = float(input("Enter the distance in miles: "))
        kilometers = miles_to_kilometers(miles)
        print(f"{miles} miles is equal to {kilometers} kilometers")
    except ValueError:
        print("Invalid input. Please enter a valid numeric distance.")
