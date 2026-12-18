import csv

table=[]
with open('Donnees.csv',newline='') as csvfile:
    date=csv.reader(csvfile,delimiter=';')
    for row in date:
        table.append(row)
#print(date)
#print(table)
x=1
altitude=[]
accelration_Y=[]
temps=0
totalsec=[]
while x<len(table):
    altitude.append(float(table[x][3]))
    accelration_Y.append(table[x][10])
    temps=table[x][0]
    temps=temps.split(':')
    totalsec.append(float(temps[0])*3600+float(temps[1])*60+float(temps[2]))
    x=x+1


#print(altitude)
#print(temps)
#print(accelration_Y)
#print(totalsec)
vitesse=0
i=0
vitessefinal=[]
print(len(table))

altitude.pop(len(altitude)-1)

while i<349:
    i=i+1

    print(float(totalsec[i]-totalsec[i-1]))
    vitesse=((totalsec[i]-totalsec[i-1])*float(accelration_Y[i-1]))+vitesse
    vitessefinal.append(vitesse)
    print(vitesse)


print(vitessefinal)

totalsec.pop(len(totalsec)-1)

from matplotlib import pyplot as plt

plt.plot(totalsec,vitessefinal,color='b')
plt.title("rapport")
plt.ylabel('vitesse')
plt.xlabel('temps')

plt.show()


plt.plot(totalsec,altitude,color='r')
plt.title("rapport")
plt.ylabel('altitude')
plt.xlabel('temps')
plt.show()







