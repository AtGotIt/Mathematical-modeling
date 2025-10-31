import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from scipy.optimize import minimize

T=np.arange(10,90,10)
y=np.array([0.1,0.3,0.7,0.94,0.95,0.68,0.34,0.13])

def func2(T,b1,b2,b3):
    return b1/(b3+b2*(T-45)**2)
def neg_func2(T):
    return -func2(T,*popt2)

initial_guess=[1,0.01,1]
popt2, pcov2 = curve_fit(func2, T, y,p0=initial_guess,maxfev=5000)

T2_fit=np.linspace(5,85,1000)
y2_fit=func2(T2_fit,*popt2)
result=minimize(neg_func2,x0=50,bounds=[(40,60)])
y_max_T=result.x[0]
y_max=func2(y_max_T,*popt2)
plt.plot(y_max_T,y_max,'*',color='orange',zorder=3)
plt.annotate(f'y={y_max:.3f}, y_max_T={y_max_T:.3f}',xy=(y_max_T,y_max),xytext=(y_max_T+5,y_max))

plt.plot(T,y,'ro',zorder=1)
plt.plot(T2_fit,y2_fit,'g-',zorder=2)
plt.show()
