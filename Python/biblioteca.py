class Livro:
    def __init__(self,titulo,autor,paginas):
        self.titulo=titulo
        self.autor=autor
        self.paginas=paginas
    def exibir_info(self):
        print(f'O {self.titulo} foi escrito por {self.autor} e possui {self.paginas} páginas')
class Biblioteca:
    def __init__(self):
        self.livros=[]
    def adicionar_livro(self,livro):
        self.livros.append(livro)
    def mostrar_livros(self):
        if not self.livros:
            print("A biblioteca está vazia.")
        else:
            print("Livros na biblioteca:")
            for livro in self.livros:
                livro.exibir_info()

# Exemplo de uso
livro1 = Livro("Harry Potter", "J.K. Rowling", 59)
livro2 = Livro("Senhor dos Anéis", "J.R.R. Tolkien", 201)

minha_biblioteca = Biblioteca()
minha_biblioteca.adicionar_livro(livro1)
minha_biblioteca.adicionar_livro(livro2)

minha_biblioteca.mostrar_livros()
