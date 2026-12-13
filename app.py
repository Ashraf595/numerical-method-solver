import streamlit as st
import numpy as np
import plotly.graph_objects as go
import sympy as sp

from methods.bisection import bisection
from methods.false_position import false_position
from methods.newton import newton_raphson
from methods.fixed import fixed_point
from methods.narrate import narrate_bracketing, narrate_newton, narrate_fixed_point
from methods.parser import parse_function

x = sp.symbols("x")

# -----------------------------------------------------
# Page Configuration
# -----------------------------------------------------

st.set_page_config(
    page_title="Numerical Methods Solver",
    page_icon="🧮",
    layout="wide"
)

st.title("🧮 Numerical Methods Solver")
st.write("Solve nonlinear equations using different numerical methods.")

# -----------------------------------------------------
# Sidebar
# -----------------------------------------------------

st.sidebar.title("⚙️ Input Parameters")

method = st.sidebar.selectbox(
    "Select Method",
    [
        "Bisection Method",
        "False Position Method",
        "Newton-Raphson Method",
        "Fixed Point Iteration"
    ]
)

bracketing_method = method in ["Bisection Method", "False Position Method"]

st.sidebar.markdown("---")

# Function Input

if method == "Fixed Point Iteration":

    function = st.sidebar.text_input(
        "Enter g(x)",
        "(x+2)**(1/3)",
        help="Use ^ or ** for powers, e.g. (x+2)^(1/3)"
    )

else:

    function = st.sidebar.text_input(
        "Enter f(x)",
        "x^3-x-2",
        help="Use ^ or ** for powers, e.g. x^3-3x^2+2x-1"
    )

# -----------------------------------------------------
# Find: Any Root vs Root Between (bracketing methods only)
# -----------------------------------------------------

a = b = None
search_min = search_max = None

if bracketing_method:

    find_mode = st.sidebar.radio(
        "Find",
        ["Root Between", "Any Root"],
        horizontal=True
    )

    if find_mode == "Root Between":

        a = st.sidebar.number_input(
            "Lower Bound (a)",
            value=1.0
        )

        b = st.sidebar.number_input(
            "Upper Bound (b)",
            value=2.0
        )

    else:

        st.sidebar.caption(
            "Searches this range for the first sign change."
        )

        search_min = st.sidebar.number_input(
            "Search from",
            value=-50.0
        )

        search_max = st.sidebar.number_input(
            "Search to",
            value=50.0
        )

# Inputs for Newton & Fixed Point

else:

    initial_guess = st.sidebar.number_input(
        "Initial Guess",
        value=1.5
    )

# -----------------------------------------------------
# Error type
# -----------------------------------------------------

error_choice = st.sidebar.radio(
    "Error",
    ["Absolute Error", "Relative Percent Error"],
    horizontal=True
)

error_type = "absolute" if error_choice == "Absolute Error" else "relative"

# Common Inputs

tolerance = st.sidebar.number_input(
    "Tolerance" + (" (%)" if error_type == "relative" else ""),
    value=0.0001,
    format="%.6f"
)

max_iter = st.sidebar.number_input(
    "Maximum Iterations",
    value=100,
    step=1
)

show_work = st.sidebar.checkbox(
    "Show step-by-step work",
    value=True
)

solve = st.sidebar.button("🚀 Solve")

# -----------------------------------------------------
# Solve
# -----------------------------------------------------

