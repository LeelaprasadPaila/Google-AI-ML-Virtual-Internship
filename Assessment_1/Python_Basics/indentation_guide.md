# Indentation in Python

Indentation is used to define the structure and scope of Python code.

Unlike languages such as C, C++, or Java that use curly braces (`{}`) or keywords (`begin`/`end`) to mark the beginning and end of code blocks (such as `if` statements, loops, and functions), Python uses leading whitespace.

## Key Rules

- **Block Grouping:** Statements with the same indentation level belong to the same block or scope.
- **Standard Convention (PEP 8):** Use **4 spaces** per indentation level.
- **Consistency:** Mixing tabs and spaces in the same file raises a `TabError`.

## Example

```python
def greet(name: str) -> None:
    if name:
        print(f"Hello, {name}!")
    else:
        print("Hello, World!")
```
