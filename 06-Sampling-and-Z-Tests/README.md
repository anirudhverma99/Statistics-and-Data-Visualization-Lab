# 06 · Sampling distributions and Z tests

Compare simulated and theoretical standard errors, construct confidence intervals and perform two-sided tests for a mean and a proportion.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p6.py
```

The script prints the calculations and writes `p6.png`. Compare the terminal output with the [saved run](p6.txt).

## Results

The 95% interval is [47.4093, 51.3293]. The mean and proportion tests give p-values of 0.6470 and 0.1489. Neither rejects its null at 5%.

![Sampling distributions and Z tests plot](p6.png)

The sampling study uses 3,000 samples per size. The confidence interval and mean test use separate samples.
