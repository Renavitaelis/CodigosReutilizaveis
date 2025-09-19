import matplotlib.pyplot as plt

fig = plt.figure(figsize=(10, 8))

a=0.445
b=0

speed=[]
tempo=[]

for x in range (0,18):
  x/=10
  y=a*x+b
  speed.append(y)
  tempo.append(x)
 
plt.plot([0.936,1.133,1.341,1.534,1.656],[0.416,0.504,0.597,0.684,0.737], 'r^')
plt.plot(tempo, speed,lw=3)
plt.xlabel("Tempo(s)", fontsize='x-large')
plt.ylabel("Velocidade(m/s)", fontsize='x-large')
plt.title('Relação TxV Do Roger')
fig.savefig('graficoMRUV2.png')
