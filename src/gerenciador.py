
# Importa a conexão com o banco de dados
from .banco import conectar

# Classe que controla as tarefas
class GerenciadorTarefas:

    # Cadastra uma nova tarefa
    def cadastrar(self, titulo, descricao):
        conexao = conectar()
        conexao.execute(
            "INSERT INTO tarefas (titulo, descricao) VALUES (?, ?)",
            (titulo, descricao)
        )
        conexao.commit()
        conexao.close()

    # Mostra todas as tarefas
    def listar(self):
        conexao = conectar()
        tarefas = conexao.execute("SELECT * FROM tarefas").fetchall()
        conexao.close()
        return tarefas

    # Busca uma tarefa pelo ID
    def buscar(self, id):
        conexao = conectar()
        tarefa = conexao.execute(
            "SELECT * FROM tarefas WHERE id = ?", (id,)
        ).fetchone()
        conexao.close()
        return tarefa

    # Edita uma tarefa
    def editar(self, id, titulo, descricao):
        conexao = conectar()
        conexao.execute(
            "UPDATE tarefas SET titulo = ?, descricao = ? WHERE id = ?",
            (titulo, descricao, id)
        )
        conexao.commit()
        conexao.close()

    # Marca uma tarefa como concluída
    def concluir(self, id):
        conexao = conectar()
        conexao.execute(
            "UPDATE tarefas SET concluida = 1 WHERE id = ?",
            (id,)
        )
        conexao.commit()
        conexao.close()

    # Exclui uma tarefa
    def excluir(self, id):
        conexao = conectar()
        conexao.execute("DELETE FROM tarefas WHERE id = ?", (id,))
        conexao.commit()
        conexao.close()
