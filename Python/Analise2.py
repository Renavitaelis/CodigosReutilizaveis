class AnalisadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def contar_palavras(self):
        palavras = self.texto.lower().split()
        return len(palavras)

    def contar_frases(self):
        separadores = ['.', '!', '?']
        num_frases = 0
        for caractere in self.texto:
            if caractere in separadores:
                num_frases += 1
        return num_frases

    def media_palavras_por_frase(self):
        num_palavras = self.contar_palavras()
        num_frases = self.contar_frases()
        if num_frases == 0:
            return 0
        return num_palavras / num_frases

    def palavras_mais_comuns(self):
        palavras = self.texto.lower().split()
        palavras_comuns = ['a', 'o', 'as', 'os', 'um', 'uma', 'uns', 'umas', 'de', 'da', 'do', 'dos', 'das']
        contagem_palavras = {}
        for palavra in palavras:
            if palavra not in palavras_comuns:
                contagem_palavras[palavra] = contagem_palavras.get(palavra, 0) + 1
        palavras_ordenadas = sorted(contagem_palavras.items(), key=lambda x: x[1], reverse=True)
        return palavras_ordenadas[:5]

    def palavras_unicas(self):
        palavras = self.texto.lower().split()
        palavras_comuns = {'a', 'o', 'as', 'os', 'um', 'uma', 'uns', 'umas', 'de', 'da', 'do', 'dos', 'das'}
        palavras_unicas = set()
        for palavra in palavras:
            if palavra not in palavras_comuns:
                palavras_unicas.add(palavra)
        return palavras_unicas

texto = input("Digite um texto: ")

analisador = AnalisadorTexto(texto)

print("Número total de palavras:", analisador.contar_palavras())
print("Número total de frases:", analisador.contar_frases())
print("Número médio de palavras por frase:", analisador.media_palavras_por_frase())
print("Palavras mais frequentes:", analisador.palavras_mais_comuns())
print("Palavras únicas:", analisador.palavras_unicas())
