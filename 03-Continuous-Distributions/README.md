# 03 · Continuous distributions and the central limit theorem

Estimate shaft rejection rates, calculate inter-arrival probabilities and simulate batch processing times.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p3.py
```

Launch the interactive app with `python -m streamlit run app.py`. Select a module in the sidebar and adjust its inputs.

The script prints the calculations and writes `p3.png`. Compare the terminal output with the [saved run](p3.txt).

## Results

About 4.55% of shafts fall outside tolerance. The mean wait is 5 seconds. The simulated standard error for batches of 30 is 0.90979 minutes.

![Continuous distributions and the central limit theorem plot](p3.png)

The output lists diameter density, acceptance, lower and upper tails, rejection percent, wait mean and variance, arrival probability, survival, conditional survival, batch mean, simulated SE and theoretical SE. Warehouse times are independent exponential draws averaging five minutes.
