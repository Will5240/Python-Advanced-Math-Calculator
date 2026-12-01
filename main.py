#!/usr/bin/env python3
"""
Advanced Math Calculator v2.0

Modules:
1) Evaluate expression (Safe expression evaluation & basic arithmetic)
2) Solve equation (Algebra equations)
3) Find roots of expression (Polynomial roots)
4) Derivative (Calculus differentiation)
5) Integral (Calculus integration)
6) Limit (Calculus limits)
7) Matrix determinant (Linear algebra)
8) Matrix inverse (Linear algebra)
9) Matrix eigenvalues (Linear algebra)
10) Matrix multiply (Linear algebra)
11) Statistics summary (Mean, variance, std dev)
12) Vector fields (Grad/Div/Curl) (Vector calculus)
13) Differential equations (ODE) (Calculus ODEs)
14) Transforms (Laplace/Fourier) (Integral transforms)
15) Numerical tools (Roots/Simpson) (Numerical root finding & integration)
16) Probability (PDF/CDF tracking) (Statistical distributions)
17) Ordinary Least Squares (OLS) (Linear regression)
18) Financial math (TVM frameworks) (Time-value of money)
19) Cooley-Tukey Radix-2 DSP FFT (Signal processing)
20) Combinatorics & Number Theory (GCD, LCM, modular inverse, primes)
21) Graph Theory Network Dynamics (Adjacency & Laplacian matrices)
22) Logic Synthesis Optimization (Boolean minimization)
23) Conformal Residue Calculus (Complex variables)
24) Mandelbrot Chaotic Attractor (Fractal renderer)
25) ASCII Function Plotter (2D curve visualizer)
26) Dimensional Unit Converter (Multi-category unit conversion scaling)
27) View Variable Registry (Dynamic global memory management)
28) Molar Mass Chemistry Solver (Chemical compound weight analyzer)
29) Lagrange Interpolation Array (Numerical curve fitting tracking)
30) Markov State Chain Simulator (Stochastic probability matrix system)
0) Quit
"""

import math
import cmath
import statistics
import sys
import ast
import operator
import io
import re
from typing import Any, Dict, Callable, List

try:
    import sympy as sp
    from sympy.vector import CoordSys3D, gradient, divergence, curl
    from sympy.logic import simplify_logic
except ImportError:
    sp = None


# ==========================================
# Universal Scientific Constants Injection
# ==========================================
_PHYSICS_CONSTANTS = {
    "c": 299792458, "G": 6.67430e-11, "h": 6.62607015e-34,
    "hbar": 1.054571817e-34, "k_B": 1.380649e-23, "sigma": 5.670374419e-8,
    "N_A": 6.02214076e23, "R": 8.314462618
}

# The global runtime variable registry storage bank
VARIABLE_REGISTRY: Dict[str, Any] = {}

_UNIT_GROUPS = {
    "length": {"m": 1.0, "cm": 0.01, "mm": 0.001, "km": 1000.0, "in": 0.0254, "ft": 0.3048, "mi": 1609.34},
    "mass": {"kg": 1.0, "g": 0.001, "mg": 1e-6, "lb": 0.45359237, "oz": 0.028349523},
    "time": {"s": 1.0, "min": 60.0, "hr": 3600.0, "day": 86400.0},
    "energy": {"j": 1.0, "kj": 1000.0, "cal": 4.184, "kcal": 4184.0, "ev": 1.602176634e-19, "wh": 3600.0, "kwh": 3600000.0}
}

_PERIODIC_TABLE = {
    "H": 1.008, "He": 4.0026, "Li": 6.94, "Be": 9.0122, "B": 10.81, "C": 12.011, "N": 14.007, "O": 15.999,
    "F": 18.998, "Ne": 20.180, "Na": 22.990, "Mg": 24.305, "Al": 26.982, "Si": 28.085, "P": 30.974, "S": 32.06,
    "Cl": 35.45, "Ar": 39.948, "K": 39.098, "Ca": 40.078, "Sc": 44.956, "Ti": 47.867, "V": 50.942, "Cr": 51.996,
    "Mn": 54.938, "Fe": 55.845, "Co": 58.933, "Ni": 58.693, "Cu": 63.546, "Zn": 65.38, "Ga": 69.723, "Ge": 72.63,
    "As": 74.922, "Se": 78.971, "Br": 79.904, "Kr": 83.798, "Rb": 85.468, "Sr": 87.62, "Y": 88.906, "Zr": 91.224,
    "Nb": 92.906, "Mo": 95.95, "Tc": 98.0, "Ru": 101.07, "Rh": 102.91, "Pd": 106.42, "Ag": 107.87, "Cd": 112.41,
    "In": 114.82, "Sn": 118.71, "Sb": 121.76, "Te": 127.60, "I": 126.90, "Xe": 131.29, "Cs": 132.91, "Ba": 137.33,
    "La": 138.91, "Ce": 140.12, "Pr": 140.91, "Nd": 144.24, "Sm": 150.36, "Eu": 151.96, "Gd": 157.25, "Tb": 158.93,
    "Dy": 162.50, "Ho": 164.93, "Er": 167.26, "Tm": 168.93, "Yb": 173.05, "Lu": 174.97, "Hf": 178.49, "Ta": 180.95,
    "W": 183.84, "Re": 186.21, "Os": 190.23, "Ir": 192.22, "Pt": 195.08, "Au": 196.97, "Hg": 200.59, "Tl": 204.38,
    "Pb": 207.2, "Bi": 208.98, "Th": 232.04, "Pa": 231.04, "U": 238.03
}


# ==========================================
# Safe Expression Evaluation (AST Visitor)
# ==========================================

_ALLOWED_OPERATORS = {
    ast.Add: operator.add, ast.Sub: operator.sub,
    ast.Mult: operator.mul, ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod,
    ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos,
}

_ALLOWED_FUNCS: Dict[str, Callable] = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
    "log": math.log, "log10": math.log10, "exp": math.exp,
    "sqrt": math.sqrt, "fabs": math.fabs, "factorial": math.factorial,
    "floor": math.floor, "ceil": math.ceil,
}

_ALLOWED_CONSTS: Dict[str, float] = {"pi": math.pi, "e": math.e, "tau": math.tau}
_ALLOWED_CONSTS.update(_PHYSICS_CONSTANTS)

