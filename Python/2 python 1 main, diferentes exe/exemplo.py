# exemplo.py

print("Este é o módulo exemplo.")
print(f"Valor de __name__ em exemplo.py: {__name__}")

def funcao_exemplo():
    print("Função de exemplo.")

# Adicionando um bloco condicional para permitir a chamada da função
if __name__ == "__main__":
    funcao_exemplo()
    print("Este código será executado apenas se exemplo.py for executado diretamente.")
