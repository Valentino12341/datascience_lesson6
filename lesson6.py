import matplotlib.pyplot as plt
import pandas as pd

"""
ages  = [22,55,36,45,21,23,89,11,33,67,88,67,89,68,12,6,9,48,68,18]
bins = [0,10,20,30,40,50,60,70,80,90,100]

plt.hist(ages,bins,histtype='bar',rwidth= 0.8)
plt.xlabel("age interval")
plt.ylabel("frequenzie")
plt.title("histogram plot")
plt.show()

x = [1,2,3,4,5,6,7,8,9,10]
y = [0,1,4,1,7,1,5,3,0,1]
plt.scatter(x,y,label = "scatterplot",color = "red",marker= "o",s= 50 )
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()



# CHARTS 
activ = ["sleep","sporting","school","hanging out","eating","chilling","rest"]
hours = [8,2,6,2,1,2,3]
colr = ["c","m","r","y","g","b","k"]
plt.pie(hours,labels = activ,colors=colr,startangle=90,shadow = True)

plt.title("day chart")
plt.show()

days = [1,2,3,4,5]
sleeping = [7,8,7,9,7.8]
eating = [1,2,1,1.5,2]
sporting = [2,2,3,1,2]
school = [6,6,3,6,6]
chilling=[2,2,2,2,2]

plt.plot([],[],color = "m",label = "sleeping",linewidth = 5)
plt.plot([],[],color = "c",label = "eating",linewidth = 5)
plt.plot([],[],color = "r",label = "sporting",linewidth = 5)
plt.plot([],[],color = "y",label = "school",linewidth = 5)
plt.plot([],[],color = "g",label = "chilling",linewidth = 5)
plt.stackplot(days,sleeping,eating,sporting,school,chilling,colors=["m","c","r","y","g"])
plt.xlabel("day's")
plt.ylabel("time")
plt.title("Week chart")
plt.legend()
plt.show()
"""
import numpy as np
def f1(t):
    	return np.exp(-t)*np.cos(2*np.pi*t)

t = np.arange(0,5,0.1)

plt.figure()
plt.subplot(221)
plt.plot(t,f1(t),"bo")

def f2(t):
	return np.cos(2*np.pi*t)

t1 = np.arange(0,5,0.02)


plt.subplot(224)
plt.plot(t1,f2(t1),"ro")


plt.show()



