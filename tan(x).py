
import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(-2*np.pi,2*np.pi,2000)
y=np.tan(x)
x_point=([-2*np.pi,-np.pi,-3*np.pi/2,-2*np.pi,0,np.pi/2,np.pi,3*np.pi/2,2*np.pi])
y_point=np.sin(x_point)
plt.plot(x,y)
plt.scatter(x_point,y_point,color="red")
plt.gca().spines["left"].set_position("zero")
plt.gca().spines["bottom"].set_position("zero")
plt.gca().spines["right"].set_color("none")
plt.gca().spines["left"].set_color("none")
plt.xlim([-2*np.pi,2*np.pi])
plt.ylim([-1,1])
plt.xticks([-2*np.pi,-3*np.pi/2,-np.pi,-np.pi/2,0,np.pi/2,np.pi,3*np.pi/2,2*np.pi],["-2π","-3π/2","-π","-π/2","0","π/2","π","3π/2","2π"])
plt.yticks([-1,1])
plt.grid(True)
plt.xlabel("x axis")
plt.ylabel("tan(x)")
plt.legend()
plt.show()


