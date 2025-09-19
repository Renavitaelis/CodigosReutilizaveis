import matplotlib.pyplot as plt

fig = plt.figure(figsize=(10, 8))

a=0.445/2
b=0
c=0

space=[]
tempo=[]

for x in range (0,18):
  x/=10
  y=a*x**2+b*x+c
  space.append(y)
  tempo.append(x)
 
plt.plot([0.936,1.133,1.341,1.534,1.656],[0.200,0.300,0.400,0.500,0.600], 'r^')
plt.plot(tempo, space,lw=3)
plt.xlabel("Tempo(s)", fontsize='x-large')
plt.ylabel("Spaço(m)", fontsize='x-large')
plt.title('Relação TxS Do Roger')
fig.savefig('graficoMRUV1.png')
