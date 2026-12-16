
# Classe que representa uma tarefa do nosso sistema
class Tarefa:

    # Cria uma nova tarefa com seus dados
    def __init__(self, id, titulo, descricao):
        self.id = id  # Número de identificação da tarefa
        self.titulo = titulo  # Nome da tarefa
        self.descricao = descricao  # Explicação da tarefa
        self.concluida = False  # Toda tarefa começa como não concluída

    # Função para marcar a tarefa como concluída
    def concluir(self):
        self.concluida = True

    # Função para editar o título e a descrição
    def editar(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao
