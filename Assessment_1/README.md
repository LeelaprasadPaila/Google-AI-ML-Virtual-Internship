# Assessment 1 — Python Programming & NumPy

**Submission Date:** February 23, 2024  
**Source:** [Assessment 1.pdf](../ASSIGNMENT/Assessment%201.pdf)

This module contains clean, executable Python implementations extracted from Assessment 1, covering Python fundamentals, control flow, and numerical computing with NumPy—alongside their recorded execution outputs.

---

## 📂 Contents & Sample Outputs

### 1. Python Basics (`Python_Basics/`)

| File | Description | Sample Output |
| :--- | :--- | :--- |
| [rectangle_area.py](Python_Basics/rectangle_area.py) | Calculates the area of a rectangle from length and width. | `10, 5` → `50.0` |
| [unit_conversion.py](Python_Basics/unit_conversion.py) | Converts distances from miles to kilometers. | `100 mi` → `160.934 km` |
| [palindrome_checker.py](Python_Basics/palindrome_checker.py) | Checks whether a string is a palindrome (case/space-insensitive). | `"RADAR"` → `is a palindrome` |
| [second_largest.py](Python_Basics/second_largest.py) | Finds the second-largest integer in a user-provided list. | `[3, 5, 2, 4, 5]` → `5` |
| [set_difference.py](Python_Basics/set_difference.py) | Demonstrates set difference using `-` and `.difference()`. | `{1,2,3,4,5} - {3,4,5,6,7}` → `{1, 2}` |
| [indentation_guide.md](Python_Basics/indentation_guide.md) | Explains Python's whitespace indentation rules and scope. | — |

![Python Basics Sample Outputs](../assets/output_python_basics.png)

---

### 2. Loops & Conditionals (`Loops_and_Conditionals/`)

| File | Description | Sample Output |
| :--- | :--- | :--- |
| [while_loop_numbers.py](Loops_and_Conditionals/while_loop_numbers.py) | Prints numbers from `1` to `10` using a `while` loop. | `1` to `10` |
| [factorial_calculation.py](Loops_and_Conditionals/factorial_calculation.py) | Computes the factorial of a non-negative integer using `while`. | `5!` → `120` |
| [number_classification.py](Loops_and_Conditionals/number_classification.py) | Classifies a number as positive, negative, or zero. | `6` → `positive number` |
| [largest_of_three.py](Loops_and_Conditionals/largest_of_three.py) | Determines the largest among three numbers using conditionals. | `3, 10, 6` → `10.0` |

![Loops and Conditionals Sample Outputs](../assets/output_loops_conditionals.png)

---

### 3. NumPy Arrays (`NumPy_Arrays/`)

| File | Description | Sample Output |
| :--- | :--- | :--- |
| [ones_array.py](NumPy_Arrays/ones_array.py) | Creates a NumPy array filled with ones for a given shape. | `np.ones((r, c))` |
| [random_int_array.py](NumPy_Arrays/random_int_array.py) | Generates a 2D NumPy array of random integers within a range. | `np.random.randint(...)` |
| [linspace_example.py](NumPy_Arrays/linspace_example.py) | Generates 10 equally spaced values between `1` and `100`. | `[1., 12., ..., 100.]` |
| [arange_examples.py](NumPy_Arrays/arange_examples.py) | Generates even numbers (`2`–`20`) and `0.5`-step sequences (`1`–`10`). | `[2, 4, ..., 20]` / `[1., 1.5, ..., 10.]` |

![NumPy Arrays Sample Outputs](../assets/output_numpy_arrays.png)

---

## ▶️ Running the Scripts

```bash
pip install -r requirements.txt
python Assessment_1/Python_Basics/palindrome_checker.py
python Assessment_1/NumPy_Arrays/linspace_example.py
```
