
# TechFlow Solutions

## Sobre o projeto

O TechFlow Solutions é um sistema web de gerenciamento de tarefas desenvolvido como projeto acadêmico de Engenharia de Software.

## Objetivo

Facilitar o cadastro, a organização e o acompanhamento de tarefas por meio de uma aplicação simples e funcional.

## Funcionalidades

- Cadastrar tarefas com título e descrição.
- Listar tarefas cadastradas.
- Editar tarefas.
- Excluir tarefas.
- Buscar tarefas.
- Marcar tarefas como concluídas.
- Acompanhar o status das tarefas.

## Tecnologias utilizadas

- Python
- SQLite
- HTML
- Git e GitHub
- Pytest
- GitHub Actions

## Estrutura do projeto

- `app.py`: arquivo principal da aplicação web.
- `src/`: contém as classes e a lógica de gerenciamento das tarefas.
- `templates/`: contém as páginas HTML.
- `static/`: contém os arquivos estáticos.
- `tests/`: contém os testes automatizados.
- `.github/workflows/`: contém a configuração da integração contínua.
- `diagrama_casos_de_uso.drawio`: diagrama UML de casos de uso.
- `diagrama_classes.drawio`: diagrama UML de classes.

## Como executar o projeto

1. Instale o Python.
2. Abra a pasta do projeto no terminal.
3. Execute:

```bash
python app.py
```

4. Acesse no navegador:

```text
http://localhost:8000
```

## Testes automatizados

Para executar os testes, instale o Pytest:

```bash
pip install pytest
```

Depois, execute:

```bash
python -m pytest -v
```

Os testes verificam as operações de cadastro, busca, edição, exclusão e conclusão de tarefas.

## Metodologia

O desenvolvimento foi organizado utilizando um quadro Kanban no GitHub Projects, com etapas de planejamento, desenvolvimento, revisão e conclusão.

Essa metodologia permitiu acompanhar as atividades e organizar as entregas durante o desenvolvimento.

## Diagramas UML

O projeto possui dois diagramas UML:

- **Diagrama de casos de uso:** representa as funcionalidades disponíveis para o usuário.
- **Diagrama de classes:** representa a organização das classes e suas responsabilidades.

Os arquivos editáveis estão disponíveis na raiz do repositório.

## Integração contínua

O projeto utiliza GitHub Actions para executar automaticamente os testes com Pytest, permitindo verificar se as funcionalidades continuam funcionando corretamente.

## Alteração de escopo

Durante o desenvolvimento, foi identificada a necessidade de permitir que o usuário marcasse suas tarefas como concluídas.

Essa funcionalidade foi adicionada ao sistema, testada automaticamente com Pytest e integrada ao GitHub Actions. A alteração também foi registrada no quadro Kanban do projeto.

## Autor

Thiago Henrique da Silva
