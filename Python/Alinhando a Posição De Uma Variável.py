print('Agora vamos aprender sobre maneiras de alterar o como uma váriavel pode aparecer')
y = input('Digite algo, como seu nome se quiser  ')
exemplos=(f'Olha só {y:>30} o quê houve aqui no caso 1',
          f'Olha só {y:<30} o quê houve aqui no caso 2',
          f'Olha só {y:^30} o quê houve aqui no caso 3',
          f'Olha só {y:=^30} o quê houve aqui no caso 4',
          f'Olha só {y:0<30} o quê houve aqui no caso 5',
          f'Olha só {10/3:.30f} o quê houve aqui no caso 6',
          'basicamente: abra os colchetes',
          'coloque a variavel',
          'dois pontos',
          'o que quer fazer',
          'e então fecha os colchetes',
          'se tiver algo que queira adicionar além da própria variável, coloque antes da direção',
          'coloque a direção, e a quantidade de caracteres que você irá usar ao todo')

def repeticao(lista):
    for string in lista:
        print(string)

repeticao(exemplos)
