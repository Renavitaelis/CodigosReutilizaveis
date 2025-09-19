def verifica_palindromo(verificando):
    verificando = verificando.lower()  # Transforma a entrada em minúsculas
    verificando = ''.join(caractere for caractere in verificando if caractere.isalnum())  # Remove espaços e pontuações
    for teste in range(len(verificando) // 2):
        if verificando[teste] != verificando[-1 - teste]:
            return False
    return True

# Teste da função
verificar = input("Digite aqui qualquer coisa e iremos verificar se é ou não um palíndromo:\n")
if verifica_palindromo(verificar):
    print(f'{verificar} é um palíndromo')
else:
    print('Não é um palíndromo')
