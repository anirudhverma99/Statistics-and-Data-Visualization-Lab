# 02 · Discrete probability distributions

Compare a binomial count with 20 trials and success probability 0.35, Poisson counts at four rates and the trial of first success with probability 0.30.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p2.py
```

The script prints the calculations and writes `p2.png`. Compare the terminal output with the [saved run](p2.txt).

## Results

The binomial mean is 7 and the probability of exactly seven successes is 0.18440. The probability of waiting more than five trials is 0.16807.

![Discrete probability distributions plot](p2.png)

Each Poisson mean uses 5,000 independent simulated counts. The figure truncates the infinite supports for readability.
