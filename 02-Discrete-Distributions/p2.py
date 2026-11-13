import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
np.random.seed(42)
b = stats.binom(20,.35)
g = stats.geom(.3)
print('Mean, variance, second moment, skewness:',
      b.mean(), b.var(), b.moment(2), b.stats('s'))
print('P(X=7), P(X<=10):', b.pmf(7), b.cdf(10))
print('Mean, P(T=1), P(T>5):', g.mean(), g.pmf(1), g.sf(5))
fig, ax = plt.subplots(1,3,figsize=(11,3.8))
# Compare point probabilities on each support
x = np.arange(21)
ax[0].bar(x,b.pmf(x))
ax[0].set(xlabel='Successes',ylabel='Probability',title='Binomial')
for rate in [1,3,5,10]:
    sample = np.random.poisson(rate,5000)
    print(rate, sample.mean())
    ax[1].plot(x,stats.poisson.pmf(x,rate),'o-',ms=3,label=rate)
ax[1].legend(title='Rate')
ax[1].set(xlabel='Events per interval',title='Poisson')
ax[2].bar(x[1:],g.pmf(x[1:]),color='teal')
ax[2].set(xlabel='First successful trial',title='Geometric')
fig.tight_layout()
fig.savefig('p2.png',dpi=180)
