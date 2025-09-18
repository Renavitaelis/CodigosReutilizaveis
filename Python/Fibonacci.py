def fibonacci(n, completa=False, inverter_sinais=False):
    a, b = 0, 1
    seq = []

    for _ in range(n):
        a, b = b, a + b
        seq.append(a)

    if inverter_sinais:
        seq_invertida = [-x for x in seq[::-1]]
        seq.extend(seq_invertida[1:])  # Ignora o primeiro elemento (0) da sequência invertida

    if not completa:
        return a
    else:
        return seq

def main():
    while True:
        comando = input('Digite um número("sair" ou "0" para encerrar): ')

        if comando.lower() == 'sair' or comando == '0' or comando.strip() == '':
            break

        try:
            n = int(comando)
            if n < 0:
                n *= -1

            completa = input('Deseja obter a sequência completa? (sim/não) ').lower() == 'sim'
            inverter = input('Deseja inverter os sinais? (sim/não) ').lower() == 'sim'

            resultado = fibonacci(n, completa, inverter)

            if type(resultado) == int:
                print(f'O {n}-ésimo termo da sequência de Fibonacci é: {resultado}')
            else:
                print(f'A sequência de Fibonacci é: {resultado}')
                print(f'Total de {len(resultado)} números.')

        except ValueError:
            print('Entrada inválida. Por favor, digite um número positivo ou "sair".')

if __name__ == "__main__":
    main()
