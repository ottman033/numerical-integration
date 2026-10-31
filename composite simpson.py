import math


def composite_simpson(f, a, b, n):
    """Approximate the integral of f on [a, b] using n subintervals (n must be even)."""
    if n % 2 != 0:
        raise ValueError("n must be even for Simpson's rule")
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        x = a + i * h
        total += 4 * f(x) if i % 2 == 1 else 2 * f(x)  # odd -> 4, even -> 2
    return h / 3 * total


if __name__ == "__main__":
    # (name, function, a, b, exact value)
    examples = [
        ("sin(x) on [0, pi]", math.sin, 0, math.pi, 2.0),
        ("x^2 on [0, 3]", lambda x: x**2, 0, 3, 9.0),
        ("e^x on [0, 1]", math.exp, 0, 1, math.e - 1),
    ]

    for name, f, a, b, exact in examples:
        print(f"\nIntegral of {name} (exact = {exact:.8f})")
        for n in (4, 16, 64):
            approx = composite_simpson(f, a, b, n)
            print(f"  n={n:3d}  approx={approx:.8f}  error={abs(approx - exact):.2e}")
