def sequencia_alternada(numero):
  soma = 0
  contador = 1
  while contador <= numero:
    soma = soma + contador * (-1) ** (contador + 1)
    contador = contador + 1
  return soma

def fibonacci(numero):
  anterior, anterior_somado = 0, 1
  for _ in range(numero):
    anterior, anterior_somado = anterior_somado, anterior + anterior_somado

  return anterior+anterior_somado-1

def primos(numero):
  primos_encontrados = []
  candidato = 2
  
  while len(primos_encontrados) < numero:
    for divisor in range(2, candidato):
      if candidato % divisor == 0:
          break
    else:
        primos_encontrados.append(candidato)
    candidato += 1

  return repeticao(primos_encontrados)

def impares_fatoriais(numero):
  fatoriais = [1]  # Inicializamos com o fatorial de 1
  soma = 1  # Inicializamos com o fatorial de 1

  for i in range(3, numero * 2 + 1, 2):  # Começamos com o fatorial de 3
    fatorial_i = fatorial(i)
    fatoriais.append(fatorial_i)
    soma += fatorial_i

  return soma

def fatorial(numero):
  fat = 1
  for orial in range(1, numero + 1):
      fat *= orial
  return fat

def repeticao(lista):
  soma=0
  for elemento in lista:
    if (type(elemento))==str:
      print(elemento)
    else:
      soma+=elemento
  if soma != 0:
    return soma

menu=(f'{'Escolha a opção desejada':=^55}',
  '< 1 > SI   = 1 - 2 + 3 - 4 + 5 - 6 + 7 - 8 + 9 ...',
  '< 2 > SII  = 1 + 1 + 2 + 3 + 5 + 8 + 13 + 21 + 34 ...',
  '< 3 > SIII = 2 + 3 + 5 + 7 + 11 + 13 + ... ',
  '< 4 > SIV  = 1! + 3! + 5! + 7! + 9! + ...',
  '< Qualquer Outra Coisa > Sair do programa',
  '='*55)
#============== Script Principal
while True:
  repeticao(menu)
  escolha = int(input('Você digita sua escolha aqui: '))

  escolhas = {1: sequencia_alternada,
              2: fibonacci,
              3: primos,
              4: impares_fatoriais}

  if escolha not in escolhas:
      break

  quantidade = int(input('Até quantos algarismos você pretende que a soma continue? '))
  resultado = escolhas[escolha](quantidade)
  print(f"Resultado para a escolha {escolha} com {quantidade} algarismos: {resultado}")