class SafeEvaluator(ast.NodeVisitor):
    def __init__(self, variables: Dict[str, float] = None):
        self.variables = variables or {}
    def generic_visit(self, node: ast.AST) -> Any:
        raise ValueError(f"Unsupported element: {type(node).__name__}")
    def visit_Expression(self, node: ast.Expression) -> Any:
        return self.visit(node.body)
    def visit_Constant(self, node: ast.Constant) -> Any:
        if isinstance(node.value, (int, float, complex)) and not isinstance(node.value, bool):
            return node.value
        raise ValueError("Only numeric constants allowed")
    def visit_BinOp(self, node: ast.BinOp) -> Any:
        return _ALLOWED_OPERATORS[type(node.op)](self.visit(node.left), self.visit(node.right))
    def visit_UnaryOp(self, node: ast.UnaryOp) -> Any:
        return _ALLOWED_OPERATORS[type(node.op)](self.visit(node.operand))
    def visit_Name(self, node: ast.Name) -> Any:
        if node.id in self.variables: return self.variables[node.id]
        if node.id in _ALLOWED_CONSTS: return _ALLOWED_CONSTS[node.id]
        raise ValueError(f"Unknown variable/constant: {node.id}")
    def visit_Call(self, node: ast.Call) -> Any:
        if not isinstance(node.func, ast.Name) or node.func.id not in _ALLOWED_FUNCS:
            raise ValueError("Unsupported function call")
        return _ALLOWED_FUNCS[node.func.id](*[self.visit(arg) for arg in node.args])

def safe_eval(expr: str, variables: Dict[str, float] = None) -> float:
    return SafeEvaluator(variables).visit(ast.parse(expr.replace('i', 'j'), mode="eval"))


# ==========================================
# Core Utility Injections
# ==========================================

def ensure_sympy():
    if sp is None: 
        raise RuntimeError("SymPy required for this module. Run: pip install sympy")

def parse_matrix(matrix_str: str) -> sp.Matrix:
    ensure_sympy()
    rows = [r.strip() for r in matrix_str.strip().split(";") if r.strip()]
    return sp.Matrix([[float(x) for x in row.split()] for row in rows])

