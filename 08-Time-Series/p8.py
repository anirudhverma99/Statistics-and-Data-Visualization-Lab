import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
np.random.seed(42)
t = np.arange(72)
y = pd.Series(100+.8*t+20*np.sin(2*np.pi*t/12)+np.random.normal(0,5,72),
              index=pd.date_range('2018-01-01',periods=72,freq='MS'))
d = seasonal_decompose(y,period=12)
print(d.trend.min(),d.trend.max(),d.seasonal.min(),d.resid.std())
def rmse(e):
    return np.sqrt((e**2).mean())
for w in [3,6,12]:
    print(w,rmse(y-y.rolling(w).mean()))
hw = ExponentialSmoothing(y,trend='add',seasonal='add',
                          seasonal_periods=12).fit()
print('HW',rmse(y-hw.fittedvalues))
dy = y.diff().dropna()
for s in [y,dy]:
    print('ADF',adfuller(s,autolag='AIC')[:3])
# Estimate forecast parameters only on the first 60 months
train,test = y.iloc[:-12],y.iloc[-12:]
model = ARIMA(train,order=(1,1,1),seasonal_order=(1,1,1,12)).fit()
f = model.forecast(12)
print(model.mle_retvals['converged'],model.aic,model.bic)
print(rmse(test-f),100*abs((test-f)/test).mean(),(test-f).mean())
print('Seasonal naive',rmse(test.values-train.values[-12:]))
print(pd.DataFrame({'actual':test,'forecast':f}).round(2))
fig,ax = plt.subplots(3,2,figsize=(11,7))
for a,s,title in zip(ax.flat,[d.trend,d.seasonal,d.resid],
                     ['Trend','Seasonal effect','Residual']):
    a.plot(y.index,s)
    a.set(ylabel=title+' (units)',xlabel='Year')
a = ax[1,1]
a.plot(y.index[-24:],y.iloc[-24:],label='Actual')
a.plot(f.index,f,'o--',ms=3,label='Forecast')
a.set(ylabel='Value (units)',xlabel='Month')
a.tick_params(axis='x',labelrotation=30)
a.legend()
plot_acf(dy,lags=20,ax=ax[2,0])
plot_pacf(dy,lags=20,ax=ax[2,1],method='ywm')
for a in ax[2]:
    a.set(xlabel='Lag (months)',ylabel='Coefficient')
fig.tight_layout()
fig.savefig('p8.png',dpi=180)
