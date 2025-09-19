import matplotlib.pyplot as plt
import math
fig = plt.figure(figsize=(10,8))
#digite o valor da amplitude
xm=0.08
#digite o valor do período médio
T=1.5917
#digite o valor da constante de fase
phi=0.0
velocidade=[]
tempo=[]
for t in range (0,250):
    t=t/100
    x=-xm*(2*math.pi/T)*math.sin(2*math.pi/T*t+phi)
    velocidade.append(x)
    tempo.append(t)
#digite os valores calculados para posição da tabela 
plt.plot([0.0,T/4,T/2,3*T/4,T],[0,-0.316,0,0.316,0], 'ro')
plt.plot(tempo,velocidade,lw=3)
plt.xlabel("Tempo(s)", fontsize='x-large')
plt.ylabel("Distância(m/s)", fontsize='x-large')
plt.title('Relação de Tempo e Velocidade(MHS) do Roger')
fig.savefig('graficoMHS(VXT).png')
