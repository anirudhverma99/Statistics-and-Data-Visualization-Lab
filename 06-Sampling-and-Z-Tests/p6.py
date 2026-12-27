"""Simulate sampling distributions, construct confidence intervals and run Z tests."""

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

SEED = 42
POPULATION_MEAN = 50
POPULATION_SD = 10
SAMPLE_SIZES = (5, 10, 30, 50, 100)
REPETITIONS = 3000
CRITICAL_VALUES = ((90, 1.645), (95, 1.96), (99, 2.576))


def standard_error(size):
    return POPULATION_SD / np.sqrt(size)


def simulate_sampling_distributions(rng):
    """Draw with replacement from the same population at every sample size."""
    population = rng.normal(POPULATION_MEAN, POPULATION_SD, 100000)
    distributions = {}
    for size in SAMPLE_SIZES:
        samples = rng.choice(population, (REPETITIONS, size))
        means = samples.mean(axis=1)
        distributions[size] = means
        print(size, standard_error(size), means.std())
    return distributions


def confidence_intervals(sample):
    """Calculate interval half-widths using the known population SD."""
    mean = sample.mean()
    intervals = {}
    for level, critical_value in CRITICAL_VALUES:
        margin = critical_value * standard_error(len(sample))
        print(level, mean, mean - margin, mean + margin)
        intervals[level] = margin
    return intervals


def report_z_tests(sample):
    """Compare the sample mean and observed proportion to their respective nulls."""
    mean = sample.mean()
    print("Test sample mean", mean)
    mean_z = (mean - POPULATION_MEAN) / standard_error(len(sample))

    observed, null, trials = 0.45, 0.4, 200
    proportion_se = np.sqrt(null * (1 - null) / trials)
    proportion_z = (observed - null) / proportion_se
    for statistic in (mean_z, proportion_z):
        print(statistic, 2 * norm.sf(abs(statistic)))


def plot_results(distributions, mean, intervals):
    fig, (sampling_axis, interval_axis) = plt.subplots(1, 2, figsize=(9, 3.5))
    for size, means in distributions.items():
        sampling_axis.hist(means, 35, histtype="step", density=True, label=size)
    sampling_axis.legend(title="n")
    sampling_axis.set(xlabel="Sample mean", ylabel="Density")

    for level, margin in intervals.items():
        interval_axis.errorbar(mean, str(level), xerr=margin, fmt="o", capsize=6)
    interval_axis.set(xlabel="Population mean (interval estimate)", ylabel="Level (%)")
    fig.tight_layout()
    fig.savefig("p6.png", dpi=180)
    plt.close(fig)


def main():
    rng = np.random.RandomState(SEED)
    distributions = simulate_sampling_distributions(rng)
    interval_sample = rng.normal(POPULATION_MEAN, POPULATION_SD, 100)
    intervals = confidence_intervals(interval_sample)

    # The mean test uses a fresh sample with a different generating mean.
    test_sample = rng.normal(52, POPULATION_SD, 50)
    report_z_tests(test_sample)
    plot_results(distributions, interval_sample.mean(), intervals)


if __name__ == "__main__":
    main()
