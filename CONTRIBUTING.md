# Contributing Guide

Thank you for considering contributing to the Numerical Methods Solver! 🎉

## Ways to Contribute

- 🐛 **Report bugs** — Found something broken? Open an issue.
- 💡 **Suggest features** — Have an idea for a new method or improvement?
- 📝 **Improve documentation** — Fix typos, add examples, clarify explanations.
- 🔧 **Submit code** — Add methods, enhance visualizations, fix edge cases.

## Development Setup

```bash
# Fork and clone your fork
git clone https://github.com/YOUR_USERNAME/numerical-method-solver.git
cd numerical-method-solver

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install in development mode
pip install -r requirements.txt
pip install pytest pytest-cov ruff

# Run the app locally
streamlit run app.py
```

## Code Style

We use **ruff** for linting and formatting:

```bash
# Check for issues
ruff check .

# Auto-fix what's possible
ruff check . --fix

# Format code
ruff format .
```

**Guidelines:**
- Type hints on all public functions
- Docstrings (Google/NumPy style) for all public functions
- Keep functions small and focused
- Follow existing patterns in `methods/`

## Adding a New Numerical Method

1. **Create the method file** in `methods/` (e.g., `methods/secant.py`):
   ```python
   import pandas as pd
   from .parser import parse_function

   def secant(function, x0, x1, tolerance, max_iter, error_type="absolute"):
       # ... implementation
       return root, pd.DataFrame(iterations)
   ```

2. **Add narration** in `methods/narrate.py` (optional but encouraged):
   ```python
   def narrate_secant(function_str, table):
       # ... return list of markdown strings
   ```

3. **Register in `app.py`**:
   - Import the method
   - Add to sidebar selectbox
   - Add dispatch logic in the solve block
   - Add visualization support

4. **Add tests** (inline in CI or in `tests/`)

5. **Update README** with the new method in the comparison table

## Testing

Run the test suite:

```bash
# Quick inline tests (same as CI)
python -c "
import sys; sys.path.insert(0, '.')
from methods.bisection import bisection
# ... etc
"

# Or with pytest (when test files exist)
pytest tests/ -v
```

## Pull Request Process

1. **Branch** from `main` with a descriptive name:
   - `feat/secant-method`
   - `fix/newton-divergence-handling`
   - `docs/update-readme-examples`

2. **Commit** with clear messages:
   ```
   feat: Add Secant method with visualization

   - Implement secant method in methods/secant.py
   - Add narration in narrate.py
   - Register in app.py with tangent visualization
   - Update README comparison table

   Closes #12
   ```

3. **Push** and open a PR against `main`

4. **CI must pass** (tests, lint, imports)

5. **Review** — maintainers will review within a few days

## Issue Templates

When opening issues, please use the appropriate template:
- **Bug Report** — Unexpected behavior, crashes, wrong results
- **Feature Request** — New methods, UI improvements, visualizations
- **Documentation** — Typos, unclear explanations, missing examples

## Code of Conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/). Be respectful, inclusive, and constructive in all interactions.

---

**Questions?** Open a discussion or issue — we're happy to help!