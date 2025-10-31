import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from statsmodels.stats.sandwich_covariance import weights_uniform

T=np.arange(10,90,10)
y=np.array([0.1,0.3,0.7,0.94,0.95,0.68,0.34,0.13])

def func2(T,b1,b2,b3):
    return b1/(b3+b2*(T-45)**2)
def weighted_func2():
    weights=np.array([1.0, 1.0, 1.0, 1.0, 1.0, 10.0, 15.0, 20.0])
    sigma_f=1.0/weights
    initial_guess = [1, 0.01, 1]
    popt, pcov = curve_fit(func2, T, y, sigma=sigma_f,p0=initial_guess,maxfev=5000)
    return popt

weighted_popt=weighted_func2()
initial_guess = [1, 0.01, 1]
popt2, pcov2 = curve_fit(func2, T, y,p0=initial_guess,maxfev=5000)

T2_fit=np.linspace(0,110,1000)
y2_weighted_fit=func2(T2_fit,*weighted_popt)
y2_fit=func2(T2_fit,*popt2)
T_predicted=100
y_predicted=func2(T_predicted,*weighted_popt)
y_predicted_test=func2(T_predicted,*popt2)
plt.plot(T_predicted, y_predicted, '*',color='orange',zorder=10)
plt.plot(T_predicted, y_predicted_test, '*',color='red',zorder=10)
plt.annotate(f'T={T_predicted}, y={y_predicted:.3f}',(T_predicted,y_predicted),xytext=(T_predicted-15,y_predicted-0.1))
plt.annotate(f'T={T_predicted}, y={y_predicted_test:.3f}',(T_predicted,y_predicted),xytext=(T_predicted-15,y_predicted+0.1))

plt.plot(T,y,'ro')
plt.plot(T2_fit,y2_fit,'g-')
plt.plot(T2_fit,y2_weighted_fit,'b-')
plt.show()

y_pred=func2(T[6:],*popt2)
y_pred_weighted=func2(T[6:],*weighted_popt)
rmse_weighted=np.sqrt(np.mean((y_pred_weighted-y[6:])**2))
rmse=np.sqrt(np.mean((y_pred-y[6:])**2))
print(rmse,'\n',rmse_weighted)
