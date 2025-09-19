import matplotlib.pyplot as plt
import math
fig = plt.figure(figsize=(10,8))
#digite o valor da amplitude
xm=0.08
#digite o valor do período médio
T=1.5917
#digite o valor da constante de fase
phi=0.0
accel=[]
tempo=[]
for t in range (0,250):
    t=t/100
    x=-xm*(2*math.pi/T)**2*math.cos(2*math.pi/T*t+phi)
    accel.append(x)
    tempo.append(t)
#digite os valores calculados para posição da tabela 
plt.plot([0.0,T/4,T/2,3*T/4,T],[-1.25,0,1.25,0,-1.25], 'ro')
plt.plot(tempo,accel,lw=3)
plt.xlabel("Tempo(s)", fontsize='x-large')
plt.ylabel("Aceleração(m/s*s)", fontsize='x-large')
plt.title('Relação de Tempo e Aceleração(MHS) do Roger')
fig.savefig('graficoMHS(AXT).png')
