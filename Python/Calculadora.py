def somar(numero1 , numero2):
    return numero1+numero2
def subtrair(numero1, numero2):
    return numero1-numero2
def multiplicar(numero1, numero2):
    return numero1*numero2
def dividir(numero1, numero2):
    if numero2!=0:
        return numero1/numero2
    else:
        while numero2==0:
            numero2 = int(input('digite outro número: '))
        return numero1/numero2
def elevar(numero1, numero2):
    return numero1**numero2
while True:
    try:
        calculadora=int(input('\n1 = somar, 2 = subtrair, 3 = multipicar, 4 = dividir, 5 = elevar, Qualquer outro número = Parar \n Qual opção você quer?\n '))
        if calculadora>=1 and calculadora<=5:            
            numero_1 = float(input('digite um número: '))
            numero_2 = float(input('digite outro número: '))
            comandos = { 1 : somar(numero_1, numero_2),
                     2 : subtrair(numero_1, numero_2),
                     3 : multiplicar(numero_1, numero_2),
                     4 : dividir(numero_1, numero_2),
                     5 : elevar(numero_1, numero_2)}
            print(f'{comandos[calculadora]:.6f}')
        else:
            print('Foi um prazer')
            break
    except:
        print('Input inválido, tente novamente')
        continue
