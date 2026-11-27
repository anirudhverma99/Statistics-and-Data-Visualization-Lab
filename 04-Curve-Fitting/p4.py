import numpy as np
import matplotlib.pyplot as plt
np.random.seed(42)
fig, axes = plt.subplots(2,2,figsize=(9,5.4))
for ax,(name,x,f,s) in zip(axes.flat,[
    ('Linear',np.linspace(1,10,20),lambda x:2.5*x+1.8,1.5),
    ('Quadratic',np.linspace(-3,3,25),lambda x:1.5*x*x-2*x+3,1),
    ('Exponential',np.linspace(0,3,20),lambda x:2*np.exp(.8*x),.5),
    ('Power',np.linspace(.5,5,20),lambda x:1.5*x**2.3,.5)]):
    y = f(x)+np.random.normal(0,s,len(x))
    # Linearize the two multiplicative models
    if name in ['Power','Exponential']:
        u = np.log(x) if name=='Power' else x
        b,c = np.polyfit(u,np.log(y),1)
        coef = [np.exp(c),b]
        fit = np.exp(c+b*u)
    else:
        coef = np.polyfit(x,y,2 if name=='Quadratic' else 1)
        fit = np.polyval(coef,x)
    e = y-fit
    print(name,coef,1-e@e/sum((y-y.mean())**2),
          np.sqrt(np.mean(e**2)),max(abs(e)))
    ax.scatter(x,y,s=14,label='Observed')
    ax.plot(x,fit,color='coral',label='Fit')
    ax.vlines(x,y,fit,color='grey',alpha=.6)
    ax.set(title=name,xlabel='x',ylabel='y')
axes[0,0].legend()
fig.tight_layout()
fig.savefig('p4.png',dpi=180)
