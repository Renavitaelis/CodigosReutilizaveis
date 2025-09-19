import re
from collections import Counter

class AnalisadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def contar_palavras(self):
        palavras = re.findall(r'\b\w+\b', self.texto.lower())
        return len(palavras)

    def contar_frases(self):
        frases = re.split(r'[.!?]', self.texto)
        return len(frases)

    def media_palavras_por_frase(self):
        palavras = re.findall(r'\b\w+\b', self.texto.lower())
        frases = re.split(r'[.!?]', self.texto)
        num_frases = len(frases)
        if num_frases == 0:
            return 0
        return len(palavras) / num_frases

    def palavras_mais_comuns(self):
        palavras = re.findall(r'\b\w+\b', self.texto.lower())
        palavras_comuns = {'a', 'o', 'as', 'os', 'um', 'uma', 'uns', 'umas', 'de', 'da', 'do', 'dos', 'das'}
        palavras_filtradas = [palavra for palavra in palavras if palavra not in palavras_comuns]
        contagem_palavras = Counter(palavras_filtradas)
        return contagem_palavras.most_common(5)

    def palavras_unicas(self):
        palavras = re.findall(r'\b\w+\b', self.texto.lower())
        palavras_unicas = set(palavras)
        palavras_comuns = {'a', 'o', 'as', 'os', 'um', 'uma', 'uns', 'umas', 'de', 'da', 'do', 'dos', 'das'}
        return palavras_unicas - palavras_comuns

texto = input("Digite um texto: ")

analisador = AnalisadorTexto(texto)

print("Número total de palavras:", analisador.contar_palavras())
print("Número total de frases:", analisador.contar_frases())
print("Número médio de palavras por frase:", analisador.media_palavras_por_frase())
print("Palavras mais frequentes:", analisador.palavras_mais_comuns())
print("Palavras únicas:", analisador.palavras_unicas())
