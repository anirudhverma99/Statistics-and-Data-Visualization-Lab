import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
np.random.seed(42)
pop = np.random.normal(50,10,100000)
fig,(a,b) = plt.subplots(1,2,figsize=(9,3.5))
# Draw samples with replacement
for n in [5,10,30,50,100]:
    m = np.random.choice(pop,(3000,n)).mean(axis=1)
    print(n,10/np.sqrt(n),m.std())
    a.hist(m,35,histtype='step',density=True,label=n)
a.legend(title='n')
a.set(xlabel='Sample mean',ylabel='Density')
x = np.random.normal(50,10,100).mean()
for level,z in [(90,1.645),(95,1.96),(99,2.576)]:
    print(level,x,x-z,x+z)
    b.errorbar(x,str(level),xerr=z,fmt='o',capsize=6)
b.set(xlabel='Population mean (interval estimate)',ylabel='Level (%)')
y = np.random.normal(52,10,50).mean()
print('Test sample mean',y)
for z in [(y-50)/(10/np.sqrt(50)),(.45-.4)/np.sqrt(.4*.6/200)]:
    print(z,2*norm.sf(abs(z)))
fig.tight_layout()
fig.savefig('p6.png',dpi=180)
