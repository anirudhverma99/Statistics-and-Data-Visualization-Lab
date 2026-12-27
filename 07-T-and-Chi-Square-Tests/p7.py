"""Run three t tests, a die fairness test and a test of independence."""

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

SCORES = np.array([72, 68, 75, 80, 65, 70, 78, 74, 69, 73, 77, 71])
GROUP_A = np.array([85, 80, 78, 92, 88, 76, 82, 79, 90, 84])
GROUP_B = np.array([78, 75, 70, 85, 80, 72, 77, 73, 83, 76])
BEFORE = np.array([140, 138, 145, 150, 142, 148, 135, 155, 143, 137])
AFTER = np.array([132, 130, 138, 145, 136, 140, 128, 148, 135, 130])
DIE_COUNTS = [52, 48, 45, 55, 60, 40]
CONTINGENCY_TABLE = np.array([[30, 170], [70, 130]])


def report_t_tests():
    """Use a pooled two-sample test and a directional paired test."""
    print(
        SCORES.mean(),
        SCORES.std(ddof=1),
        GROUP_A.mean() - GROUP_B.mean(),
        (AFTER - BEFORE).mean(),
    )
    one_sample = stats.ttest_1samp(SCORES, 70)
    independent = stats.ttest_ind(GROUP_A, GROUP_B, equal_var=True)
    print(one_sample, independent)
    # The alternative is a decrease, so the after measurements come first.
    print(stats.ttest_rel(AFTER, BEFORE, alternative="less"))


def report_chi_square_tests():
    """Compare die counts to uniform frequencies and test independence with Yates' correction."""
    critical_value = stats.chi2.ppf(0.95, len(DIE_COUNTS) - 1)
    print(stats.chisquare(DIE_COUNTS), critical_value)

    statistic, p_value, degrees, expected = stats.chi2_contingency(
        CONTINGENCY_TABLE, correction=True
    )
    association = np.sqrt(statistic / CONTINGENCY_TABLE.sum())
    print(statistic, p_value, degrees, expected, association)


def plot_observations():
    fig, (pressure, rolls) = plt.subplots(1, 2, figsize=(9, 3.4))
    pairs = range(1, len(BEFORE) + 1)
    for readings, label in [(BEFORE, "Before"), (AFTER, "After")]:
        pressure.plot(pairs, readings, "o-", label=label)
    pressure.set(xlabel="Pair number", ylabel="Blood pressure (mmHg)")
    pressure.legend()

    faces = range(1, len(DIE_COUNTS) + 1)
    rolls.bar(faces, DIE_COUNTS, label="Observed")
    rolls.axhline(np.mean(DIE_COUNTS), color="coral", ls="--", label="Expected")
    rolls.set(xlabel="Die face", ylabel="Count")
    rolls.legend()
    fig.tight_layout()
    fig.savefig("p7.png", dpi=180)
    plt.close(fig)


def main():
    report_t_tests()
    report_chi_square_tests()
    plot_observations()


if __name__ == "__main__":
    main()
