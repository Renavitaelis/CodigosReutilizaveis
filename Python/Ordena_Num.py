def ordenar_lista(numeros):
    num = 0
    vzs = 0
    while vzs < len(numeros):
        for num in range(len(numeros) - 1 - vzs):
            if numeros[num] > numeros[num + 1]:
                numeros[num], numeros[num + 1] = numeros[num + 1], numeros[num]
        vzs += 1

    return numeros

# Teste da função
lista = []
while True:
    entrada = input('Digite um número ou aperte ENTER para terminar: ')
    if entrada == '':
        if '' in lista:
            lista.remove('')
        if len(lista) == 0:
            break
        for n in range(len(lista)):
            lista[n] = int(lista[n])
        print("Lista original:", lista)
        print("Lista ordenada:", ordenar_lista(lista))
        lista = []
    lista.append(entrada)
