# 04 · Least-squares curve fitting

Fit linear, quadratic, exponential and power curves to four separate synthetic datasets.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p4.py
```

The script prints the calculations and writes `p4.png`. Compare the terminal output with the [saved run](p4.txt).

## Results

The linear fit is y = 2.1847x + 3.2771 with R² = 0.9667. The power fit has a maximum absolute error of 6.35 units.

![Least-squares curve fitting plot](p4.png)

Each row shows coefficients, R², RMSE and maximum absolute residual. The exponential and power models use log transforms. Their errors are evaluated on the original scale.
