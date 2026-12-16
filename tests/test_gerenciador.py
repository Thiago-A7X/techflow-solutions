
import sqlite3
import pytest

from src.gerenciador import GerenciadorTarefas


# Cria um banco separado para os testes
@pytest.fixture
def gerenciador_teste(tmp_path, monkeypatch):
    caminho = tmp_path / "teste.db"

    def conectar_teste():
        conexao = sqlite3.connect(caminho)

        conexao.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT NOT NULL,
                concluida INTEGER DEFAULT 0
            )
        """)

        conexao.commit()
        return conexao

    monkeypatch.setattr("src.gerenciador.conectar", conectar_teste)

    return GerenciadorTarefas()


# Testa o cadastro
def test_cadastrar(gerenciador_teste):
    gerenciador_teste.cadastrar("Estudar", "Estudar Python")

    tarefas = gerenciador_teste.listar()

    assert len(tarefas) == 1


# Testa a busca
def test_buscar(gerenciador_teste):
    gerenciador_teste.cadastrar("Estudar", "Estudar Python")

    tarefa = gerenciador_teste.buscar(1)

    assert tarefa[1] == "Estudar"


# Testa a edição
def test_editar(gerenciador_teste):
    gerenciador_teste.cadastrar("Estudar", "Estudar Python")

    gerenciador_teste.editar(1, "Programar", "Praticar Python")

    tarefa = gerenciador_teste.buscar(1)

    assert tarefa[1] == "Programar"


# Testa a exclusão
def test_excluir(gerenciador_teste):
    gerenciador_teste.cadastrar("Estudar", "Estudar Python")

    gerenciador_teste.excluir(1)

    tarefas = gerenciador_teste.listar()

    assert len(tarefas) == 0

# Testa se a tarefa foi concluída
def test_concluir(gerenciador_teste):
    gerenciador_teste.cadastrar("Estudar", "Estudar Python")

    gerenciador_teste.concluir(1)

    tarefa = gerenciador_teste.buscar(1)

    assert tarefa[3] == 1
