import numpy as np
import matplotlib.pyplot as plt
from scipy import stats as st
s = np.array([72,68,75,80,65,70,78,74,69,73,77,71])
a = np.array([85,80,78,92,88,76,82,79,90,84])
b = np.array([78,75,70,85,80,72,77,73,83,76])
pre = np.array([140,138,145,150,142,148,135,155,143,137])
post = np.array([132,130,138,145,136,140,128,148,135,130])
print(s.mean(),s.std(ddof=1),a.mean()-b.mean(),(post-pre).mean())
print(st.ttest_1samp(s,70),st.ttest_ind(a,b,equal_var=True))
# Directional alternative specified before testing
print(st.ttest_rel(post,pre,alternative='less'))
counts = [52,48,45,55,60,40]
print(st.chisquare(counts),st.chi2.ppf(.95,5))
table = [[30,170],[70,130]]
chi,p,df,exp = st.chi2_contingency(table,correction=True)
print(chi,p,df,exp,np.sqrt(chi/400))
fig,(l,r) = plt.subplots(1,2,figsize=(9,3.4))
for data,label in [(pre,'Before'),(post,'After')]:
    l.plot(range(1,11),data,'o-',label=label)
l.set(xlabel='Pair number',ylabel='Blood pressure (mmHg)')
r.bar(range(1,7),counts,label='Observed')
r.axhline(50,color='coral',ls='--',label='Expected')
r.set(xlabel='Die face',ylabel='Count')
l.legend()
r.legend()
fig.tight_layout()
fig.savefig('p7.png',dpi=180)
