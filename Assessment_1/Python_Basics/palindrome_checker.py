"""Check whether a given string is a palindrome."""


def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome (ignoring spaces and case)."""
    normalized = text.replace(" ", "").lower()
    return normalized == normalized[::-1]


if __name__ == "__main__":
    input_string = input("Enter a string: ")
    if is_palindrome(input_string):
        print(f"{input_string} is a palindrome.")
    else:
        print(f"{input_string} is not a palindrome.")
