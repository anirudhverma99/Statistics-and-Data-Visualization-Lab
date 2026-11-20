import streamlit as st
from p3 import analyse
st.set_page_config(layout='wide')
st.title('Continuous Probability Distributions: Industry Applications')
page=st.sidebar.radio('Explore',['Home','Manufacturing quality control',
    'Cloud request inter-arrival time','Warehouse processing time'])
if page=='Home':
    st.write('Choose a module in the sidebar. Change an input to recalculate the results.')
    st.write('1. How many shafts meet a diameter tolerance?')
    st.write('2. How long until the next cloud request?')
    st.write('3. How stable is the mean time across a batch?')
    st.stop()
st.header(page)
def field(label,v):
    return st.sidebar.number_input(label,value=float(v),format='%.4f')
if page.startswith('Manufacturing'):
    st.write('Estimate the proportion of shafts that meet the specifications around a 10 mm target.')
    st.latex(r'P(L<X<U)=\Phi((U-\mu)/\sigma)-\Phi((L-\mu)/\sigma)')
    values=[field(k+' (mm)',v) for k,v in zip(['Mean','SD','Lower','Upper','Selected diameter'],[10,.05,9.9,10.1,10])]
    if values[1]<=0 or values[2]>=values[3]:
        st.error('Use a positive SD and increasing limits.')
        st.stop()
    fig,r=analyse(*values)
    i=0
    st.write(f'Density {r[0]:.5g} per mm. Within limits {r[1]:.3%}. Below {r[2]:.3%}. Above {r[3]:.3%}.')
    st.write(f'Expect {r[4]:.3f}% outside tolerance. Teal shows acceptable diameters and orange shows defects.')
elif page.startswith('Cloud'):
    st.write('Assume a constant-rate Poisson process. Measure time to the next arrival, distinct from server response time.')
    st.latex(r'P(T>t)=e^{-\lambda t/60},\quad E[T]=60/\lambda')
    rate,t,u,v=[field(k,x) for k,x in zip(['Requests/min','Wait (s)','Earlier (s)','Later (s)'],[12,5,3,8])]
    if rate<=0 or min(t,u)<0 or v<u:
        st.error('Use a positive rate, nonnegative times and ordered thresholds.')
        st.stop()
    fig,r=analyse(rate=rate,t=t,t1=u,t2=v)
    i=1
    st.write(f'Mean {r[5]:.3g} s. Variance {r[6]:.3g} s². Arrival by {t:g} s (teal) {r[7]:.3%}. Longer wait {r[8]:.3%}.')
    st.write(f'Given no arrival by {u:g} s, the chance of waiting past {v:g} s is {r[9]:.3%}. Only the additional wait matters.')
else:
    st.write('Compare 5,000 simulated batches of independent exponential processing times averaging 5 minutes per item.')
    st.latex(r'SE(\bar X)=5/\sqrt n')
    n=st.sidebar.slider('Items per batch',1,200,30)
    fig,r=analyse(n=n)
    i=2
    st.write(f'Mean {r[10]:.4f} min. Simulated SE {r[11]:.4f} min. Theoretical SE {r[12]:.4f} min.')
    st.write('Compare the histogram with the orange normal approximation as batch size grows.')
for j,axis in enumerate(fig.axes):
    axis.set_visible(i==j)
fig.set_layout_engine(None)
fig.axes[i].set_position([.12,.18,.83,.76])
fig.set_size_inches(8,4)
st.pyplot(fig)
