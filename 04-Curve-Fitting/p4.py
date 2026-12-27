"""Fit four least-squares models to separate synthetic datasets."""

import matplotlib.pyplot as plt
import numpy as np

SEED = 42


def datasets():
    """Generate observations in the same order as the original lab."""
    rng = np.random.RandomState(SEED)
    x = np.linspace(1, 10, 20)
    yield "Linear", x, 2.5 * x + 1.8 + rng.normal(0, 1.5, len(x))

    x = np.linspace(-3, 3, 25)
    yield "Quadratic", x, 1.5 * x * x - 2 * x + 3 + rng.normal(0, 1, len(x))

    x = np.linspace(0, 3, 20)
    yield "Exponential", x, 2 * np.exp(0.8 * x) + rng.normal(0, 0.5, len(x))

    x = np.linspace(0.5, 5, 20)
    yield "Power", x, 1.5 * x**2.3 + rng.normal(0, 0.5, len(x))


def fit_curve(name, x, y):
    """Return coefficients and fitted values on the original response scale."""
    if name in ("Exponential", "Power"):
        # Both models become straight lines after transforming the response.
        predictor = np.log(x) if name == "Power" else x
        slope, intercept = np.polyfit(predictor, np.log(y), 1)
        return [np.exp(intercept), slope], np.exp(intercept + slope * predictor)

    degree = {"Linear": 1, "Quadratic": 2}[name]
    coefficients = np.polyfit(x, y, degree)
    return coefficients, np.polyval(coefficients, x)


def fit_metrics(observed, fitted):
    """Calculate R², root mean squared error and maximum absolute error."""
    residuals = observed - fitted
    total_variation = sum((observed - observed.mean()) ** 2)
    r_squared = 1 - (residuals @ residuals) / total_variation
    rmse = np.sqrt(np.mean(residuals**2))
    return r_squared, rmse, max(abs(residuals))


def plot_fit(axis, name, x, y, fitted):
    axis.scatter(x, y, s=14, label="Observed")
    axis.plot(x, fitted, color="coral", label="Fit")
    axis.vlines(x, y, fitted, color="grey", alpha=0.6)
    axis.set(title=name, xlabel="x", ylabel="y")


def main():
    fig, axes = plt.subplots(2, 2, figsize=(9, 5.4))
    for axis, (name, x, y) in zip(axes.flat, datasets()):
        coefficients, fitted = fit_curve(name, x, y)
        print(name, coefficients, *fit_metrics(y, fitted))
        plot_fit(axis, name, x, y, fitted)
    axes[0, 0].legend()
    fig.tight_layout()
    fig.savefig("p4.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
