# 07 · Student’s t and chi-square tests

Compare one-sample, pooled independent and paired t tests. Test die fairness and independence in a two-by-two contingency table.

## Run

From this folder with a Python 3.12 virtual environment active, run

```bash
python -m pip install -r requirements.txt
python p7.py
```

The script prints the calculations and writes `p7.png`. Compare the terminal output with the [saved run](p7.txt).

## Results

The paired mean change is −7.1 mmHg. The die test gives χ² = 5.16 and p = 0.3967, consistent with a fair die.

![Student’s t and chi-square tests plot](p7.png)

These are classroom observations. The paired alternative tests for a decrease. The independence test uses Yates’ correction.
