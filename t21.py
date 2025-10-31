#结论：T取边界值时i的拟合效果较好，取靠近中间的值时ii的拟合效果更好
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

T=np.arange(10,90,10)
y=np.array([0.1,0.3,0.7,0.94,0.95,0.68,0.34,0.13])

def func1(T,a1,a2,a3):
    return a3+a2*T+a1*T**2
def func2(T,b1,b2,b3):
    return b1/(b3+b2*(T-45)**2)

popt1, pcov= curve_fit(func1, T, y)
initial_guess=[1,0.01,1]
popt2, pcov2 = curve_fit(func2, T, y,p0=initial_guess,maxfev=5000)

T1_fit=np.linspace(5,85,1000)
T2_fit=np.linspace(5,85,1000)
y1_fit=func1(T1_fit,*popt1)
y2_fit=func2(T2_fit,*popt2)

plt.plot(T,y,'ro')
plt.plot(T1_fit,y1_fit,'b-')
plt.plot(T2_fit,y2_fit,'g-')
plt.show()
