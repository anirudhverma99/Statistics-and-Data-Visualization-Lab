# 01 · Probability and Bayes’ theorem

Enumerate fair coin and dice outcomes, simulate 10,000 tosses and update class probabilities using Bayes’ theorem.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p1.py
```

The script prints the calculations and writes `p1.png`. Compare the terminal output with the [saved run](p1.txt).

## Results

The running fraction of heads ends at 0.5059. A positive test with 1% prevalence gives a posterior of 16.67%. The spam example gives 66.67% after observing “offer”.

![Probability and Bayes’ theorem plot](p1.png)

The individual toss experiments and the cumulative plot use separate draws. The diagnostic examples use hypothetical rates.
