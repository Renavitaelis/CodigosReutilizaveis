#Criar uma classe banco e permitir a criação de usuários
class Usuario:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.conta_bancaria = None

    def criar_conta_bancaria(self, banco):
        if self.conta_bancaria is None:
            self.conta_bancaria = ContaBancaria(self, banco)
            print(f'Muito obrigado por criar sua conta conosco, {self.nome}!')
        else:
            print('Você já possui uma conta bancária.')

    def cancelar_conta_bancaria(self):
        if self.conta_bancaria is not None:
            print(f'Esperamos vê-lo(a) novamente um dia, {self.nome}!')
            self.conta_bancaria = None
        else:
            print('Você não possui uma conta bancária para cancelar.')

    def depositar(self, valor):
        if self.conta_bancaria is not None:
            self.conta_bancaria.depositar(valor)
        else:
            print('Você não possui uma conta bancária.')

    def sacar(self, valor):
        if self.conta_bancaria is not None:
            self.conta_bancaria.sacar(valor)
        else:
            print('Você não possui uma conta bancária.')

    def visualizar_info(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade} anos")
        if self.conta_bancaria is not None:
            self.conta_bancaria.exibir_info()
        else:
            print('Você não possui uma conta bancária.')

class ContaBancaria:
    def __init__(self, titular, banco):
        self.titular = titular
        self.banco = banco
        self.saldo = 0

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("Saldo insuficiente. Operação cancelada.")

    def exibir_info(self):
        print(f"Saldo: R$ {self.saldo:.2f}")

# Criação de um banco fictício
algum_banco = "Banco XYZ"

usuarios = {}  # Armazenar usuários em um dicionário

while True:
    try:
        n = input('Digite o seu nome: ')
        if n == '':
            print('Encerrando programa . . . ')
            break

        i = input('Digite sua idade: ')
        i = int(i) if i.isdigit() else 0  # Tratamento para idade não numérica

        if n not in usuarios:
            usuarios[n] = Usuario(n, i)

        if input("Já possui uma conta? ") == "n":
            usuarios[n].criar_conta_bancaria(algum_banco)
        else:
            usuarios[n].visualizar_info()
    except ValueError:
        print('Entrada inválida.')
    except Exception as e:
        print(f"Erro: {e}")
        break
