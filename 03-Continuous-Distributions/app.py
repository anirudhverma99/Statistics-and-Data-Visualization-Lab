"""Interactive views of the three models in Program 3."""

import matplotlib.pyplot as plt
import streamlit as st
from p3 import analyse


def field(label, default):
    return st.sidebar.number_input(label, value=float(default), format="%.4f")


def show_panel(fig, index):
    """Expand the selected panel from the original three-panel figure."""
    for position, axis in enumerate(fig.axes):
        axis.set_visible(position == index)
    fig.set_layout_engine(None)
    fig.axes[index].set_position([0.12, 0.18, 0.83, 0.76])
    fig.set_size_inches(8, 4)
    st.pyplot(fig)
    plt.close(fig)


def manufacturing():
    st.write(
        "Estimate the proportion of shafts that meet the specifications around a 10 mm target."
    )
    st.latex(r"P(L<X<U)=\Phi((U-\mu)/\sigma)-\Phi((L-\mu)/\sigma)")
    mean = field("Mean (mm)", 10)
    deviation = field("SD (mm)", 0.05)
    lower = field("Lower (mm)", 9.9)
    upper = field("Upper (mm)", 10.1)
    point = field("Selected diameter (mm)", 10)
    if deviation <= 0 or lower >= upper:
        st.error("Use a positive SD and increasing limits.")
        return

    fig, values = analyse(mean, deviation, lower, upper, point)
    density, within, below, above, defects = values[:5]
    st.write(
        f"Density {density:.5g} per mm. Within limits {within:.3%}. "
        f"Below {below:.3%}. Above {above:.3%}."
    )
    st.write(
        f"Expect {defects:.3f}% outside tolerance. "
        "Teal shows acceptable diameters and orange shows defects."
    )
    show_panel(fig, 0)


def cloud():
    st.write(
        "Assume a constant-rate Poisson process. Measure time to the next arrival, "
        "distinct from server response time."
    )
    st.latex(r"P(T>t)=e^{-\lambda t/60},\quad E[T]=60/\lambda")
    rate = field("Requests/min", 12)
    threshold = field("Wait (s)", 5)
    earlier = field("Earlier (s)", 3)
    later = field("Later (s)", 8)
    if rate <= 0 or min(threshold, earlier) < 0 or later < earlier:
        st.error("Use a positive rate, nonnegative times and ordered thresholds.")
        return

    fig, values = analyse(rate=rate, t=threshold, t1=earlier, t2=later)
    mean, variance, arrival, survival, conditional = values[5:10]
    st.write(
        f"Mean {mean:.3g} s. Variance {variance:.3g} s². "
        f"Arrival by {threshold:g} s (teal) {arrival:.3%}. Longer wait {survival:.3%}."
    )
    st.write(
        f"Given no arrival by {earlier:g} s, the chance of waiting past {later:g} s "
        f"is {conditional:.3%}. Only the additional wait matters."
    )
    show_panel(fig, 1)


def warehouse():
    st.write(
        "Compare 5,000 simulated batches of independent exponential processing times "
        "averaging 5 minutes per item."
    )
    st.latex(r"SE(\bar X)=5/\sqrt n")
    size = st.sidebar.slider("Items per batch", 1, 200, 30)
    fig, values = analyse(n=size)
    mean, simulated, theoretical = values[10:]
    st.write(
        f"Mean {mean:.4f} min. Simulated SE {simulated:.4f} min. "
        f"Theoretical SE {theoretical:.4f} min."
    )
    st.write(
        "Compare the histogram with the orange normal approximation as batch size grows."
    )
    show_panel(fig, 2)


def main():
    st.set_page_config(layout="wide")
    st.title("Continuous Probability Distributions: Industry Applications")
    modules = {
        "Manufacturing quality control": manufacturing,
        "Cloud request inter-arrival time": cloud,
        "Warehouse processing time": warehouse,
    }
    page = st.sidebar.radio("Explore", ["Home", *modules])
    if page == "Home":
        st.write(
            "Choose a module in the sidebar. Change an input to recalculate the results."
        )
        st.write("1. How many shafts meet a diameter tolerance?")
        st.write("2. How long until the next cloud request?")
        st.write("3. How stable is the mean time across a batch?")
        return
    st.header(page)
    modules[page]()


if __name__ == "__main__":
    main()
