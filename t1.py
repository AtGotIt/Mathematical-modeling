#根据所给数据点作点状图可知本题适合用指数衰减模型
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

x1=np.arange(1,11,1)
y1=np.array([2615,1943,1494,1087,765,538,484,290,226,204])

def exp_decay(x,a,b,c):
    return a*np.exp(-b*x)+c

try:
    initial_guess=[3000, 0.5, 100]
    popt,pcov=curve_fit(exp_decay,x1,y1,p0=initial_guess,maxfev=5000)
    y_pred=exp_decay(x1,*popt)
    x_fit = np.linspace(0, 20, 1000)
    y_fit = exp_decay(x_fit, *popt)
    plt.plot(x_fit, y_fit, 'r-')
    x_predicted=14.5
    y_predicted=exp_decay(x_predicted,*popt)
    plt.plot(x_predicted, y_predicted, 'g*')
    plt.annotate(f'x={x_predicted},y={y_predicted:.3f}', xy=(x_predicted,y_predicted), xycoords='data',xytext=(x_predicted+0.5,y_predicted+50))
except Exception as e:
    print(e)

plt.plot(x1,y1,'o')
plt.show()

