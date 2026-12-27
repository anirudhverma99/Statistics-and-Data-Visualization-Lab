"""Enumerate coin and die outcomes, apply Bayes' rule and simulate fair tosses."""

from itertools import product

import matplotlib.pyplot as plt
import numpy as np

SEED = 42
TRIAL_COUNTS = (10, 100, 1000, 10000)
# Each case gives the prior, true positive rate and false positive rate.
BAYES_CASES = ((0.01, 0.99, 0.05), (0.02, 0.95, 0.04), (0.2, 0.8, 0.1))


def report_coin_probabilities(tosses):
    """Count heads in every equally likely sequence."""
    outcomes = list(product("HT", repeat=tosses))
    heads = np.array([sequence.count("H") for sequence in outcomes])
    print(tosses, "tosses:", outcomes)
    print(
        "All heads, exactly 2, any heads:",
        (heads == tosses).mean(),
        (heads == 2).mean(),
        (heads >= 1).mean(),
    )


def report_dice_probabilities():
    """Evaluate single-die events and ordered pairs of rolls."""
    faces = np.arange(1, 7)
    even = faces % 2 == 0
    above_three = faces > 3
    print(
        "Even, odd, >4, <=3:",
        even.mean(),
        (~even).mean(),
        (faces > 4).mean(),
        (faces <= 3).mean(),
    )
    print(
        "B, joint, union, conditional:",
        above_three.mean(),
        (even & above_three).mean(),
        (even | above_three).mean(),
        even[above_three].mean(),
    )

    first, second = np.array(list(product(faces, repeat=2))).T
    total = first + second
    print(
        "Two dice:",
        (total == 7).mean(),
        (total > 8).mean(),
        (first == second).mean(),
        ((first == 6) | (second == 6)).mean(),
    )


def posterior_percent(prior, sensitivity, false_positive_rate):
    """Return the posterior probability given a positive result, as a percentage."""
    positive = prior * sensitivity + (1 - prior) * false_positive_rate
    return 100 * prior * sensitivity / positive


def plot_running_proportion(counts, proportions):
    fig, axis = plt.subplots(figsize=(9, 3.4))
    axis.semilogx(counts, proportions, label="Running proportion")
    axis.axhline(0.5, color="coral", ls="--", label="Fair coin")
    axis.set(xlabel="Toss count (log scale)", ylabel="Fraction of heads")
    axis.legend()
    fig.tight_layout()
    fig.savefig("p1.png", dpi=180)
    plt.close(fig)


def main():
    for tosses in (2, 3):
        report_coin_probabilities(tosses)
    report_dice_probabilities()
    for case in BAYES_CASES:
        print("Posterior (%)", posterior_percent(*case))

    # Preserve the original draw sequence, including the separate final run.
    rng = np.random.RandomState(SEED)
    for size in TRIAL_COUNTS:
        print(size, rng.binomial(1, 0.5, size).mean())
    counts = np.arange(1, TRIAL_COUNTS[-1] + 1)
    proportions = rng.binomial(1, 0.5, len(counts)).cumsum() / counts
    print("Final running proportion", proportions[-1])
    plot_running_proportion(counts, proportions)


if __name__ == "__main__":
    main()
