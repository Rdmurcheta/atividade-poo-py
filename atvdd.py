class Aluno:
    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso = curso

    def mostrar_informacoes(self):
        print("Nome:", self.nome)
        print("Idade:", self.idade)
        print("Curso:", self.curso)
        print("------------")


aluno1 = Aluno("Davi", 16, "Desenvolvimento de Sistemas")
aluno2 = Aluno("Vanessa", 17, "Administração")
aluno3 = Aluno("Raul", 16, "Design Gráfico")


aluno1.mostrar_informacoes()
aluno2.mostrar_informacoes()
aluno3.mostrar_informacoes()