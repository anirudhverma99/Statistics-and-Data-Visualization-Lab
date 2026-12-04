# 05 · Correlation and regression

Compare two judges’ rankings and fit regression lines for study hours versus marks and EV battery charge versus range.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p5.py
```

The script prints the calculations and writes `p5.png`. Compare the terminal output with the [saved run](p5.txt).

## Results

The predicted score at 7.5 hours is 71.43 marks. At 75% charge the estimated range is 225.75 km.

![Correlation and regression plot](p5.png)

Each regression summary lists the forward slope and intercept, reverse slope and intercept, prediction, training MSE and R². The ten examples per regression do not establish causation.
