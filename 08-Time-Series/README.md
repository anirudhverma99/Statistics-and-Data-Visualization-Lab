# 08 · Time series and seasonal ARIMA

Decompose 72 simulated monthly observations, fit smoothers, test for a unit root and forecast 2023 from the first 60 months.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p8.py
```

The script prints the calculations and writes `p8.png`. Compare the terminal output with the [saved run](p8.txt).

## Results

The seasonal ARIMA forecast has RMSE 4.46 units and MAPE 2.48%. Repeating the previous year gives RMSE 11.23 units.

![Time series and seasonal ARIMA plot](p8.png)

Smoothing errors are in-sample. The forecast evaluation uses a separate 12-month holdout. The model can warn about initial seasonal parameters. The saved run converged.