def cooley_tukey_fft(x: List[complex]) -> List[complex]:
    N = len(x)
    if N <= 1: return x
    if (N & (N - 1)) != 0: raise ValueError("FFT data size must be a power of 2")
    even = cooley_tukey_fft(x[0::2])
    odd = cooley_tukey_fft(x[1::2])
    T = [cmath.exp(-2j * cmath.pi * k / N) * odd[k] for k in range(N // 2)]
    return [even[k] + T[k] for k in range(N // 2)] + [even[k] - T[k] for k in range(N // 2)]


# UNIVERSAL INJECTION PREPROCESSOR
def tracked_input(prompt: str) -> str:
    raw_val = input(prompt)
    processed_val = raw_val
    
    if VARIABLE_REGISTRY:
        for var_name in sorted(VARIABLE_REGISTRY.keys(), key=len, reverse=True):
            pattern = r'\b' + re.escape(var_name) + r'\b'
            processed_val = re.sub(pattern, str(VARIABLE_REGISTRY[var_name]), processed_val)
            
    sys.modules[__name__]._input_log.write(f"{prompt}{raw_val}\n")
    return processed_val


def _parse_formula(formula: str) -> Dict[str, int]:
    def parse_chunk(f: str) -> Dict[str, int]:
        counts = {}
        for match in re.finditer(r'([A-Z][a-z]*)(\d*)|\(([^)]+)\)(\d*)', f):
            elem, elem_count, sub_formula, sub_count = match.groups()
            if elem:
                counts[elem] = counts.get(elem, 0) + (int(elem_count) if elem_count else 1)
            elif sub_formula:
                mult = int(sub_count) if sub_count else 1
                sub_dict = parse_chunk(sub_formula)
                for k, v in sub_dict.items():
                    counts[k] = counts.get(k, 0) + v * mult
        return counts
    return parse_chunk(formula)


# ==========================================
# Command Implementations
# ==========================================

def cmd_safe_eval() -> str:
    try:
        res = safe_eval(tracked_input("Enter math expression to evaluate (e.g., 2 * pi * sin(30)): "), VARIABLE_REGISTRY)
        sys.modules[__name__]._last_numeric_output = res
        return f"Result: {res}"
    except Exception: return "Error, check inputs again."

def cmd_solve_equation() -> str:
    ensure_sympy()
    eq = tracked_input("Enter equation to solve (e.g., x**2 - 4 = 0): ").strip()
    var_str = tracked_input("Enter target variable to solve for [Default is x]: ").strip() or "x"
    try:
        left, right = eq.split("=", 1) if "=" in eq else (eq, "0")
        target_var = sp.Symbol(var_str)
        
        sym_left = sp.sympify(left)
        sym_right = sp.sympify(right)
        
        if target_var not in sym_left.free_symbols and target_var not in sym_right.free_symbols:
            return "Error, check inputs again."
            
        res = sp.solve(sp.Eq(sym_left, sym_right), target_var)
        if isinstance(res, list) and len(res) == 0:
            return "Error, check inputs again."
            
        if isinstance(res, list) and len(res) == 1 and hasattr(res[0], 'is_Number') and res[0].is_Number:
            sys.modules[__name__]._last_numeric_output = float(res[0])
            
        return f"Result: {res}"
    except Exception: return "Error, check inputs again."

def cmd_find_roots() -> str:
    ensure_sympy()
    expr = tracked_input("Enter algebraic expression to find roots for (e.g., x**3 - 5*x**2): ").strip()
    var_str = tracked_input("Enter target root variable [Default is x]: ").strip() or "x"
    try:
        target_var = sp.Symbol(var_str)
        sym_expr = sp.sympify(expr)
        
        if target_var not in sym_expr.free_symbols:
            return "Error, check inputs again."
            
        res = sp.solve(sym_expr, target_var)
        if isinstance(res, list) and len(res) == 0:
            return "Error, check inputs again."
        return f"Result: {res}"
    except Exception: return "Error, check inputs again."

def cmd_derivative() -> str:
    ensure_sympy()
    expr = tracked_input("Enter function expression to differentiate (e.g., sin(x)*exp(x)): ")
    var_str = tracked_input("Differentiate with respect to variable [Default is x]: ") or "x"
    try:
        var = sp.Symbol(var_str)
        sym_expr = sp.sympify(expr)
        if var not in sym_expr.free_symbols and len(sym_expr.free_symbols) > 0:
            return "Error, check inputs again."
        return f"Result: {sp.diff(sym_expr, var)}"
    except Exception: return "Error, check inputs again."

def cmd_integral() -> str:
    ensure_sympy()
    expr = tracked_input("Enter function expression to integrate (e.g., x**2 + cos(x)): ")
    var_str = tracked_input("Integrate with respect to variable [Default is x]: ") or "x"
    b = tracked_input("Enter integration bounds 'lower upper' (Leave completely blank for indefinite integral): ").strip()
    try:
        var = sp.Symbol(var_str)
        sym_expr = sp.sympify(expr)
        if var not in sym_expr.free_symbols and len(sym_expr.free_symbols) > 0:
            return "Error, check inputs again."
        res = sp.integrate(sym_expr, (var, sp.sympify(b.split()[0]), sp.sympify(b.split()[1])) if b else var)
        return f"Result: {res}"
    except Exception: return "Error, check inputs again."

def cmd_limit() -> str:
    ensure_sympy()
    expr = tracked_input("Enter target limit function (e.g., sin(x)/x): ")
    var_str = tracked_input("Enter variable changing values [Default is x]: ") or "x"
    pt = tracked_input("Enter point value the variable approaches (e.g., 0 or oo): ")
    try:
        var = sp.Symbol(var_str)
        sym_expr = sp.sympify(expr)
        if var not in sym_expr.free_symbols and len(sym_expr.free_symbols) > 0:
            return "Error, check inputs again."
        return f"Result: {sp.limit(sym_expr, var, sp.sympify(pt))}"
    except Exception: return "Error, check inputs again."

def cmd_matrix_det() -> str:
    try:
        m = parse_matrix(tracked_input("Enter matrix coefficients (Use space between columns, semicolon ';' between rows):\nExample: 1 2; 3 4\nMatrix:\n"))
        res = float(m.det())
        sys.modules[__name__]._last_numeric_output = res
        return f"Result: {res}"
    except Exception: return "Error, check inputs again."

def cmd_matrix_inv() -> str:
    try:
        m = parse_matrix(tracked_input("Enter invertible matrix (Use space between columns, semicolon ';' between rows):\nExample: 1 2; 3 4\nMatrix:\n"))
        return f"Result:\n{m.inv()}"
    except Exception: return "Error, check inputs again."

def cmd_matrix_eigenvals() -> str:
    try:
        m = parse_matrix(tracked_input("Enter square matrix for eigenvalues (Use space between columns, semicolon ';' between rows):\nMatrix:\n"))
        return f"Result: {m.eigenvals()}"
    except Exception: return "Error, check inputs again."

def cmd_matrix_multiply() -> str:
    try:
        m1 = parse_matrix(tracked_input("Matrix 1 (Columns split by spaces, rows split by ';'):\n"))
        m2 = parse_matrix(tracked_input("Matrix 2 (Columns split by spaces, rows split by ';'):\n"))
        return f"Result:\n{m1 * m2}"
    except Exception: return "Error, check inputs again."

def cmd_statistics_summary() -> str:
    data_str = tracked_input("Enter structural numeric series dataset (Separate data points by spaces): ")
    try:
        nums = [float(x) for x in data_str.split()]
        if len(nums) == 0: raise ValueError()
        res = statistics.mean(nums)
        sys.modules[__name__]._last_numeric_output = res
        return (f"Mean: {res}\n"
                f"Variance: {statistics.variance(nums) if len(nums) > 1 else 0.0}\n"
                f"Std Dev: {statistics.stdev(nums) if len(nums) > 1 else 0.0}")
    except Exception: return "Error, check inputs again."

def cmd_vector_calculus() -> str:
    ensure_sympy()
    print("Vector Calculus options:\n1) Gradient  2) Divergence  3) Curl")
    op = tracked_input("Enter operation number choice: ").strip()
    R = CoordSys3D('R')
    try:
        if op == "1":
            return f"Gradient: {gradient(sp.sympify(tracked_input('Enter Scalar Field equation using R.x, R.y, R.z (e.g., R.x**2 * R.y): ')), R)}"
        elif op in ["2", "3"]:
            print("Define Vector Field components:")
            v1 = tracked_input("Component X (i directional equation): ")
            v2 = tracked_input("Component Y (j directional equation): ")
            v3 = tracked_input("Component Z (k directional equation): ")
            v_field = sp.sympify(v1)*R.i + sp.sympify(v2)*R.j + sp.sympify(v3)*R.k
            return f"Divergence: {divergence(v_field, R)}" if op == "2" else f"Curl: {curl(v_field, R)}"
        return "Error, check inputs again."
    except Exception: return "Error, check inputs again."

def cmd_complex_analysis() -> str:
    print("Complex Numbers sub-analysis tools:\n1) Identity Properties  2) Residue Calculation")
    op = tracked_input("Enter operation option choice: ").strip()
    try:
        if op == "1":
            z = complex(safe_eval(tracked_input("Enter complex number expression (e.g., (2 + 3i)/(1 - i)): ")))
            return (f"Rectangular: {z}\nReal Component: {z.real}\nImaginary Component: {z.imag}j\n"
                    f"Conjugate Pair: {z.conjugate()}\nMagnitude |z|: {abs(z)}\nPhase Angle (radians): {cmath.phase(z)}")
        elif op == "2":
            ensure_sympy()
            expr = sp.sympify(tracked_input("Enter rational complex function expression f(z): "))
            pt = sp.sympify(tracked_input("Enter targeted pole coordinate point evaluation boundary: "))
            return f"Residue: {sp.residue(expr, sp.Symbol('z'), pt)}"
        return "Error, check inputs again."
    except Exception: return "Error, check inputs again."

def cmd_boolean_logic() -> str:
    ensure_sympy()
    try:
        return f"Minimized Form: {simplify_logic(sp.sympify(tracked_input('Enter propositional logic expression (e.g., (A & B) | ~A): ')))}"
    except Exception: return "Error, check inputs again."

def cmd_graph_theory() -> str:
    try:
        adj = parse_matrix(tracked_input("Enter Binary Network Adjacency Matrix (Space columns, ';' rows):\nAdjacency Matrix:\n"))
        n = adj.rows
        degrees = [sum(adj.row(i)) for i in range(n)]
        return f"Vertices count (V): {n} | Total Edges (E): {sum(degrees)//2}\nLaplacian Matrix (D - A):\n{sp.Matrix.diag(*degrees) - adj}"
    except Exception: return "Error, check inputs again."

def cmd_probability_distributions() -> str:
    print("Distribution Profiling Options:\n1) Normal  2) Binomial  3) Exponential")
    op = tracked_input("Enter allocation configuration choice: ").strip()
    try:
        if op == "1":
            x, mu, sigma = map(float, tracked_input("Enter parameters separated by spaces 'x value, mean, standard_deviation': ").split())
            pdf = (1 / (sigma * math.sqrt(2 * math.pi))) * math.exp(-0.5 * ((x - mu) / sigma) ** 2)
            cdf = 0.5 * (1 + math.erf((x - mu) / (sigma * math.sqrt(2))))
            return f"PDF (Density): {pdf:.6f} | CDF (Cumulative distribution tracking): {cdf:.6f}"
        elif op == "2":
            k, n, p = tracked_input("Enter binomial parameters separated by spaces 'k successes, n trials, p probability': ").split()
            return f"PMF (Probability Mass): {math.comb(int(n), int(k)) * (float(p) ** int(k)) * ((1 - float(p)) ** (int(n) - int(k))):.6f}"
        elif op == "3":
            x, lmbda = map(float, tracked_input("Enter exponential curve parameters separated by spaces 'x position, lambda rate': ").split())
            return f"PDF (Density): {lmbda * math.exp(-lmbda * x) if x >= 0 else 0.0:.6f}"
        return "Error, check inputs again."
    except Exception: return "Error, check inputs again."

def cmd_linear_regression() -> str:
    try:
        x_vals = [float(x) for x in tracked_input("Enter X structural dataset series coordinates (Separated by spaces): ").split()]
        y_vals = [float(y) for y in tracked_input("Enter Y matching dataset series coordinates (Separated by spaces): ").split()]
        if len(x_vals) != len(y_vals) or len(x_vals) == 0: raise ValueError()
        mx, my = statistics.mean(x_vals), statistics.mean(y_vals)
        slope = sum((x - mx) * (y - my) for x, y in zip(x_vals, y_vals)) / sum((x - mx) ** 2 for x in x_vals)
        intercept = my - (slope * mx)
        r2 = 1 - (sum((y - (slope * x + intercept)) ** 2 for x, y in zip(x_vals, y_vals)) / sum((y - my) ** 2 for y in y_vals))
        return f"OLS Fitted Trendline Equation: Y = {slope:.4f}*X + {intercept:.4f}\nCoefficient of Determination (R^2): {r2:.4f}"
    except Exception: return "Error, check inputs again."

def cmd_numerical_methods() -> str:
    print("Numerical Engine Operations:\n1) Secant Root Guessing  2) Simpson's Definite Integration Rule Approximation")
    op = tracked_input("Enter analysis implementation mode choice: ").strip()
    try:
        if op == "1":
            expr = tracked_input("Enter continuous target objective equation f(x): ")
            x0 = float(tracked_input("Enter first initialization guess point x0: "))
            x1 = float(tracked_input("Enter second bounding guess point x1: "))
            tree = ast.parse(expr, mode="eval")
            f = lambda v: SafeEvaluator({"x": v}).visit(tree)
            for _ in range(100):
                if f(x1) - f(x0) == 0: break
                x_nxt = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
                if abs(x_nxt - x1) < 1e-6: break
                x0, x1 = x1, x_nxt
            return f"Approximated Numerical Root: {x1:.6f}"
        elif op == "2":
            expr = tracked_input("Enter continuous target objective equation function to integrate f(x): ")
            a = float(tracked_input("Enter definite evaluation integral lower boundary (a): "))
            b = float(tracked_input("Enter definite evaluation integral upper boundary (b): "))
            n = int(tracked_input("Enter partition iteration subdivision segments (Must be an even integer) [Default is 100]: ") or 100)
            tree = ast.parse(expr, mode="eval")
            f = lambda v: SafeEvaluator({"x": v}).visit(tree)
            h = (b - a) / n
            res = f(a) + f(b) + sum(4 * f(a + i * h) if i % 2 != 0 else 2 * f(a + i * h) for i in range(1, n))
            return f"Simpson's Rule Area Approximation: {(res * h / 3):.6f}"
        return "Error, check inputs again."
    except Exception: return "Error, check inputs again."

def cmd_financial_math() -> str:
    print("Time-Value-of-Money (TVM) Financial framework profiles:\n1) Future Value (FV)  2) Present Value (PV)  3) Periodic Payment (PMT)")
    op = tracked_input("Enter targeted configuration tracking path choice: ").strip()
    try:
        r = float(tracked_input("Enter interest compounding decimal rate (e.g., 0.05 for 5% interest per cycle): "))
        n = int(tracked_input("Enter quantitative total accumulation compounding operational periods: "))
        if op == "1": return f"Future Value (FV): {(float(tracked_input('Enter existing compounding Present Value (PV): ')) * ((1 + r) ** n)):.4f}"
        elif op == "2": return f"Present Value (PV): {(float(tracked_input('Enter targeted Future Value objective (FV): ')) / ((1 + r) ** n)):.4f}"
        elif op == "3": return f"Periodic Payment (PMT): {(float(tracked_input('Enter total target calculation compound Future Value (FV): ')) / ((((1 + r) ** n) - 1) / r)):.4f}"
        return "Error, check inputs again."
    except Exception: return "Error, check inputs again."

def cmd_ode_solver() -> str:
    ensure_sympy()
    try:
        x, f = sp.Symbol('x'), sp.Function('f')
        return f"Differential Equation General Analytical Solution:\n{sp.dsolve(sp.Eq(sp.sympify(tracked_input('Enter Differential Equation setting equal to 0 (e.g., f(x).diff(x) - 2*f(x)): ')), 0), f(x))}"
    except Exception: return "Error, check inputs again."

def cmd_number_theory() -> str:
    print("Number Theory Operations:\n1) Primality Check  2) GCD & LCM Arrays  3) Modular Multiplicative Inverse")
    op = tracked_input("Enter calculation structural path option choice: ").strip()
    try:
        if op == "1":
            n = int(tracked_input("Enter candidate evaluation target integer value: "))
            return f"Is Prime: {n > 1 and all(n % i != 0 for i in range(2, int(math.isqrt(n)) + 1))}"
        elif op == "2":
            nums = [int(x) for x in tracked_input("Enter series arrays of digits separated by space values: ").split()]
            if len(nums) == 0: raise ValueError()
            g = math.gcd(*nums)
            l = nums[0] if nums else 0
            for x in nums[1:]: l = abs(l * x) // math.gcd(l, x)
            return f"Greatest Common Divisor (GCD): {g} | Least Common Multiple (LCM): {l}"
        elif op == "3":
            a = int(tracked_input("Enter target base coefficient value a: "))
            m = int(tracked_input("Enter mod identity value m: "))
            return f"Modular Inverse (a^-1 mod m): {pow(a, -1, m)}"
        return "Error, check inputs again."
    except Exception: return "Error, check inputs again."

def cmd_signal_processing() -> str:
    try:
        data = [complex(safe_eval(x)) for x in tracked_input("Enter periodic sequence timeline values (Length must be a power of 2, space separated):\nSequence: ").strip().split() if x.strip()]
        if len(data) == 0: raise ValueError()
        out = []
        for idx, val in enumerate(cooley_tukey_fft(data)):
            out.append(f"  Frequency Bin {idx}: {val.real:+.4f} {val.imag:+.4f}j  (Absolute Spectrum Magnitude: {abs(val):.4f})")
        return "\n".join(out)
    except Exception: return "Error, check inputs again."

def cmd_transforms() -> str:
    ensure_sympy()
    print("Functional Analysis Integral Transformations:\n1) Laplace Domain  2) Fourier Domain")
    op = tracked_input("Enter mathematical transform routing mode option choice: ").strip()
    expr = tracked_input("Enter dynamic time/space domain equation f(t) or f(x): ")
    try:
        if op == "1": return f"Laplace Transform F(s): {sp.laplace_transform(sp.sympify(expr), sp.Symbol('t'), sp.Symbol('s'))[0]}"
        elif op == "2": return f"Fourier Transform F(k): {sp.fourier_transform(sp.sympify(expr), sp.Symbol('x'), sp.Symbol('k'))}"
        return "Error, check inputs again."
    except Exception: return "Error, check inputs again."

def cmd_fractal_generator() -> str:
    try:
        print("Rendering High-Resolution Mandelbrot Shaded Space Viewport...")
        w, h = 90, 35
        out = []
        ascii_scale = " .:-=+*#%@@"
        num_levels = len(ascii_scale)
        max_iter = 1000
        aspect_ratio_adjustment = 2.0 
        for y in range(h):
            row = ""
            for x in range(w):
                real = -2.1 + (x * 2.6 / w) * aspect_ratio_adjustment
                imag = -1.2 + (y * 2.4 / h)
                real -= 0.5 
                c = complex(real, imag)
                z = 0j
                escaped = False
                escape_iteration = max_iter
                for i in range(max_iter):
                    z = z*z + c
                    if abs(z) > 2.0:
                        escaped = True
                        escape_iteration = i
                        break
                if not escaped:
                    row += "█"
                else:
                    char_index = min(int(escape_iteration / 15), num_levels - 1)
                    row += ascii_scale[char_index]
            out.append(row)
        return "\n".join(out)
    except Exception: return "Error, check inputs again."


# ==========================================
# Core Injected Modules (25 - 30)
# ==========================================

def cmd_ascii_plotter() -> str:
    try:
        expr_str = tracked_input("Enter continuous explicit function mapping equations f(x) (e.g., sin(x) or x**2 - 2): ")
        x_min = float(tracked_input("Enter minimum horizontal range limit bounding evaluation point (X Min): "))
        x_max = float(tracked_input("Enter maximum horizontal range limit bounding evaluation point (X Max): "))
        w, h = 75, 22
        grid = [[" " for _ in range(w)] for _ in range(h)]
        tree = ast.parse(expr_str, mode="eval")
        x_vals = [x_min + i * (x_max - x_min) / (w - 1) for i in range(w)]
        y_vals = []
        for x in x_vals:
            try: y_vals.append(float(SafeEvaluator({"x": x}).visit(tree)))
            except Exception: y_vals.append(None)
        valid_y = [y for y in y_vals if y is not None and not math.isnan(y) and not math.isinf(y)]
        if not valid_y: return "Error, no valid coordinates calculated inside bounds."
        y_min, y_max = min(valid_y), max(valid_y)
        if y_min == y_max: y_min, y_max = y_min - 1, y_max + 1
        for col in range(w):
            zero_row = int((h - 1) * (1.0 - (0.0 - y_min) / (y_max - y_min)))
            if 0 <= zero_row < h: grid[zero_row][col] = "─"
        for col, x in enumerate(x_vals):
            y = y_vals[col]
            if y is None or math.isnan(y) or math.isinf(y): continue
            row = int((h - 1) * (1.0 - (y - y_min) / (y_max - y_min)))
            if 0 <= row < h: grid[row][col] = "•"
        canvas = [f"[{y_max:.2f}] " + "".join(r) for r in grid]
        canvas.append(f"[{y_min:.2f}] " + "═" * w)
        canvas.append(" " * 8 + f"[{x_min:.2f}]" + " " * (w - len(f"[{x_min:.2f}][{x_max:.2f}]")) + f"[{x_max:.2f}]")
        return "\n".join(canvas)
    except Exception: return "Error, check inputs again."

def cmd_unit_converter() -> str:
    print("Available Dimensional Categories:\n1) Length  2) Mass  3) Time  4) Energy  5) Temperature")
    cat = tracked_input("Choose measurement class index: ").strip()
    try:
        if cat == "5":
            val = float(tracked_input("Enter base tracking temperature value magnitude: "))
            f_u = tracked_input("Enter initial base unit scale (C, F, K): ").strip().upper()
            t_u = tracked_input("Enter objective target conversion unit scale (C, F, K): ").strip().upper()
            c = val if f_u == "C" else (val - 32) * 5/9 if f_u == "F" else val - 273.15
            res = c if t_u == "C" else (c * 9/5) + 32 if t_u == "F" else c + 273.15
            return f"Transformed Scale Value: {res:.6f} °{t_u}"
        cat_map = {"1": "length", "2": "mass", "3": "time", "4": "energy"}
        if cat not in cat_map: return "Error, check inputs again."
        group = _UNIT_GROUPS[cat_map[cat]]
        print(f"Supported labels: {', '.join(group.keys())}")
        val = float(tracked_input("Enter physical scalar numerical value quantity: "))
        f_u = tracked_input("From initial label unit symbol: ").strip().lower()
        t_u = tracked_input("To structural destination unit symbol: ").strip().lower()
        res = val * (group[f_u] / group[t_u])
        return f"Converted Value: {res:.6f} {t_u}"
    except Exception: return "Error, check inputs again."

def cmd_view_registry() -> str:
    if not VARIABLE_REGISTRY: return "The local dynamic variable registry memory is currently empty."
    lines = ["=== Current Persistent Variable Registry Memory ==="]
    for k, v in VARIABLE_REGISTRY.items(): lines.append(f" Variable Label: {k:<12} | Identity Signature Value: {v}")
    return "\n".join(lines)

def cmd_molar_mass_solver() -> str:
    formula_str = tracked_input("Enter chemical formula string compound structure (e.g., H2O, Ca(OH)2): ").strip()
    try:
        element_counts = _parse_formula(formula_str)
        total_mass = 0.0
        breakdown = ["Composition Matrix Weights Breakdown:"]
        for elem, count in element_counts.items():
            if elem not in _PERIODIC_TABLE:
                return f"Error: Atomic identifier element symbol '{elem}' is completely unrecognized."
            w = _PERIODIC_TABLE[elem]
            sub_w = w * count
            total_mass += sub_w
            breakdown.append(f"  • {elem:<3} x {count:>2} | Single: {w:>7.3f} g/mol | Accumulated: {sub_w:>8.3f} g/mol")
        breakdown.append(f"\nTotal Empirical Formula Weight Molar Mass: {total_mass:.4f} g/mol")
        return "\n".join(breakdown)
    except Exception: return "Error, check inputs again."

def cmd_lagrange_interpolation() -> str:
    try:
        x_points = [float(x) for x in tracked_input("Enter base recorded sparse data X domain coordinates: ").split()]
        y_points = [float(y) for y in tracked_input("Enter matching target range source Y domain coordinates: ").split()]
        if len(x_points) != len(y_points) or len(x_points) < 2:
            return "Error, check inputs again."
        target_x = float(tracked_input("Enter target evaluation coordinate point (X target) to solve for: "))
        n = len(x_points)
        interpolated_y = 0.0
        for i in range(n):
            term = y_points[i]
            for j in range(n):
                if i != j:
                    term *= (target_x - x_points[j]) / (x_points[i] - x_points[j])
            interpolated_y += term
        return f"Lagrange Spline Interpolated Output f({target_x}): {interpolated_y:.6f}"
    except Exception: return "Error, check inputs again."

def cmd_markov_simulator() -> str:
    try:
        matrix_str = tracked_input("Enter square stochastic transition probability matrix (Space columns, ';' rows):\nMatrix:\n")
        m = parse_matrix(matrix_str)
        if m.rows != m.cols: return "Error, check inputs again."
        state_str = tracked_input(f"Enter initial structural vector node distribution configuration ({m.rows} values): ")
        state_vector = [float(s) for s in state_str.split()]
        if len(state_vector) != m.rows or abs(sum(state_vector) - 1.0) > 1e-4:
            return "Error, check inputs again."
        steps = int(tracked_input("Enter discrete iteration time step simulation intervals [Default is 10]: ") or 10)
        curr = list(state_vector)
        for _ in range(steps):
            next_state = [0.0] * len(curr)
            for col in range(m.cols):
                for row in range(m.rows):
                    next_state[col] += curr[row] * float(m[row, col])
            curr = next_state
        out = [f"Markov State Distribution Output Matrix After {steps} Simulation Cycles:"]
        for idx, val in enumerate(curr):
            out.append(f"  • State Index Vector Identifier {idx}: {val:.5f} ({val*100:.2f}%)")
        return "\n".join(out)
    except Exception: return "Error, check inputs again."


# ==========================================
# Explanation Step Registry System (Pure Math)
# ==========================================

_STEP_EXPLANATIONS = {
    "1": "Step 1: Identify all values, constants, and operators in the expression.\nStep 2: Respect the fundamental Order of Operations hierarchy—evaluate items inside parentheses first, followed by exponents, roots, multiplication, division, addition, and finally subtraction.",
    "2": "Step 1: Move all expressions to one side of the equals sign so that the equation matches the standard mathematical form: Equation = 0.\nStep 2: Identify whether the equation is linear, quadratic, or transcendental.\nStep 3: Apply algebraic manipulation to systematically isolate the unknown variable.",
    "3": "Step 1: Set the given expression completely equal to zero.\nStep 2: Determine the polynomial degree or type of function to figure out how many possible roots exist.\nStep 3: Solve for the exact locations along the horizontal axis where the graph's curve crosses zero.",
    "4": "Step 1: Identify the primary variable that is changing.\nStep 2: Apply the fundamental laws of calculus (such as the Power Rule, Product Rule, or Chain Rule) to find the slope of the curve.\nStep 3: Produce a new, standalone mathematical function that outputs the exact instantaneous rate of change at any point along the original curve.",
    "5": "Step 1: Apply integration rules to find the antiderivative, which reverses the process of a derivative.\nStep 2: If calculating a definite area, plug the upper limit of integration into this antiderivative function.\nStep 3: Substitute the lower limit of integration into the function as well, and subtract it from the first total to find the precise area trapped beneath the curve.",
    "6": "Step 1: Attempt to plug the target boundary number directly into the function.\nStep 2: If direct substitution results in an undefined fraction (like zero divided by zero), apply algebraic factoring or calculus rules to rewrite the relationship.\nStep 3: Analyze the height that the curve approaches as the input variable draws infinitely closer to the target value.",
    "7": "Step 1: Ensure the matrix forms a perfect square grid (equal number of rows and columns).\nStep 2: For smaller grids, cross-multiply and subtract diagonal combinations. For larger grids, break the structure down into smaller sub-grids.\nStep 3: Reduce the entire grid of numbers down into a single scaling factor that measures how much the transformation stretches areas or volumes.",
    "8": "Step 1: Verify that the grid's scaling factor (determinant) is not equal to zero, proving an inverse mathematically exists.\nStep 2: Replace each coordinate with its cofactor and transpose the grid across its main diagonal.\nStep 3: Divide every single coordinate value by the original determinant to create a reciprocal matrix that completely reverses the original grid's geometric transformations.",
    "9": "Step 1: Subtract an unknown scaling multiplier (lambda) from the main diagonal coordinates of the square matrix grid.\nStep 2: Calculate the determinant of this altered grid to construct a characteristic polynomial equation.\nStep 3: Solve the polynomial roots to find the specific scalar values where vector directions remain completely unchanged during a geometric transformation.",
    "10": "Step 1: Check that the horizontal width (columns) of the first matrix perfectly matches the vertical height (rows) of the second matrix.\nStep 2: Take the first horizontal row of numbers and match them up one-by-one with the first vertical column of numbers.\nStep 3: Multiply each paired set of numbers together, sum up all those products to form a single new coordinate, and repeat this process for every row and column combination.",
    "11": "Step 1: Add all individual values in the data set together and divide by the total number of items to find the Central Mean average.\nStep 2: Measure how far away every single data point sits from that calculated mean, square each of those distances, and average them to establish the Variance.\nStep 3: Take the square root of that variance to find the Standard Deviation, which represents the typical distance data points stray from the center.",
    "12": "Step 1: View a vector field as a collection of arrows spaced across a coordinate plane, where each arrow has its own direction and strength equations.\nStep 2: Apply spatial derivatives across the coordinate directions.\nStep 3: Calculate the Gradient (the steepest uphill path of a surface), the Divergence (the net outward flow or expansion from a single point), or the Curl (the rotational spinning force at a given spot).",
    "13": "Step 1: Identify an equation that describes how a hidden function changes rather than providing the function directly.\nStep 2: Separate the changing variables onto opposite sides of the equation or look for an integrating multiplier.\nStep 3: Integrate both sides of the relationship to reveal the general mathematical formula that governs the system's underlying behavior over time.",
    "14": "Step 1: Take a mathematical function that is defined across time or space coordinates.\nStep 2: Multiply it by a complex exponential twisting factor, and integrate the entire result across an infinite boundary.\nStep 3: Map the original equation into an entirely new geometric frequency domain, exposing hidden periodic patterns, tones, or stability metrics.",
    "15": "Step 1: When an exact algebraic answer is impossible to write out, choose a continuous mathematical function and establish starting boundary coordinates.\nStep 2: Project geometric secant lines to estimate where a curve crosses zero, or divide the area under a curve into precise parabolic strips.\nStep 3: Repeat these geometric approximations over and over, narrowing down the margin of error until the true numeric answer is pinned down.",
    "16": "Step 1: Choose a theoretical probability shape curve (like a bell curve) based on provided real-world parameters like the average center and overall spread.\nStep 2: Evaluate the height of the curve at a specific point to find the probability density.\nStep 3: Calculate the accumulated area underneath the curve from negative infinity up to your target point to find the total cumulative probability percentage.",
    "17": "Step 1: Map out a cloud of scattered data points on a coordinate grid and calculate the exact center average for both axes.\nStep 2: Mathematically minimize the sum of all vertical distances squared between the scattered points and a hypothetical straight line.\nStep 3: Derive the unique slope and starting height to draw a perfect line of best fit through the data, and calculate an R-squared value to measure how closely the points hug that line.",
    "18": "Step 1: Model money as a compounding geometric series that grows or shrinks predictably over distinct intervals of time.\nStep 2: Apply compounding interest formulas to scale existing sums forward into the future, or discount future financial targets backward to figure out what they are worth right now.\nStep 3: Balance periodic streams of matching payments against time-valued interest adjustments.",
    "19": "Step 1: Take a complex sequence of data points gathered over time.\nStep 2: Mathematically split the sequence into odd and even positions, breaking the problem down into smaller periodic pairs.\nStep 3: Apply complex trigonometric angles to reconstruct the data as an accumulated spectrum of perfect sine and cosine waves.",
    "20": "Step 1: Apply the laws of arithmetic and divisibility to a set of whole integers.\nStep 2: Use the ancient Euclidean remainder method to isolate the largest shared factor (GCD) or lowest shared multiple (LCM).\nStep 3: Test whole numbers for primality by checking if any integer factors exist below the square root of the target value.",
    "21": "Step 1: Treat a network as a geometric collection of points (vertices) connected by lines (edges).\nStep 2: Count how many connections attach to each point to build a diagonal map of vertex degrees.\nStep 3: Subtract the basic map of active connections from this degree map to find the network's Laplacian, which mathematically describes how structural dynamics or flows diffuse across the system.",
    "22": "Step 1: Represent a complex logical statement as a truth matrix built out of fundamental TRUE and FALSE combinations.\nStep 2: Apply the laws of Boolean algebra (like absorption and consensus rules) to identify redundancies.\nStep 3: Systematically group shared algebraic combinations to reduce the logical statement down to its shortest, most efficient equivalent form.",
    "23": "Step 1: Map an equation onto a complex two-dimensional number plane built out of real and imaginary axes.\nStep 2: Pinpoint specific coordinate locations (poles) where the math function breaks down and shoots toward infinity.\nStep 3: Evaluate a closed loop path around these points and use calculus residues to calculate the hidden algebraic behavior trapped around the singularities.",
    "24": "Step 1: Define a two-dimensional number coordinate viewport.\nStep 2: For every single point coordinate (c) in that space, run an infinite feedback formula starting at zero: Square the current value and add the original point coordinate.\nStep 3: Track whether the resulting numbers spin off toward infinity or stay trapped in a stable loop, and use the exact speed of escape to mathematically shade a map of chaotic boundaries.",
    "25": "Step 1: Divide a specified horizontal mathematical span into a uniform grid of coordinates.\nStep 2: Calculate the exact vertical height output for each individual sample point along that axis.\nStep 3: Scale the highest and lowest calculated outputs to fit a fixed grid layout, placing single physical markers at each geometric intersection coordinate.",
    "26": "Step 1: Recognize the specific dimension of physics being measured (such as length, mass, or time).\nStep 2: Take the given value and multiply it by a fixed conversion coefficient to translate it into a universal baseline standard measurement scale.\nStep 3: Multiply that baseline standard by the target unit's inverse scale ratio to smoothly reposition the quantity onto a new dimensional coordinate system.",
    "27": "Step 1: Open a direct communication channel to the active memory repository tracking active numerical variables.\nStep 2: Systematically pull every custom text identifier currently mapped in the system.\nStep 3: Output a simple parallel catalog matching each custom label with its exact numerical mathematical equivalent.",
    "28": "Step 1: Parse a compound formula string into its independent atomic elements and count how many times each element appears.\nStep 2: Look up the standard atomic weight of each individual element, which represents the average mass of its atoms based on the periodic table.\nStep 3: Multiply each element's mass by its abundance in the molecule and sum all the totals together to compute the complete molecular weight.",
    "29": "Step 1: Take a collection of scattered data points on a coordinate plane.\nStep 2: Construct a distinct polynomial fraction for each given data point that equals exactly 1 at its own coordinate and exactly 0 at every other data point's coordinate.\nStep 3: Multiply these fractions by their corresponding heights and add them together to create a single, continuous curve that passes perfectly through every single data point.",
    "30": "Step 1: Formulate a grid of probabilities where every row and column combination represents the odds of moving from one state to another, ensuring each row sums to exactly 100%.\nStep 2: Take an initial snapshot vector that describes the current probability distribution of the system.\nStep 3: Repeatedly cross-multiply the probability grid against the state vector across consecutive time intervals to calculate exactly how probabilities redistribute across the system over time."
}


# ==========================================
# Main Orchestration Loop Engine
# ==========================================

COMMAND_REGISTRY: Dict[str, Callable[[], str]] = {
    "1": cmd_safe_eval, "2": cmd_solve_equation, "3": cmd_find_roots,
    "4": cmd_derivative, "5": cmd_integral, "6": cmd_limit,
    "7": cmd_matrix_det, "8": cmd_matrix_inv, "9": cmd_matrix_eigenvals,
    "10": cmd_matrix_multiply, "11": cmd_statistics_summary, "12": cmd_vector_calculus,
    "13": cmd_ode_solver, "14": cmd_transforms, "15": cmd_numerical_methods,
    "16": cmd_probability_distributions, "17": cmd_linear_regression, "18": cmd_financial_math,
    "19": cmd_signal_processing, "20": cmd_number_theory, "21": cmd_graph_theory,
    "22": cmd_boolean_logic, "23": cmd_complex_analysis, "24": cmd_fractal_generator,
    "25": cmd_ascii_plotter, "26": cmd_unit_converter, "27": cmd_view_registry,
    "28": cmd_molar_mass_solver, "29": cmd_lagrange_interpolation, "30": cmd_markov_simulator
}

def main_loop() -> None:
    sys.modules[__name__]._last_numeric_output = None
    sys.modules[__name__]._last_executed_option = None
    
    menu = """=== Advanced Math Calculator ===
1) Evaluate expression               | 16) Probability (PDF/CDF tracking)
2) Solve equation                    | 17) Ordinary Least Squares (OLS)
3) Find roots of expression          | 18) Financial math (TVM frameworks)
4) Derivative                        | 19) Cooley-Tukey Radix-2 DSP FFT
5) Integral                          | 20) Combinatorics & Number Theory
6) Limit                             | 21) Graph Theory Network Dynamics
7) Matrix determinant                | 22) Logic Synthesis Optimization
8) Matrix inverse                    | 23) Conformal Residue Calculus
9) Matrix eigenvalues                | 24) Mandelbrot Chaotic Attractor
10) Matrix multiply                  | 25) ASCII Function Plotter
11) Statistics summary               | 26) Dimensional Unit Converter
12) Vector fields (Grad/Div/Curl)    | 27) View Variable Registry
13) Differential equations (ODE)     | 28) Molar Mass Chemistry Solver
14) Transforms (Laplace/Fourier)     | 29) Lagrange Interpolation Array
15) Numerical tools (Roots/Simpson)  | 30) Markov State Chain Simulator
0) Quit"""
    
    print_menu_next_cycle = True
    
    while True:
        if print_menu_next_cycle:
            print(menu)
            print_menu_next_cycle = False
            
        choice = input("Choose an option (or type 'store' / 'steps'): ").strip()
        if choice == "0": 
            break
            
        if choice == "steps":
            last_opt = getattr(sys.modules[__name__], '_last_executed_option', None)
            print("\n\n" + "="*48 + "\n")
            print(menu)
            print("\n--- Mathematical Step Explanations ---")
            if last_opt and last_opt in _STEP_EXPLANATIONS:
                print(f"[Mathematical Breakdown For Option {last_opt}]")
                print(_STEP_EXPLANATIONS[last_opt])
            else:
                print("No calculations have been performed during this session yet to explain. Run a tool first!")
            print("="*48 + "\n")
            print_menu_next_cycle = False
            continue
            
        if choice.lower() == "store":
            last_val = getattr(sys.modules[__name__], '_last_numeric_output', None)
            if last_val is None:
                print("\n[Registry Alert] There is no active numerical result available to save yet. Run a calculation first.\n")
            else:
                var_name = input(f"What would you like to name the variable for value ({last_val})?: ").strip()
                if var_name.isidentifier() and var_name.lower() not in ["pi", "e", "tau"]:
                    VARIABLE_REGISTRY[var_name] = last_val
                    print(f"Success! Stored: {var_name} = {last_val}\n")
                else:
                    print("Invalid variable name. Must be a single alphanumeric word and not a protected constant.\n")
            
            print("\n\n" + "="*48 + "\n")
            print_menu_next_cycle = True
            continue
            
        if choice in COMMAND_REGISTRY:
            sys.modules[__name__]._input_log = io.StringIO()
            sys.modules[__name__]._last_executed_option = choice
            
            ans = COMMAND_REGISTRY[choice]()
            
            inputs_history = sys.modules[__name__]._input_log.getvalue()
            sys.modules[__name__]._input_log.close()
            
            print("\n\n" + "="*48 + "\n")
            print(menu)
            
            print(f"\n--- Output Results Summary (Choice {choice}) ---")
            if inputs_history.strip():
                print("[Your Input Parameters Below]")
                print(inputs_history.strip())
                print("-" * 30)
            print(ans)
            print("="*48 + "\n")
            
            print_menu_next_cycle = False
        else:
            print("Invalid entry.\n")
            print_menu_next_cycle = True

if __name__ == "__main__":
    try: main_loop()
    except KeyboardInterrupt: sys.exit(0)


