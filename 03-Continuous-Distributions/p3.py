"""Continuous probability models shared by the lab script and Streamlit app."""

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import expon, norm

SEED = 42
BATCH_COUNT = 5000
MEAN_MINUTES = 5


def simulate_batch_means(batch_size):
    """Average independent exponential processing times within each batch."""
    rng = np.random.default_rng(SEED)
    times = rng.exponential(MEAN_MINUTES, (BATCH_COUNT, batch_size))
    return times.mean(axis=1)


def plot_density(axis, distribution, grid, selected, label):
    """Shade the selected interval in teal and the remaining area in coral."""
    density = distribution.pdf(grid)
    axis.plot(grid, density)
    axis.fill_between(grid, density, where=selected, color="teal", alpha=0.6)
    axis.fill_between(grid, density, where=~selected, color="coral", alpha=0.6)
    axis.set(xlabel=label, ylabel="Density")


def plot_batch_means(axis, means, standard_error):
    axis.hist(means, 35, density=True, color="teal", alpha=0.6)
    grid = np.linspace(means.min(), means.max(), 300)
    axis.plot(grid, norm.pdf(grid, MEAN_MINUTES, standard_error), color="coral")
    axis.set(xlabel="Batch mean (min)", ylabel="Density")


def analyse(mu=10, sd=0.05, lo=9.9, hi=10.1, point=10, rate=12, t=5, t1=3, t2=8, n=30):
    """Return the figure and the original ordered list of 5 shaft, 5 wait and 3 batch statistics.

    Diameters use millimetres. The arrival rate is per minute and waits are in seconds.
    """
    if sd <= 0 or lo >= hi or rate <= 0 or min(t, t1) < 0 or t2 < t1 or n < 1:
        raise ValueError("Check limits, time, rate and sample size.")

    diameter = norm(mu, sd)
    below, above = diameter.cdf(lo), diameter.sf(hi)
    shaft_stats = [
        diameter.pdf(point),
        1 - below - above,
        below,
        above,
        100 * (below + above),
    ]

    wait = expon(scale=60 / rate)
    # The exponential distribution is memoryless, so only the extra wait matters.
    wait_stats = [wait.mean(), wait.var(), wait.cdf(t), wait.sf(t), wait.sf(t2 - t1)]

    means = simulate_batch_means(n)
    standard_error = MEAN_MINUTES / np.sqrt(n)
    batch_stats = [means.mean(), means.std(), standard_error]

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
    sizes = np.linspace(mu - 4 * sd, mu + 4 * sd, 500)
    seconds = np.linspace(0, 6 * wait.mean(), 500)
    plot_density(
        axes[0], diameter, sizes, (sizes >= lo) & (sizes <= hi), "Diameter (mm)"
    )
    plot_density(axes[1], wait, seconds, seconds <= t, "Wait (s)")
    plot_batch_means(axes[2], means, standard_error)
    fig.tight_layout()
    return fig, shaft_stats + wait_stats + batch_stats


def main():
    fig, values = analyse()
    print(values)
    fig.savefig("p3.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
