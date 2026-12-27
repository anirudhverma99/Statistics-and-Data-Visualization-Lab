"""Decompose a monthly series and evaluate a seasonal ARIMA forecast."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller

SEED = 42
MONTHS = 72
PERIOD = 12
HOLDOUT = 12
MAX_LAG = 20


def generate_series():
    """Combine linear trend, annual seasonality and Gaussian noise."""
    rng = np.random.RandomState(SEED)
    dates = pd.date_range("2018-01-01", periods=MONTHS, freq="MS")
    time = np.arange(MONTHS)
    trend = 100 + 0.8 * time
    seasonal = 20 * np.sin(2 * np.pi * time / PERIOD)
    noise = rng.normal(0, 5, MONTHS)
    return pd.Series(trend + seasonal + noise, index=dates)


def rmse(errors):
    """Root mean squared error in the units of the original series."""
    return np.sqrt((errors**2).mean())


def report_smoothing(series):
    """Compare in-sample trailing averages and additive Holt-Winters smoothing."""
    for window in (3, 6, 12):
        smoothed = series.rolling(window).mean()
        print(window, rmse(series - smoothed))

    model = ExponentialSmoothing(
        series, trend="add", seasonal="add", seasonal_periods=PERIOD
    ).fit()
    print("HW", rmse(series - model.fittedvalues))


def forecast_final_year(series):
    """Fit only on the first 60 months and evaluate against the held-out year."""
    train, test = series.iloc[:-HOLDOUT], series.iloc[-HOLDOUT:]
    model = ARIMA(train, order=(1, 1, 1), seasonal_order=(1, 1, 1, PERIOD)).fit()
    forecast = model.forecast(HOLDOUT)
    errors = test - forecast
    print(model.mle_retvals["converged"], model.aic, model.bic)
    print(rmse(errors), 100 * abs(errors / test).mean(), errors.mean())

    # Compare matching months by position because the two years have different dates.
    baseline = train.values[-PERIOD:]
    print("Seasonal naive", rmse(test.values - baseline))
    print(pd.DataFrame({"actual": test, "forecast": forecast}).round(2))
    return forecast


def plot_diagnostics(series, components, differences, forecast):
    fig, axes = plt.subplots(3, 2, figsize=(11, 7))
    panels = [
        (components.trend, "Trend"),
        (components.seasonal, "Seasonal effect"),
        (components.resid, "Residual"),
    ]
    for axis, (values, title) in zip(axes.flat, panels):
        axis.plot(series.index, values)
        axis.set(ylabel=title + " (units)", xlabel="Year")

    comparison = axes[1, 1]
    recent = series.iloc[-2 * PERIOD :]
    comparison.plot(recent.index, recent, label="Actual")
    comparison.plot(forecast.index, forecast, "o--", ms=3, label="Forecast")
    comparison.set(ylabel="Value (units)", xlabel="Month")
    comparison.tick_params(axis="x", labelrotation=30)
    comparison.legend()

    plot_acf(differences, lags=MAX_LAG, ax=axes[2, 0])
    plot_pacf(differences, lags=MAX_LAG, ax=axes[2, 1], method="ywm")
    for axis in axes[2]:
        axis.set(xlabel="Lag (months)", ylabel="Coefficient")
    fig.tight_layout()
    fig.savefig("p8.png", dpi=180)
    plt.close(fig)


def main():
    series = generate_series()
    components = seasonal_decompose(series, period=PERIOD)
    print(
        components.trend.min(),
        components.trend.max(),
        components.seasonal.min(),
        components.resid.std(),
    )
    report_smoothing(series)

    differences = series.diff().dropna()
    for sample in (series, differences):
        print("ADF", adfuller(sample, autolag="AIC")[:3])

    forecast = forecast_final_year(series)
    plot_diagnostics(series, components, differences, forecast)


if __name__ == "__main__":
    main()
