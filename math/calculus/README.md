# Calculus

Introduction to mathematical calculus for machine learning.

## Topics

- Summation and product notation
- Series and sums of squares
- Derivatives, product rule and chain rule
- Partial and mixed partial derivatives
- Indefinite, definite and double integrals
- Polynomial differentiation and integration in Python

## Tasks

| Tasks | Topic |
| --- | --- |
| 0–3 | Summation and product notation |
| 4–8 | Derivatives and partial derivatives |
| 9 | Sum of squares without loops |
| 10 | Polynomial derivative |
| 11–16 | Integral multiple-choice questions (pending source images) |
| 17 | Polynomial integral |

Multiple-choice answer files contain only the answer number followed by a newline. Python scripts use documented functions and no external imports.

## Requirements

- Ubuntu 20.04 LTS
- Python 3.9
- pycodestyle 2.11.1

Run examples from this directory:

```bash
python3 -c "print(__import__('9-sum_total').summation_i_squared(5))"
python3 -c "print(__import__('10-matisse').poly_derivative([5, 3, 0, 1]))"
python3 -c "print(__import__('17-integrate').poly_integral([5, 3, 0, 1]))"
pycodestyle *.py
```
