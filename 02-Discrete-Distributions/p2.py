"""Compare binomial, Poisson and geometric probability masses."""

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

SEED = 42
TRIALS = 20
POISSON_RATES = (1, 3, 5, 10)
SAMPLE_SIZE = 5000


def report_statistics(binomial, geometric):
    """Print exact moments and probabilities, then sample Poisson counts."""
    print(
        "Mean, variance, second moment, skewness:",
        binomial.mean(),
        binomial.var(),
        binomial.moment(2),
        binomial.stats("s"),
    )
    print("P(X=7), P(X<=10):", binomial.pmf(7), binomial.cdf(10))
    print("Mean, P(T=1), P(T>5):", geometric.mean(), geometric.pmf(1), geometric.sf(5))
    rng = np.random.RandomState(SEED)
    for rate in POISSON_RATES:
        print(rate, rng.poisson(rate, SAMPLE_SIZE).mean())


def plot_distributions(binomial, geometric):
    """Use a common upper limit of 20 for the three panels."""
    fig, (successes, events, waiting) = plt.subplots(1, 3, figsize=(11, 3.8))
    counts = np.arange(TRIALS + 1)
    successes.bar(counts, binomial.pmf(counts))
    successes.set(xlabel="Successes", ylabel="Probability", title="Binomial")
    for rate in POISSON_RATES:
        events.plot(counts, stats.poisson.pmf(counts, rate), "o-", ms=3, label=rate)
    events.legend(title="Rate")
    events.set(xlabel="Events per interval", title="Poisson")

    # The first success can occur on trial one or later.
    trials = counts[1:]
    waiting.bar(trials, geometric.pmf(trials), color="teal")
    waiting.set(xlabel="First successful trial", title="Geometric")
    fig.tight_layout()
    fig.savefig("p2.png", dpi=180)
    plt.close(fig)


def main():
    binomial = stats.binom(TRIALS, 0.35)
    geometric = stats.geom(0.3)
    report_statistics(binomial, geometric)
    plot_distributions(binomial, geometric)


if __name__ == "__main__":
    main()
