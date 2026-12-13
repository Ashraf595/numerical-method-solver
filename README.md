# Numerical Methods Solver

An interactive Streamlit web application for solving nonlinear equations using classical numerical methods. Features step-by-step mathematical narration and interactive visualizations.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.61%2B-FF4B4B)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Features

| Capability | Description |
|------------|-------------|
| **4 Numerical Methods** | Bisection, False Position, Newton-Raphson, Fixed Point Iteration |
| **Natural Math Input** | Type `x^3-3x^2+2x-1`, `sin(x)`, `e^x`, `ln(x)` — no Python syntax needed |
| **Auto Bracket Finding** | "Any Root" mode scans a range to find a valid starting interval |
| **Step-by-Step Narration** | Textbook-style worked solutions for every iteration |
| **Interactive Visualizations** | Plotly charts: function curves, convergence paths, tangent lines, cobweb diagrams |
| **Error Metrics** | Absolute error or relative percent error |
| **Export Ready** | Iteration tables as DataFrames (CSV-ready) |

---

## Quick Start

### Prerequisites
- Python 3.8+
- `pip` package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/Ashraf595/numerical-method-solver.git
cd numerical-method-solver

# Create virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run the App

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## Supported Methods

| Method | Type | Requirements | Best For |
|--------|------|--------------|----------|
| **Bisection** | Bracketing | `f(a)·f(b) < 0` | Guaranteed convergence, simple functions |
| **False Position** | Bracketing | `f(a)·f(b) < 0` | Faster than bisection for smooth functions |
| **Newton-Raphson** | Open | `f'(x)` exists, good initial guess | Fast quadratic convergence near root |
| **Fixed Point Iteration** | Open | `g(x)` with `\|g'(x)\| < 1` | When equation can be rearranged as `x = g(x)` |

---

## Usage Guide

### 1. Select a Method
Choose from the sidebar dropdown.

### 2. Enter the Function
- **Bracketing & Newton**: Enter `f(x)` (e.g., `x^3 - x - 2`)
- **Fixed Point**: Enter `g(x)` (e.g., `(x+2)^(1/3)`)

**Supported syntax:**
| Input | Meaning |
|-------|---------|
| `x^3` or `x**3` | Power |
| `3x^2` | Implicit multiplication |
| `sin(x)`, `cos(x)`, `tan(x)` | Trigonometric |
| `exp(x)`, `e^x` | Exponential |
| `log(x)`, `ln(x)` | Natural log |
| `log10(x)` | Base-10 log |
| `sqrt(x)` | Square root |
| `pi`, `e` | Constants |

### 3. Configure Inputs

**Bracketing Methods (Bisection, False Position):**
- **Root Between**: Provide explicit `a` and `b`
- **Any Root**: Set search range; app finds first sign change automatically

**Open Methods (Newton, Fixed Point):**
- Provide an initial guess `x₀`

### 4. Set Convergence Criteria
- **Error Type**: Absolute or Relative Percent Error
- **Tolerance**: Stopping threshold
- **Max Iterations**: Safety limit

### 5. Solve & Explore
Click **Solve** to see:
- ✅ Root approximation & iteration count
- 📝 Step-by-step mathematical narration
- 📊 Iteration table (downloadable as CSV)
- 📈 Interactive Plotly visualization

---

## Visualization Details

### Bisection / False Position
- Blue curve: `f(x)`
- Blue squares: Initial bracket `[a, b]`
- Orange circles/line: Iteration midpoints `c`
- Red X: Final root estimate

### Newton-Raphson
- Blue curve: `f(x)`
- Orange circles/line: Iterates `xₙ`
- Red dashed lines: Tangent lines at first 5 iterations
- Red X: Final root

### Fixed Point Iteration
- Blue curve: `g(x)`
- Gray dotted line: `y = x`
- Orange cobweb path: Alternating vertical/horizontal steps tracing `xₙ → g(xₙ) → xₙ₊₁`
- Red X: Fixed point (where `g(x) = x`)

All charts support **hover tooltips**, **zoom/pan**, and **legend toggling**.

---

## Project Structure

```
numerical-method-solver/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── methods/
    ├── __init__.py
    ├── bisection.py       # Bisection method implementation
    ├── false_position.py  # False Position (Regula Falsi)
    ├── newton.py          # Newton-Raphson method
    ├── fixed.py           # Fixed Point Iteration
    ├── parser.py          # SymPy expression parser
    ├── narrate.py         # Step-by-step mathematical narration
    └── root_search.py     # Automatic bracket finder
```

---

## Example Problems

| Equation | Method | Initial Input | Root (approx) |
|----------|--------|---------------|---------------|
| `x^3 - x - 2 = 0` | Bisection | `a=1, b=2` | 1.5214 |
| `cos(x) - x = 0` | False Position | `a=0, b=1` | 0.7391 |
| `x^2 - 2 = 0` | Newton-Raphson | `x₀=1.5` | 1.4142 |
| `x = cos(x)` | Fixed Point | `g(x)=cos(x), x₀=0.5` | 0.7391 |

---

## Extending the Project

### Adding a New Method
1. Create `methods/new_method.py` following the existing pattern:
   ```python
   def new_method(function, ...):
       # ... implementation
       return root, pd.DataFrame(iterations)
   ```
2. Import and add to `app.py` method dispatch
3. Add narration in `methods/narrate.py` (optional)

### Adding Tests
```bash
# Run with pytest (add test files under tests/)
pytest tests/
```

---

## Dependencies

| Package | Purpose |
|---------|---------|
| `streamlit` | Web app framework |
| `sympy` | Symbolic math, parsing, differentiation |
| `numpy` | Numerical evaluation |
| `pandas` | Iteration tables |
| `plotly` | Interactive visualizations |

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

## Acknowledgments

- Built with [Streamlit](https://streamlit.io/) for rapid data app development
- Mathematical parsing powered by [SymPy](https://www.sympy.org/)
- Visualizations via [Plotly](https://plotly.com/)
- Inspired by classic numerical analysis textbooks (Burden & Faires, Chapra & Canale)

---

**Star ⭐ this repo if you find it useful!**