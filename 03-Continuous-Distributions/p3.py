import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, expon
def analyse(mu=10, sd=.05, lo=9.9, hi=10.1, point=10,
            rate=12, t=5, t1=3, t2=8, n=30):
    if sd<=0 or lo>=hi or rate<=0 or min(t,t1)<0 or t2<t1 or n<1:
        raise ValueError('Check limits, time, rate and sample size.')
    a, b = norm(mu,sd), expon(scale=60/rate)
    left, right = a.cdf(lo), a.sf(hi)
    # Simulate independent batches with mean 5 minutes per item
    rng = np.random.default_rng(42)
    m = rng.exponential(5,(5000,n)).mean(axis=1)
    fig, axes = plt.subplots(1,3,figsize=(11,3.8))
    for ax,dist,x,label in [
        (axes[0],a,np.linspace(mu-4*sd,mu+4*sd,500),'Diameter (mm)'),
        (axes[1],b,np.linspace(0,6*b.mean(),500),'Wait (s)')]:
        y = dist.pdf(x)
        ax.plot(x,y)
        mask = (x>=lo)&(x<=hi) if dist is a else x<=t
        ax.fill_between(x,y,where=mask,color='teal',alpha=.6)
        ax.fill_between(x,y,where=~mask,color='coral',alpha=.6)
        ax.set(xlabel=label,ylabel='Density')
    axes[2].hist(m,35,density=True,color='teal',alpha=.6)
    z = np.linspace(m.min(),m.max(),300)
    axes[2].plot(z,norm.pdf(z,5,5/np.sqrt(n)),color='coral')
    axes[2].set(xlabel='Batch mean (min)',ylabel='Density')
    fig.tight_layout()
    return fig, [a.pdf(point),1-left-right,left,right,100*(left+right),
                 b.mean(),b.var(),b.cdf(t),b.sf(t),b.sf(t2-t1),
                 m.mean(),m.std(),5/np.sqrt(n)]
if __name__=='__main__':
    fig, values = analyse()
    print(values)
    fig.savefig('p3.png',dpi=180)