if solve:

    try:

        # ---------------- Bisection ----------------

        if method == "Bisection Method":

            root, table = bisection(
                function,
                a,
                b,
                tolerance,
                int(max_iter),
                error_type=error_type,
                search_range=(search_min, search_max)
                if search_min is not None else (-50, 50),
            )

        # -------------- False Position -------------

        elif method == "False Position Method":

            root, table = false_position(
                function,
                a,
                b,
                tolerance,
                int(max_iter),
                error_type=error_type,
                search_range=(search_min, search_max)
                if search_min is not None else (-50, 50),
            )

        # ------------ Newton Raphson ---------------

        elif method == "Newton-Raphson Method":

            root, table = newton_raphson(
                function,
                initial_guess,
                tolerance,
                int(max_iter),
                error_type=error_type,
            )

        # ------------ Fixed Point ------------------

        elif method == "Fixed Point Iteration":

            root, table = fixed_point(
                function,
                initial_guess,
                tolerance,
                int(max_iter),
                error_type=error_type,
            )

        # -------------------------------------------

        # Parse function for visualization
        f_expr = parse_function(function, {"x": x})
        f = sp.lambdify(x, f_expr, "numpy")

        st.success("✅ Solution Found Successfully")

        st.markdown(
            f"**Approximate root of the equation is `{root:.4f}` "
            f"(after {len(table)} iterations)**"
        )

        # ---------------- Manual Step-by-Step Work ----------------

        if show_work:

            st.subheader("✍️ Solution")

            st.markdown(f"Here **f(x) = {function}**")
            st.markdown("---")

            if method in ["Bisection Method", "False Position Method"]:
                label = "Bisection" if method == "Bisection Method" else "False Position"
                blocks = narrate_bracketing(function, table, method_label=label)

            elif method == "Newton-Raphson Method":
                blocks = narrate_newton(function, table)

            else:
                blocks = narrate_fixed_point(function, table)

            for block in blocks:
                st.markdown(block)
                st.markdown("")

            st.markdown("---")

        # ---------------- Results Summary ----------------

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Root", f"{root:.4f}")

        with col2:
            st.metric("Iterations", len(table))

        with col3:
            last_fc = None
            for candidate_col in ["f(c)", "f(x)"]:
                if candidate_col in table.columns:
                    last_fc = table[candidate_col].iloc[-1]
                    break
            st.metric("Function Value", f"{last_fc:.4f}" if last_fc is not None else "—")

        with col4:
            last_error = table["Error"].iloc[-1]
            error_suffix = "%" if error_type == "relative" else ""
            st.metric(
                "Error",
                f"{last_error:.4f}{error_suffix}" if last_error is not None else "—"
            )

        st.markdown("---")

        st.subheader("📊 Iteration Table")

        st.dataframe(
            table,
            use_container_width=True
        )

        # -------------------------------------------
        # Visualization
        # -------------------------------------------

        st.markdown("---")
        st.subheader("📈 Function Plot & Convergence")

        # Determine plot range
        if bracketing_method:
            if a is not None and b is not None:
                plot_min = min(a, b) - abs(b - a) * 0.3
                plot_max = max(a, b) + abs(b - a) * 0.3
            else:
                plot_min = search_min if search_min is not None else -50
                plot_max = search_max if search_max is not None else 50
        else:
            # For Newton/Fixed Point, center around the iterations
            if method == "Newton-Raphson Method":
                x_vals = table["x"].tolist() + table["Next x"].tolist()
            else:
                x_vals = table["Current x"].tolist() + table["Next x"].tolist()
            x_min, x_max = min(x_vals), max(x_vals)
            span = max(x_max - x_min, 1.0)  # avoid zero span
            plot_min = x_min - span * 0.3
            plot_max = x_max + span * 0.3

        # Create function for plotting
        try:
            if method == "Fixed Point Iteration":
                g_expr = parse_function(function, {"x": x})
                g_func = sp.lambdify(x, g_expr, "numpy")
                xs = np.linspace(plot_min, plot_max, 400)
                ys = g_func(xs)
                y_label = "g(x)"
                title = "Fixed Point Iteration: g(x) vs y=x"
            else:
                f_expr = parse_function(function, {"x": x})
                f_func = sp.lambdify(x, f_expr, "numpy")
                xs = np.linspace(plot_min, plot_max, 400)
                ys = f_func(xs)
                y_label = "f(x)"
                title = f"Function & Convergence ({method})"

            fig = go.Figure()

            # Plot function
            fig.add_trace(go.Scatter(
                x=xs, y=ys,
                name=y_label,
                line=dict(color="#4A90E2", width=2),
                hovertemplate="x=%{x:.4f}<br>" + y_label + "=%{y:.4f}<extra></extra>"
            ))

            if method == "Fixed Point Iteration":
                # Plot y=x line for fixed point
                fig.add_trace(go.Scatter(
                    x=[plot_min, plot_max], y=[plot_min, plot_max],
                    name="y = x",
                    line=dict(color="#888", width=1, dash="dot"),
                    hoverinfo="skip"
                ))

            # Plot zero line
            fig.add_hline(y=0, line_dash="dash", line_color="#aaa", line_width=1)

            # Plot iterations
            if method in ["Bisection Method", "False Position Method"]:
                # Bracketing methods: show midpoints c
                fig.add_trace(go.Scatter(
                    x=table["c"], y=table["f(c)"],
                    name="Iterations",
                    mode="markers+lines",
                    marker=dict(size=8, color="#F5A623", symbol="circle"),
                    line=dict(color="#F5A623", width=1, dash="dot"),
                    hovertemplate="Iteration %{customdata}<br>x=%{x:.6f}<br>f(x)=%{y:.6f}<extra></extra>",
                    customdata=table["Iteration"]
                ))
                # Show initial bracket
                fig.add_trace(go.Scatter(
                    x=[a, b], y=[f(a), f(b)],
                    name="Initial bracket",
                    mode="markers",
                    marker=dict(size=12, color="#4A90E2", symbol="square"),
                    hovertemplate="x=%{x:.4f}<br>f(x)=%{y:.4f}<extra></extra>"
                ))

            elif method == "Newton-Raphson Method":
                # Newton: show x values and tangents
                fig.add_trace(go.Scatter(
                    x=table["x"], y=table["f(x)"],
                    name="Iterations",
                    mode="markers+lines",
                    marker=dict(size=8, color="#F5A623", symbol="circle"),
                    line=dict(color="#F5A623", width=1, dash="dot"),
                    hovertemplate="Iteration %{customdata}<br>x=%{x:.6f}<br>f(x)=%{y:.6f}<extra></extra>",
                    customdata=table["Iteration"]
                ))
                # Show tangents for first few iterations (optional, can be cluttered)
                for i, row in table.head(5).iterrows():
                    xi = row["x"]
                    fxi = row["f(x)"]
                    dfxi = row["f'(x)"]
                    # Tangent line: y = f(xi) + f'(xi)(x - xi)
                    tangent_x = np.array([xi - 0.5, xi + 0.5])
                    tangent_y = fxi + dfxi * (tangent_x - xi)
                    fig.add_trace(go.Scatter(
                        x=tangent_x, y=tangent_y,
                        name=f"Tangent {int(row['Iteration'])}" if i == 0 else None,
                        showlegend=(i == 0),
                        line=dict(color="#E24A4A", width=1, dash="dash"),
                        hoverinfo="skip"
                    ))

            else:  # Fixed Point Iteration
                # Plot cobweb diagram
                cobweb_x = []
                cobweb_y = []
                for _, row in table.iterrows():
                    cx = row["Current x"]
                    nx = row["Next x"]
                    cobweb_x.extend([cx, nx, nx])
                    cobweb_y.extend([cx, cx, nx])
                fig.add_trace(go.Scatter(
                    x=cobweb_x, y=cobweb_y,
                    name="Cobweb path",
                    mode="lines",
                    line=dict(color="#F5A623", width=1.5),
                    hoverinfo="skip"
                ))
                fig.add_trace(go.Scatter(
                    x=table["Current x"], y=table["Next x"],
                    name="Iterations",
                    mode="markers",
                    marker=dict(size=8, color="#F5A623", symbol="circle"),
                    hovertemplate="Iteration %{customdata}<br>x_n=%{x:.6f}<br>x_{n+1}=%{y:.6f}<extra></extra>",
                    customdata=table["Iteration"]
                ))

            # Mark final root
            fig.add_trace(go.Scatter(
                x=[root], y=[0],
                name=f"Root ≈ {root:.6f}",
                mode="markers",
                marker=dict(size=14, color="#E24A4A", symbol="x", line=dict(width=2, color="white")),
                hovertemplate="Root: %{x:.6f}<extra></extra>"
            ))

            fig.update_layout(
                title=title,
                xaxis_title="x",
                yaxis_title=y_label,
                template="plotly_white",
                height=450,
                hovermode="closest",
                legend=dict(
                    yanchor="top", y=0.99,
                    xanchor="left", x=0.01,
                    bgcolor="rgba(255,255,255,0.8)"
                ),
                margin=dict(l=50, r=30, t=50, b=50)
            )

            st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.info(f"Could not generate plot: {e}")

    except ValueError as e:

        # Our own errors already carry their own friendly tone
        st.error(str(e))

    except Exception as e:

        st.error(
            f"😵 Well, that's unexpected! Something went sideways "
            f"that I wasn't quite ready for:\n\n`{e}`\n\n"
            "Double-check your inputs, or try a simpler function "
            "to narrow down what's going on."
        )

# -----------------------------------------------------
# Footer
# -----------------------------------------------------

st.markdown("---")

st.caption(
    "Developed using Python, Streamlit, SymPy and Pandas"
)
