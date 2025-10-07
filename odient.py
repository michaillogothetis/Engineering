import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
import matplotlib.animation as anm

def pendulum_motion(X,t):

	m = 2 #mass
	g = 9.81 
	b = 0.15 #damping
	l = 1 # length of the pendulum

	theta = X[0]
	dtheta = X[1]
	d2theta = -(b/m)*dtheta - (g/l)*np.sin(theta)
	return [dtheta,d2theta]

X0 = [np.pi/3,0]
time_step = 0.01
time = np.arange(0,10+time_step,time_step)
soln = odeint(pendulum_motion,X0,time)

theta = soln[:,0]
l = 1 
x = l*np.sin(theta)
y = -l*np.cos(theta)

pend_fig = plt.figure()
ax = pend_fig.add_subplot()
ax.set_xlim(-l,l)
ax.set_ylim(-1.25*l,0.25)
ax.grid()

time_template = 'Time = %0.1fs'
time_text = ax.text(0.5,0,'')

line, = ax.plot([],[])

def pend_anim(i):
    xp = (0,x[i])
    yp = (0,y[i])
    line.set_xdata(xp)
    line.set_ydata(yp)
    time_text.set_text(time_template %(i*time_step))
    return line

anim = anm.FuncAnimation(pend_fig,pend_anim,frames=len(soln),interval=0.01)
#plt.plot(time,theta*180/np.pi)
plt.show()