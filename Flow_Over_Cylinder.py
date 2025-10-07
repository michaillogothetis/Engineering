#!/usr/bin/env python
# coding: utf-8

# # Stream Line Plot

# In[14]:


import numpy as np
import matplotlib.pyplot as plt
from numpy import sin,cos

x = np.linspace(-5,5,200)
y = np.linspace(-5,5,200)
X,Y = np.meshgrid(x,y)

U = 1 # flow vel
R = 1.5 # Radius of the cylindr

r = np.sqrt(X**2+Y**2)  # radial distance
theta = np.arctan(Y/X)  # Angle 

Vr = U*(1-(R**2/r**2))*cos(theta) # radial vel component
Vt = -U*(1+(R**2/r**2))*sin(theta) # tangential vel component

Vx = Vr*cos(theta) - Vt*sin(theta) # Vel X direction
Vy = Vr*sin(theta) + Vt*cos(theta) # Vel Y direction

Vx[r<R] = np.nan  # eliminate the values for r<R (nan - not a number)
Vy[r<R] = np.nan

plt.figure(figsize=(5,5),dpi=100)
circle1 = plt.Circle((0,0),R,color='grey')
plt.gca().add_patch(circle1)

strplot = plt.streamplot(X,Y,Vx,Vy,color = np.sqrt(Vx**2+Vy**2),density=[1.5,1.5],cmap='jet')
plt.colorbar()
plt.show()


# # Pressure Distribution

# ![image.png](attachment:image.png)

# In[9]:


import numpy as np
import matplotlib.pyplot as plt
from numpy import sin,cos

x = np.linspace(-5,5,500)
y = np.linspace(-5,5,500)
X,Y = np.meshgrid(x,y)

U = 1 # flow vel
R = 1.5 # Radius of the cylindr
rho = 1.2 # density of the fluid

r = np.sqrt(X**2+Y**2)  # radial distance
theta = np.arctan(Y/X)  # Angle 

P = (0.5*rho*U**2)*((2*(R/r)**2*(cos(theta)**2-sin(theta)**2) - (R/r)**4))
P[r<R] = np.nan 

plt.figure(figsize=(5,5),dpi=100)
circle1 = plt.Circle((0,0),R,color='grey')
plt.gca().add_patch(circle1)

plt.contourf(X,Y,P,150,cmap='jet')
plt.colorbar()


# In[ ]:




