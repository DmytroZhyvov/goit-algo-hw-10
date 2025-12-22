import matplotlib.pyplot as plt
import numpy as np
import random

try:
    import scipy.integrate as spi

    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False


def f(x):
    return x**2


a = 0
b = 2

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()

ax.plot(x, y, "r", linewidth=2)

ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color="gray", alpha=0.3)

ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel("x")
ax.set_ylabel("f(x)")

ax.axvline(x=a, color="gray", linestyle="--")
ax.axvline(x=b, color="gray", linestyle="--")
ax.set_title("Графік інтегрування f(x) = x^2 від " + str(a) + " до " + str(b))
plt.grid()
plt.show()


def monte_carlo_integral(f, a, b, n: int = 200_000, seed: int = 42):
    """Estimate the definite integral of f(x) on [a, b] using the Monte Carlo method."""
    random.seed(seed)

    y_max = max(f(a), f(b))

    hits = 0
    for _ in range(n):
        x = random.uniform(a, b)
        y = random.uniform(0, y_max)
        if y <= f(x):
            hits += 1

    rect_area = (b - a) * y_max
    return rect_area * (hits / n)


def analytic_integral_x2(a, b):
    return (b**3 - a**3) / 3


if __name__ == "__main__":
    n = 200_000

    mc = monte_carlo_integral(f, a, b, n=n, seed=42)
    analytic = analytic_integral_x2(a, b)

    print(f"Monte Carlo (n={n}): {mc}")
    print(f"Analytic:            {analytic}")
    print(f"Abs diff:            {abs(mc - analytic)}")
