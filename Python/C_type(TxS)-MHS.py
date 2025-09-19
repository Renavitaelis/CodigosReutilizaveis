import matplotlib.pyplot as plt
import math

fig = plt.figure(figsize=(10, 8))

a=0.08
t=((2*(math.pi*math.radians))/1.5917)
w=0
space=[]
tempo=[]

for x in range (0,18):
  y=a*math.cos((2*(math.pi*math.radians))/1.5917)
  space.append(x)
  tempo.append(y)
 
plt.plot([0.936,1.133,1.341,1.534,1.656],[0.200,0.300,0.400,0.500,0.600], 'r^')
plt.plot(tempo, space,lw=3)
plt.xlabel("Tempo(s)", fontsize='x-large')
plt.ylabel("Spaço(m)", fontsize='x-large')
plt.title('Relação TxS Do Roger')
fig.savefig('graficoMRUV1.png')
