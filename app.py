
# Importa o servidor web do Python
from http.server import HTTPServer, BaseHTTPRequestHandler

# Importa ferramentas para receber dados do formulário
from urllib.parse import parse_qs

# Importa nosso gerenciador de tarefas
from src.gerenciador import GerenciadorTarefas

# Importa a conexão com o banco de dados
from src.banco import conectar


# Cria o gerenciador
gerenciador = GerenciadorTarefas()

# Cria o banco de dados
conexao = conectar()
conexao.close()


# Cria o servidor
class MeuServidor(BaseHTTPRequestHandler):

    # Mostra a página inicial
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        # Abre o arquivo HTML
        with open("templates/index.html", "r", encoding="utf-8") as arquivo:
            pagina = arquivo.read()

        # Busca as tarefas cadastradas
        tarefas = gerenciador.listar()

        # Monta a lista de tarefas
        lista = ""

        for tarefa in tarefas:
            status = "Concluída" if tarefa[3] else "Pendente"

            lista += f"""
            <div>
                <p>{tarefa[1]} - {tarefa[2]}</p>
                <p>Status: {status}</p>

                <form method="POST" action="/">
                    <input type="hidden" name="concluir" value="{tarefa[0]}">
                    <button type="submit">Marcar como concluída</button>
                </form>

                <form method="POST" action="/">
                    <input type="hidden" name="editar" value="{tarefa[0]}">
                    <input type="text" name="titulo" value="{tarefa[1]}" required>
                    <input type="text" name="descricao" value="{tarefa[2]}" required>
                    <button type="submit">Salvar edição</button>
                </form>

                <form method="POST" action="/" onsubmit="return confirm('Tem certeza que deseja excluir esta tarefa?');">
                    <button type="submit" name="excluir" value="{tarefa[0]}">
                        Excluir
                    </button>
                </form>
            </div>
            """

        # Mostra as tarefas dentro da página
        pagina = pagina.replace(
            "<p>Nenhuma tarefa cadastrada.</p>",
            lista if tarefas else "<p>Nenhuma tarefa cadastrada.</p>"
        )

        # Envia a página para o navegador
        self.wfile.write(pagina.encode("utf-8"))

    # Recebe os dados enviados pelo formulário
    def do_POST(self):
        tamanho = int(self.headers["Content-Length"])
        dados = self.rfile.read(tamanho).decode("utf-8")
        dados = parse_qs(dados)

        # Verifica se o usuário quer excluir uma tarefa
        if "excluir" in dados:
            id = int(dados["excluir"][0])
            gerenciador.excluir(id)

        # Verifica se o usuário quer concluir uma tarefa
        elif "concluir" in dados:
            id = int(dados["concluir"][0])
            gerenciador.concluir(id)

        # Verifica se o usuário quer editar uma tarefa
        elif "editar" in dados:
            id = int(dados["editar"][0])
            titulo = dados["titulo"][0]
            descricao = dados["descricao"][0]
            gerenciador.editar(id, titulo, descricao)

        else:
            # Recebe os dados da nova tarefa
            titulo = dados["titulo"][0]
            descricao = dados["descricao"][0]

            # Salva a tarefa no banco
            gerenciador.cadastrar(titulo, descricao)

        # Volta para a página inicial
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


# Inicia o servidor
servidor = HTTPServer(("", 8000), MeuServidor)

print("TaskManager iniciado!")
print("Acesse: http://localhost:8000")

servidor.serve_forever()
