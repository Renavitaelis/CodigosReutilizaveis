import matplotlib.pyplot as plt
fig = plt.figure(figsize=(10, 8))
a=0.445
b=0
acel=[]
tempo=[]
funa=[]
funb=[]
for x in range (9,20):
  x/=10
  tempo.append(x)
  acel.append(a)

plt.plot([0.936,1.133,1.341,1.534,1.656],[0.456,0.467,0.444,0.427,0.437], 'r^')
plt.plot(tempo, acel, lw=3)
plt.xlabel("Tempo(s)", fontsize='x-large')
plt.ylabel("Aceleração(m/s**2)", fontsize='x-large')
plt.title('Relação TxA Do Roger')
fig.savefig('graficoMRUV3.png')
