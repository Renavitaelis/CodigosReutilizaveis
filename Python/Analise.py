#Exercício: Análise de Texto

#Escreva um programa em Python que analise um texto fornecido pelo usuário e forneça as seguintes informações:

#Número total de palavras no texto. feito
#Número total de frases no texto. feito
#Número médio de palavras por frase. feito

#Lista das palavras mais frequentes no texto (excluindo palavras comuns como "a", "o", "de", etc.). 50%
#Lista das palavras únicas no texto. feito

#Você pode considerar uma frase como qualquer sequência de caracteres terminada por um ponto, ponto de interrogação ou ponto de exclamação.

class Interpretador:

    def __init__(self, frases):

        self.texto=frases

        self.preposicoes=(  'a', 'o', 'as', 'os',
                            'um', 'uma', 'uns', 'umas', 
                            'de', 'da', 'do', 'dos' ,'das', 'dos')

        self.pontuacao=(',', '!', '?', '.')

        self.palavras_presentes=[]

        self.frases=[]

        self.__conversao=[]

        for letras in range(len(frases)):

            self.__conversao.append(frases[letras])

    def mostra_conversao(self):

        return print(f"\nA conversão aqui: {self.__conversao}")

    def conta_palavras(self):
        
        cria_palavra=''
        
        #Primeiro vamos adicionar as palavras
        
        for letra in range(len(self.__conversao)):
        
        # Aqui a definição de uma palavra é qualquer combinação de letras, numeros sem espaços entre elas
        
            if self.__conversao[letra] != ' ' and self.__conversao[letra] not in self.pontuacao:

                cria_palavra+=self.__conversao[letra]

            else:
                
                self.palavras_presentes.append(cria_palavra)

                cria_palavra=''
        
            # Como No fim você provavelmente não usa espaços, foi necessária criar essa condição nova
        
            if letra+1 == len(self.__conversao):

                self.palavras_presentes.append(cria_palavra)            
        
        #Agora vamos limpar o que era da lista de palavras de pontuação

        while '' in self.palavras_presentes:

            self.palavras_presentes.remove('')
        
        return print(f"\nA quantidade de palavras presentes: {len(self.palavras_presentes)}")

    def conta_frases(self):
        
        #Primeiro vamos adicionar as palavras
        
        for pontuacao in range(len(self.__conversao)):
        
        #Lembre-se, queremos saber apenas a quantidade e a definição atual de frase é a presença de uma pontuação ao final
            #ou seja, não nos interessa se há uma sequencia de pontuação como !!! ou ??? ou mesmo ..., num caso em que haja esses 3 exemplos, teremos pelo menos 9 frases
        
            if self.__conversao[pontuacao] in self.pontuacao:

                self.frases.append(self.__conversao[pontuacao])

        return print(f"A quantidade de frases presentes: {len(self.frases)}")

    def num_medio_palavras(self):

        if len(self.frases)==0:

                return print(f"\nQuantidade média de palavras por frases nesse texto é...\n{(len(self.palavras_presentes)/1):.2f} palavras por frase")

        else:

            return print(f"\nQuantidade média de palavras por frases nesse texto é...\n{(len(self.palavras_presentes)/len(self.frases)):.2f} palavras por frase")

    def unicas_e_repetidas(self):

        palavras_repetidas=[]

        palavras_unicas=[]

        # Primeiro a gente vai checar palavra por palavra se ela se repete ao longo do tempo
        # Pra isso precisaremos de dois contadores independentes para indices, por isso os dois for 

        for tentativa in range(len(self.palavras_presentes)):

            for palavra in range(len(self.palavras_presentes)):

                if self.palavras_presentes[tentativa]==self.palavras_presentes[palavra] and tentativa!=palavra and self.palavras_presentes[palavra] not in palavras_repetidas:

                    palavras_repetidas.append(self.palavras_presentes[palavra])

            else:

                palavras_unicas.append(self.palavras_presentes[tentativa])

        #Como uma palavra pode ser unica em um momento, mas no decorrer da criação da lista isso pode mudar
        #Foi nessesário fazer uma sessão de correção das palavras únicas

        for correcao in range(len(palavras_repetidas)):

            while palavras_repetidas[correcao] in palavras_unicas:

                palavras_unicas.remove(palavras_repetidas[correcao])

        for preposicao in range(len(self.preposicoes)):

            try:

                for comparador1 in range(len(palavras_unicas)):

                    for comparador2 in range(len(palavras_repetidas)):

                        while self.preposicoes[preposicao] == palavras_repetidas[comparador2]:

                            palavras_repetidas.remove(self.preposicoes[preposicao])


                    while self.preposicoes[preposicao] == palavras_unicas[comparador1]:

                            palavras_unicas.remove(self.preposicoes[preposicao])
                            
            except(IndexError):

                continue

        return print(f"\nAs palavras repetidas(excluindo preposições) são\n{palavras_repetidas}",
                     f"\nEnquanto as palavras únicas (excluindo preposições de uso único) são {palavras_unicas}")

while True:
   
    try:
        
        texto=input("Digite aqui um texto:\n")
        
        if texto!='':
        
            atual = Interpretador(texto)

            atual.conta_palavras()
        
            atual.conta_frases()
        
            atual.num_medio_palavras()

            atual.unicas_e_repetidas()

        else:
        
            print("Foi um prazer!")
        
            break
    
    except:

       break
