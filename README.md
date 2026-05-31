# 🚀 API de Clientes

Uma API RESTful completa para gerenciamento de clientes, desenvolvida com **Python** e **FastAPI**, utilizando **PostgreSQL** como banco de dados.

---

## 📋 Sobre o Projeto

Este projeto foi desenvolvido como parte do meu portfólio para demonstrar habilidades em desenvolvimento backend. A API permite realizar operações **CRUD** (Criar, Ler, Atualizar, Deletar) em uma base de clientes.

### 🎯 O que a API faz?

| Operação | Endpoint | Descrição |
|----------|----------|-----------|
| ➕ Criar cliente | `POST /clientes` | Cadastra um novo cliente |
| 📋 Listar clientes | `GET /clientes` | Retorna todos os clientes |
| 🔍 Buscar cliente | `GET /clientes/{id}` | Retorna um cliente específico |
| ✏️ Atualizar cliente | `PUT /clientes/{id}` | Altera dados de um cliente |
| 🗑️ Deletar cliente | `DELETE /clientes/{id}` | Remove um cliente do sistema |

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia |  Para que serve |
|------------|----------------------|
| Python | Linguagem principal |
| FastAPI | Framework web |
| PostgreSQL | Banco de dados |
| SQLAlchemy | ORM (conexão com o banco) |
| Uvicorn | Servidor ASGI |
| Pydantic | Validação de dados |

---

## 📊 Gerenciamento do Projeto com Kanban

Este projeto foi gerenciado utilizando o método **Kanban** no **Notion**, o que permitiu um acompanhamento visual de todo o desenvolvimento.

### Estrutura do Kanban no Notion

| Coluna | Descrição |
|--------|-----------|

| 🟦 **TO DO** | Planejamento |
| 🟨 **DOING** | Em andamento |
| 🟩 **DONE** | Tarefas concluídas |


1. Estrutura do Projeto:
api_clientes/
│
├── database.py # Configuração do banco e modelos
├── main.py # Rotas da API (CRUD completo)
├── .gitignore # Arquivos ignorados no Git
└── README.md # Documentação do projeto

2. Criar ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

3. Instalar dependências
pip install fastapi uvicorn sqlalchemy psycopg2-binary

4. Criar banco de dados
No pgAdmin ou terminal:
CREATE DATABASE clientes_db;

5. Configurar senha
No arquivo database.py, troque a senha do PostgreSQL:
python
DATABASE_URL = "postgresql://postgres:SUA_SENHA@localhost:5432/clientes_db"

6. Rodar a API
bash
python -m uvicorn main:app --reload

7. Acessar a API

Recurso	                     URL
API principal	             http://localhost:8000
Documentação Swagger	     http://localhost:8000/docs
Listar clientes	             http://localhost:8000/clientes

🧪 Testando a API
Pelo Swagger (recomendado)

Acesse http://localhost:8000/docs
Escolha o endpoint desejado
Clique em "Try it out"
Preencha os dados
Clique em "Execute"

Exemplo de requisição (criar cliente)
json
POST /clientes
{
  "nome": "João Silva",
  "email": "joao@email.com",
  "telefone": "11999999999",
  "cidade": "São Paulo"
}

Exemplo de resposta
json
{
  "id": 1,
  "nome": "João Silva",
  "email": "joao@email.com",
  "telefone": "11999999999",
  "cidade": "São Paulo"
}

📊 Modelo do Banco de Dados
Tabela: clientes

Coluna	   Tipo	     Obrigatório	   Descrição
id	      INTEGER	    Sim	           Chave primária
nome	  VARCHAR	    Sim	           Nome do cliente
email	  VARCHAR	    Sim	           Email único
telefone  VARCHAR	    Não	           Telefone para contato
cidade	  VARCHAR	    Não	           Cidade do cliente

📝 Comandos Úteis
O que fazer	               Comando
Rodar a API	               python -m uvicorn main:app --reload
Parar a API	               Ctrl + C
Ver clientes (navegador)   http://localhost:8000/clientes
Documentação automática	   http://localhost:8000/docs
Ver clientes no banco	   psql -U postgres -d clientes_db -c "SELECT * FROM clientes;"

✅ Aprendizados com o Projeto
Conceitos aplicados

✅ Criação de API RESTful com FastAPI
✅ Operações CRUD completas
✅ Conexão com PostgreSQL usando SQLAlchemy
✅ Uso de ORM (Object-Relational Mapping)
✅ Injeção de dependência com Depends
✅ Validação de dados com Pydantic
✅ Documentação automática com Swagger
✅ Gerenciamento de projeto com Kanban no Notion

Próximos passos (Backlog)
Adicionar validação de email (formato)
Adicionar validação de telefone (máscara)
Criar rota de busca por nome
Adicionar paginação na listagem
Implementar autenticação JWT
Criar front-end em React

📈 Status do Projeto
Etapa	                           Status
Planejamento (Kanban/Notion)	     ✅
Ambiente configurado	             ✅
Banco de dados	                     ✅
API desenvolvida	                 ✅
CRUD completo	                     ✅
Testes no Swagger	                 ✅
Documentação	                     ✅
Deploy	                             ⏳ Futuro


👨‍💻 Autor
Desenvolvido como parte do portfólio pessoal para estudos de desenvolvimento backend.

Contato: [poli.azous@gmail.com] | www.linkedin.com/in/poliana-freitas-souza | https://github.com/poliazous

📄 Licença
Este projeto está sob a licença MIT - veja o arquivo LICENSE para detalhes.

🙏 Agradecimentos

Documentação do FastAPI
Documentação do SQLAlchemy
PostgreSQL
Notion pelo gerenciamento do projeto Kanban




