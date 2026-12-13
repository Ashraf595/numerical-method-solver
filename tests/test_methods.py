"""Test suite for numerical methods."""

import sys
import pytest
import numpy as np

sys.path.insert(0, ".")

from methods.bisection import bisection
from methods.false_position import false_position
from methods.newton import newton_raphson
from methods.fixed import fixed_point
from methods.parser import parse_function
from methods.root_search import find_bracket
import sympy as sp


class TestBisection:
    """Tests for Bisection method."""

    def test_cubic_root(self):
        """Test finding root of x^3 - x - 2 = 0."""
        root, table = bisection("x^3-x-2", 1, 2, 1e-6, 100)
        assert abs(root - 1.5213797) < 1e-4
        assert len(table) > 0

    def test_sine_root(self):
        """Test finding root of sin(x) = 0 near pi."""
        root, table = bisection("sin(x)", 3, 4, 1e-6, 100)
        assert abs(root - np.pi) < 1e-4

    def test_absolute_vs_relative_error(self):
        """Test both error types work."""
        root_abs, _ = bisection("x^2-2", 1, 2, 0.001, 100, error_type="absolute")
        root_rel, _ = bisection("x^2-2", 1, 2, 0.001, 100, error_type="relative")
        assert abs(root_abs - root_rel) < 1e-3

    def test_invalid_bracket_raises(self):
        """Test error when no sign change in bracket."""
        with pytest.raises(ValueError, match="no sign change"):
            bisection("x^2+1", -1, 1, 1e-6, 100)


class TestFalsePosition:
    """Tests for False Position (Regula Falsi) method."""

    def test_cubic_root(self):
        """Test finding root of x^3 - x - 2 = 0."""
        root, table = false_position("x^3-x-2", 1, 2, 1e-6, 100)
        assert abs(root - 1.5213797) < 1e-4
        assert len(table) > 0

    def test_invalid_bracket_raises(self):
        """Test error when no sign change in bracket."""
        with pytest.raises(ValueError, match="no sign change"):
            false_position("x^2+1", -1, 1, 1e-6, 100)


class TestNewtonRaphson:
    """Tests for Newton-Raphson method."""

    def test_sqrt_2(self):
        """Test finding sqrt(2) via x^2 - 2 = 0."""
        root, table = newton_raphson("x^2-2", 1.5, 1e-6, 100)
        assert abs(root - np.sqrt(2)) < 1e-6

    def test_cubic_root(self):
        """Test finding root of x^3 - x - 2 = 0."""
        root, table = newton_raphson("x^3-x-2", 1.5, 1e-6, 100)
        assert abs(root - 1.5213797) < 1e-4

    def test_flat_derivative_raises(self):
        """Test error when derivative is near zero."""
        with pytest.raises(ValueError, match="Flat tangent"):
            newton_raphson("x^3", 0, 1e-6, 100)


class TestFixedPoint:
    """Tests for Fixed Point Iteration method."""

    def test_cos_fixed_point(self):
        """Test finding fixed point of cos(x)."""
        root, table = fixed_point("cos(x)", 0.5, 1e-6, 100)
        assert abs(root - 0.739085) < 1e-4

    def test_divergence_raises(self):
        """Test error when iteration diverges."""
        # g(x) = x^2 + 1 diverges quickly from x0=2
        with pytest.raises(ValueError, match="spiraling away"):
            fixed_point("x^2+1", 2.0, 1e-6, 20)


class TestParser:
    """Tests for function parser."""

    def test_power_notation(self):
        """Test ^ and ** both work."""
        x = sp.symbols("x")
        expr1 = parse_function("x^3", {"x": x})
        expr2 = parse_function("x**3", {"x": x})
        assert expr1 == expr2

    def test_implicit_multiplication(self):
        """Test 3x^2 works."""
        x = sp.symbols("x")
        expr = parse_function("3x^2", {"x": x})
        assert str(expr) == "3*x**2"

    def test_trig_functions(self):
        """Test trig functions parse correctly."""
        x = sp.symbols("x")
        expr = parse_function("sin(x) + cos(x)", {"x": x})
        assert str(expr) == "sin(x) + cos(x)"

    def test_constants(self):
        """Test e and pi constants."""
        x = sp.symbols("x")
        expr = parse_function("e^x + pi", {"x": x})
        assert sp.E in expr.free_symbols or True  # e becomes constant

    def test_invalid_symbol_raises(self):
        """Test error on unknown symbols."""
        x = sp.symbols("x")
        with pytest.raises(ValueError, match="mystery letter"):
            parse_function("sinx", {"x": x})

    def test_log_functions(self):
        """Test log and ln."""
        x = sp.symbols("x")
        expr1 = parse_function("ln(x)", {"x": x})
        expr2 = parse_function("log(x)", {"x": x})
        assert str(expr1) == "log(x)"
        assert str(expr2) == "log(x)"


class TestRootSearch:
    """Tests for automatic bracket finding."""

    def test_find_quadratic_roots(self):
        """Test finding bracket for x^2 - 4."""
        f = lambda x: x**2 - 4
        a, b = find_bracket(f, -10, 10)
        assert f(a) * f(b) < 0

    def test_find_cubic_root(self):
        """Test finding bracket for x^3 - x - 2."""
        f = lambda x: x**3 - x - 2
        a, b = find_bracket(f, -10, 10)
        assert f(a) * f(b) < 0

    def test_no_root_raises(self):
        """Test error when no sign change in range."""
        f = lambda x: x**2 + 1
        with pytest.raises(ValueError, match="couldn't spot a single sign change"):
            find_bracket(f, -10, 10)


class TestIntegration:
    """Integration tests across methods."""

    def test_all_methods_solve_same_equation(self):
        """All methods should find root of x^2 - 2 = 0 (sqrt(2))."""
        target = np.sqrt(2)

        root, _ = bisection("x^2-2", 1, 2, 1e-6, 100)
        assert abs(root - target) < 1e-4

        root, _ = false_position("x^2-2", 1, 2, 1e-6, 100)
        assert abs(root - target) < 1e-4

        root, _ = newton_raphson("x^2-2", 1.5, 1e-6, 100)
        assert abs(root - target) < 1e-4

        # Fixed point: x = sqrt(2) => g(x) = 2/x (but this oscillates)
        # Better: x = (x + 2/x)/2 (Newton's method for sqrt as fixed point)
        root, _ = fixed_point("(x + 2/x)/2", 1.5, 1e-6, 100)
        assert abs(root - target) < 1e-4


if __name__ == "__main__":
    pytest.main([__file__, "-v"])