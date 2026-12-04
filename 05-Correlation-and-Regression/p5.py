import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
a = np.arange(1,11)
b = np.array([3,4,2,1,5,8,7,6,9,10])
print('Judges:',sum((a-b)**2),stats.spearmanr(a,b))
fig, axes = plt.subplots(2,2,figsize=(9,5))
for (ax,res),x,y,q,xlab,ylab in [
    (axes[0],[2,3,5,6,7,8,9,10,11,12],
     [45,50,60,65,70,75,78,82,88,92],7.5,'Study (h)','Marks'),
    (axes[1],10*a,[28,62,87,123,148,182,208,245,268,302],
     75,'Charge (%)','Range (km)')]:
    x,y = np.array(x),np.array(y)
    u,v = x-x.mean(),y-y.mean()
    # Fit both conditional means using centered sums
    m,k = (u@v)/(u@u),(u@v)/(v@v)
    c,d = y.mean()-m*x.mean(),x.mean()-k*y.mean()
    e = y-(m*x+c)
    print(stats.pearsonr(x,y),stats.spearmanr(x,y))
    print(m,c,k,d,m*q+c,np.mean(e**2),m*k)
    ax.scatter(x,y)
    ax.plot(x,m*x+c,'r-',label='Y on X')
    ax.plot(k*y+d,y,'k--',label='X on Y')
    ax.set(xlabel=xlab,ylabel=ylab)
    ax.legend()
    res.axhline(0,color='grey')
    res.scatter(x,e,color='teal')
    res.set(xlabel=xlab,ylabel=ylab+' residual')
fig.tight_layout()
fig.savefig('p5.png',dpi=180)
