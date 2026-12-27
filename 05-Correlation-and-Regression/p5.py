"""Compare judges' ranks and fit regressions for exam marks and EV range."""

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

STUDY_HOURS = np.array([2, 3, 5, 6, 7, 8, 9, 10, 11, 12])
MARKS = np.array([45, 50, 60, 65, 70, 75, 78, 82, 88, 92])
CHARGE = np.arange(10, 101, 10)
RANGE_KM = np.array([28, 62, 87, 123, 148, 182, 208, 245, 268, 302])


def compare_judges():
    first = np.arange(1, 11)
    second = np.array([3, 4, 2, 1, 5, 8, 7, 6, 9, 10])
    print("Judges:", sum((first - second) ** 2), stats.spearmanr(first, second))


def regression_line(x, y):
    """Fit y on x using centered sums and return the slope and intercept."""
    centered_x = x - x.mean()
    centered_y = y - y.mean()
    slope = (centered_x @ centered_y) / (centered_x @ centered_x)
    return slope, y.mean() - slope * x.mean()


def plot_regressions(axes, x, y, fitted_y, fitted_x, xlabel, ylabel):
    fit_axis, residual_axis = axes
    fit_axis.scatter(x, y)
    fit_axis.plot(x, fitted_y, "r-", label="Y on X")
    fit_axis.plot(fitted_x, y, "k--", label="X on Y")
    fit_axis.set(xlabel=xlabel, ylabel=ylabel)
    fit_axis.legend()
    residual_axis.axhline(0, color="grey")
    residual_axis.scatter(x, y - fitted_y, color="teal")
    residual_axis.set(xlabel=xlabel, ylabel=ylabel + " residual")


def analyse_pair(axes, x, y, query, xlabel, ylabel):
    """Fit both directions independently and predict the response at query."""
    slope, intercept = regression_line(x, y)
    reverse_slope, reverse_intercept = regression_line(y, x)
    fitted_y = slope * x + intercept
    fitted_x = reverse_slope * y + reverse_intercept
    prediction = slope * query + intercept
    mse = np.mean((y - fitted_y) ** 2)
    r_squared = slope * reverse_slope

    print(stats.pearsonr(x, y), stats.spearmanr(x, y))
    print(
        slope, intercept, reverse_slope, reverse_intercept, prediction, mse, r_squared
    )
    plot_regressions(axes, x, y, fitted_y, fitted_x, xlabel, ylabel)


def main():
    compare_judges()
    fig, axes = plt.subplots(2, 2, figsize=(9, 5))
    analyse_pair(axes[0], STUDY_HOURS, MARKS, 7.5, "Study (h)", "Marks")
    analyse_pair(axes[1], CHARGE, RANGE_KM, 75, "Charge (%)", "Range (km)")
    fig.tight_layout()
    fig.savefig("p5.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
