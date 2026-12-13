# Numerical Method Solver

A Python GUI application for solving non-linear equations using various numerical methods. Built with Tkinter for a university Numerical Analysis course.

## Features

Implements **5 root-finding methods**:
- **Bisection Method** — Reliable bracketing method with guaranteed convergence
- **Newton-Raphson Method** — Fast quadratic convergence (requires derivative)
- **False Position (Regula Falsi) Method** — Improved bracketing with linear interpolation
- **Secant Method** — Derivative-free alternative to Newton-Raphson
- **Fixed Point Iteration Method** — Iterative approach using g(x) = x transformation

## Requirements

- Python 3.7+
- Tkinter (included with standard Python)

## Installation

```bash
git clone https://github.com/Ashraf595/numerical-method-solver.git
cd numerical-method-solver
```

## Usage

```bash
python main.py
```

The GUI provides:
- **Calculator-style input** for equations (supports `sin()`, `cos()`, `**` for power, `E` for exponential)
- **Method selection** via dropdown
- **Configurable tolerance** and maximum iterations
- **Real-time results table** showing iterations, approximations, and error
- **Execution time** measurement

## Supported Functions

| Symbol | Meaning |
|--------|---------|
| `**` | Power (e.g., `x**2`) |
| `sin()` | Sine |
| `cos()` | Cosine |
| `E` | Exponential (e) |
| `+`, `-`, `*`, `/` | Basic arithmetic |

## Example

Find the root of `x**3 - x - 2 = 0` using Bisection Method:
1. Enter equation: `x**3 - x - 2`
2. Select "Bisection Method"
3. Set initial guesses: `a = 1`, `b = 2`
4. Set tolerance: `0.00001`
5. Click "Show Results"

## Project Structure

```
numerical-method-solver/
├── main.py              # GUI application entry point
├── BisectionMethod.py   # Bisection implementation
├── NewtonRaphson.py     # Newton-Raphson implementation
├── falseposition.py     # False Position implementation
├── secant.py            # Secant method implementation
├── fixedpoint.py        # Fixed Point Iteration implementation
└── README.md
```

## Educational Context

Developed as a group project for **Numerical Analysis** coursework (Group 8). Demonstrates practical implementation of root-finding algorithms with a user-friendly interface.

## License

MIT License — see [LICENSE](LICENSE) for details.

## Author

[Ashraf595](https://github.com/Ashraf595)