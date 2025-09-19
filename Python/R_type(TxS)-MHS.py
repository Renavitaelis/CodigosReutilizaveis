import matplotlib.pyplot as plt
import math
fig = plt.figure(figsize=(10,8))
#digite o valor da amplitude
xm=0.08
#digite o valor do período médio
T=1.5917
#digite o valor da constante de fase
phi=0.0
posicao=[]
tempo=[]
for t in range (0,250):
    t=t/100
    x=xm*math.cos(2*math.pi/T*t+phi)
    posicao.append(x)
    tempo.append(t)
#digite os valores calculados para posição da tabela 
plt.plot([0.0,T/4,T/2,3*T/4,T],[0.08,0,-0.0799,0,0.0799], 'ro')
plt.plot(tempo,posicao,lw=3)
plt.xlabel("Tempo(s)", fontsize='x-large')
plt.ylabel("Distância(m)", fontsize='x-large')
plt.title('Relação de Tempo e Espaço(MHS) do Roger')
fig.savefig('graficoMHS(SXT).png')
