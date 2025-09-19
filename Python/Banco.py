import random
aceitar = ['', 'sim', 's', 'desejo', 'desejo continuar', 'continue', 'continuar']

class Cliente:
    """Representa um cliente com nome, idade e CPF."""

    def __init__(self, nome, idade, cpf):
        """Inicializa um objeto Cliente.

        Args:
            nome (str): O nome do cliente.
            idade (int): A idade do cliente.
            cpf (str): O CPF do cliente.
        """
        self.nome = str(nome)
        self.idade = int(idade)
        self.cpf = int(cpf)

class Conta:
    """Representa uma conta bancária com um cliente associado."""

    def __init__(self, cliente):
        """Inicializa um objeto Conta.

        Args:
            cliente (Cliente): O cliente associado à conta.
        """
        self.cliente = cliente
        self.saldo = 0
        self.juros = 0
        self.numero_da_conta = self.gerar_numero_da_conta()

    def gerar_numero_da_conta(self):
        """Gera um número aleatório de conta.

        Returns:
            int: O número da conta gerado.
        """
        return random.randint(1000, 9999)

    def depositar(self, valor, banco):
        """Realiza um depósito na conta.

        Verifica se o CPF do cliente está cadastrado no banco antes de aceitar o depósito.

        Args:
            valor (float): O valor a ser depositado.
            banco (Banco): O banco onde a conta está registrada.
        """
        if self.cliente.cpf in [conta.cliente.cpf for conta in banco.contas]:
            if self.juros > 0:
                self.juros -= valor
            else:
                self.saldo += valor
                print(f'Depósito de {valor} realizado com sucesso.')
        else:
            print(f'O CPF {self.cliente.cpf} não está cadastrado no banco. Não é possível realizar o depósito.')

    def sacar(self, valor, banco):
        """Realiza um saque na conta.

        Verifica se o CPF do cliente está cadastrado no banco antes de aceitar o saque.

        Args:
            valor (float): O valor a ser sacado.
            banco (Banco): O banco onde a conta está registrada.
        """
        if self.cliente.cpf in [conta.cliente.cpf for conta in banco.contas]:
            if (self.saldo - valor) < 0:
                juros = input(f'Você está sacando um valor maior do que o possui. Deseja continuar? ')
                if juros in aceitar:
                    self.saldo -= valor
                    self.juros += valor * 0.1
                    print(f'Saque de {valor} realizado com sucesso.')
            else:
                self.saldo -= valor
                print(f'Saque de {valor} realizado com sucesso.')
        else:
            print(f'O CPF {self.cliente.cpf} não está cadastrado no banco. Não é possível realizar o saque.')

    def exibir_info(self):
        """Exibe informações sobre a conta."""
        print(f"""Cliente: {self.cliente.nome},
    Número da Conta: {self.numero_da_conta},
        Saldo: {self.saldo}, Juros: {self.juros}""")

class Banco:
    """Representa um banco com uma lista de contas bancárias."""

    def __init__(self):
        """Inicializa um objeto Banco com uma lista vazia de contas."""
        self.contas = []

    def encontrar_conta_por_cpf(self, cpf):
        """Encontra uma conta com base no CPF do cliente.

        Args:
            cpf (str): O CPF do cliente.

        Returns:
            Conta: A conta correspondente, ou None se não encontrada.
        """
        cpf_limpo = ''.join(filter(str.isdigit, str(cpf)))
        for conta in self.contas:
            cpf_conta_limpo = ''.join(filter(str.isdigit, str(conta.cliente.cpf)))
            if cpf_conta_limpo == cpf_limpo:
                return conta
        print(f'Conta com CPF {cpf} não encontrada.')

    def criar_conta(self, cliente):
        """Cria uma nova conta para o cliente no banco, se o cliente não tiver uma conta.

        Args:
            cliente (Cliente): O cliente para o qual criar a conta.
        """
        cpfs_clientes = [conta.cliente.cpf for conta in self.contas]

        if cliente.cpf not in cpfs_clientes:
            nova_conta = Conta(cliente)
            self.contas.append(nova_conta)
            print(f'Conta criada com sucesso para {cliente.nome}!')
        else:
            print(f'{cliente.nome}, você já possui uma conta conosco.')

    def mostrar_contas(self):
        """Exibe as informações de todas as contas no banco."""
        if not self.contas:
            print('O banco não possui contas.')
        else:
            print('Contas no banco:')
            for conta in self.contas:
                conta.exibir_info()

# Exemplo de uso
cliente1 = Cliente("Alice", 30, "12345678901")
cliente2 = Cliente("Bob", 25, "98765432102")
cliente3 = Cliente("Charlie", 40, "55555555555")

banco1 = Banco()

banco1.criar_conta(cliente1)
banco1.criar_conta(cliente2)
banco1.criar_conta(cliente3)
banco1.criar_conta(cliente2)
banco1.mostrar_contas()

conta_alice = banco1.encontrar_conta_por_cpf("12345678901")
conta_alice.depositar(1000, banco1)
conta_alice.sacar(500, banco1)
conta_alice.sacar(800, banco1)
conta_alice.exibir_info()

cliente4 = Cliente("Alice", 28, "11112222333")
banco1.criar_conta(cliente4)
banco1.mostrar_contas()
