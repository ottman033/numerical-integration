# Numerical Integration

Two simple Python programs to approximate definite integrals:

- `composite_trapezoidal.py` – composite trapezoidal rule
- `composite_simpson.py` – composite Simpson's rule

## Run

```bash
python composite_trapezoidal.py
python composite_simpson.py
```

## Use

```python
from composite_trapezoidal import composite_trapezoidal
from composite_simpson import composite_simpson

composite_trapezoidal(f, a, b, n)
composite_simpson(f, a, b, n)
```

`f` is the function, `a` and `b` are the limits, `n` is the number of subintervals. For Simpson, `n` must be even.
