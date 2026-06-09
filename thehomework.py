# bio  
import matplotlib.pyplot as plt
import pandas as pd

activitijten =["zr","ee","ss","sz","bk","gr","eo","ok"]
keer = [5,15,6,3,3,8,5,1]
clr = ["r","g","b","c","m","y","wheat","w","Darkred","gold","tan"]

total = sum(keer)
procents = []

for x in keer:
    prc = (x/total)*100
    procents.append(prc)

for x in procents:
    print(round(x,2),"%")

plt.figure(figsize=(8,8))
plt.pie(keer,labels=activitijten,colors=clr,shadow=True,startangle=90,autopct="%1.1f%%")

plt.title("title")
plt.legend()

plt.show()
