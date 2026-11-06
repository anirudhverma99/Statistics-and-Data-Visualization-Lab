import numpy as np
import matplotlib.pyplot as plt
from itertools import product
np.random.seed(42)
# Enumerate equally likely outcomes
for k in [2, 3]:
    h = np.array([s.count('H') for s in product('HT', repeat=k)])
    print(k, 'tosses:', list(product('HT', repeat=k)))
    print('All heads, exactly 2, any heads:', (h==k).mean(),
          (h==2).mean(), (h>=1).mean())
d = np.arange(1,7)
a, b = d%2==0, d>3
print('Even, odd, >4, <=3:', a.mean(), (~a).mean(),
      (d>4).mean(), (d<=3).mean())
print('B, joint, union, conditional:', b.mean(), (a&b).mean(),
      (a|b).mean(), a[b].mean())
u,v = np.array(list(product(d, repeat=2))).T
print('Two dice:', (u+v==7).mean(), (u+v>8).mean(),
      (u==v).mean(), ((u==6)|(v==6)).mean())
# Prior, true positive rate and false positive rate
for p,t,f in [(.01,.99,.05),(.02,.95,.04),(.2,.8,.1)]:
    print('Posterior (%)', 100*p*t/(p*t+(1-p)*f))
for n in [10,100,1000,10000]:
    print(n, np.random.binomial(1,.5,n).mean())
i = np.arange(1,10001)
q = np.random.binomial(1,.5,len(i)).cumsum()/i
print('Final running proportion', q[-1])
plt.figure(figsize=(9,3.4))
plt.semilogx(i,q,label='Running proportion')
plt.axhline(.5,color='coral',ls='--',label='Fair coin')
plt.xlabel('Toss count (log scale)')
plt.ylabel('Fraction of heads')
plt.legend()
plt.tight_layout()
plt.savefig('p1.png',dpi=180)
