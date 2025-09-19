def verifica_palindromo(verificando):
    espelho=[]
    for caractere in verificando:
        espelho.append(caractere)

    if len(espelho) == 0:
        return print('Nada foi enviado')

    for teste in range(len(espelho)):
        if espelho[teste] != espelho[len(espelho)-teste -1]:
                return print('não é um palindromo')
    else:
        return print(f'{verificando} é um palindromo')

verificar = input("Digite aqui qualquer coisa e iremos verificar se é ou não um palindromo:\n")
verifica_palindromo(verificar)
