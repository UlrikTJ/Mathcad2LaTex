import pytest

from mathcad_to_latex import convert_mathcad_to_latex, refine_latex


@pytest.mark.parametrize("mathcad, latex", [
    ("x + y", r"x + y"),
    ("α + β", r"\alpha + \beta"),
    ("(+ a b c)", r"a + b + c"),
    ("(/ x y)", r"\frac{x}{y}"),
    ("(^ x 2)", r"{x}^{2}"),
    ("(+ (* 2 x) (/ y z))", r"2 \cdot x + \frac{y}{z}"),
    ("(@NTHROOT 3 x)", r"\sqrt[3]{x}"),
    ("(@LEQ x y)", r"x \leq y"),
    ("(@APPLY sin (@ARGS x))", r"\sin(x)"),
    ("(@INTEGRAL 0 1 x^2 x)", r"\displaystyle\int_{0}^{1} x^{2} \, dx"),
])
def test_convert(mathcad, latex):
    assert convert_mathcad_to_latex(mathcad) == latex


@pytest.mark.parametrize("rough, refined", [
    ("a+b+c", "a + b + c"),
    (r"a\cdot{b}", r"a \cdot {b}"),
    (r"a \cdots b", r"a \cdots b"),
])
def test_operator_spacing(rough, refined):
    assert refine_latex(rough) == refined
