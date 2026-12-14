# 🔐 Sistema de Autenticação (Python & PostgreSQL)

Sistema de back-end para cadastro e autenticação de usuários desenvolvido em **Python** e **PostgreSQL**, aplicando boas práticas corporativas de segurança, organização modular e manipulação segura de dados.

---

## 🚀 Tecnologias e Ferramentas

* **Python 3.12** — Linguagem principal do back-end.
* **PostgreSQL** — Banco de dados relacional para persistência dos usuários.
* **SQLAlchemy & Psycopg 3** — Conexão com o banco e execução de consultas SQL parametrizadas.
* **Bcrypt** — Algoritmo de *hash* com *salt* aleatório para criptografia irreversível de senhas.
* **Python-dotenv** — Gerenciamento seguro de variáveis de ambiente e credenciais.

---

## 🛡️ Práticas de Segurança Aplicadas

* **Hash de Senhas (`bcrypt`):** Nenhuma senha é armazenada em texto puro. Todas passam por processo de *hashing* antes de serem salvas no banco.
* **Proteção contra SQL Injection:** Todas as consultas SQL (`INSERT` e `SELECT`) utilizam parâmetros nomeados (`:email`, `:nome`) via SQLAlchemy.
* **Gestão de Credenciais (`.env`):** Senhas e dados de acesso ao servidor ficam isolados em variáveis de ambiente protegidas pelo `.gitignore`.
* **Integridade no Banco:** Restrições `UNIQUE` no e-mail, chaves primárias automáticas (`GENERATED ALWAYS AS IDENTITY`) e controle de status (`ativo`) para bloqueio lógico de contas.

---

## 📂 Estrutura do Projeto

```text
auth-service-python-postgres/
├── .gitignore           # Ignora arquivos sensíveis (.env) e ambientes virtuais
├── main.py              # Ponto de entrada para testes de cadastro e login
└── app/
    ├── __init__.py      # Inicializa o pacote Python
    ├── database.py      # Configuração e motor de conexão com o PostgreSQL
    ├── service.py       # Funções de criptografia (hash) e verificação de senha
    └── auth_service.py  # Regras de negócio para registro e autenticação
```

---

## ⚙️ Como Executar o Projeto Localmente

### 1. Pré-requisitos
* Python 3.10+ instalado.
* Servidor PostgreSQL ativo.

### 2. Clonar o repositório e ativar o ambiente virtual
```bash
git clone https://github.com
cd auth-service-python-postgres

python3 -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate
```

### 3. Instalar as dependências
```bash
pip install psycopg[binary] sqlalchemy python-dotenv bcrypt
```

### 4. Configurar o Banco de Dados
Crie um banco no PostgreSQL (ex: `sistema_login`) e execute o script abaixo para criar a tabela:

```sql
CREATE TABLE usuarios (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    ativo BOOLEAN DEFAULT TRUE,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 5. Configurar as Variáveis de Ambiente
Crie um arquivo `.env` na raiz do projeto com os dados do seu servidor:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sistema_login
DB_USER=postgres
DB_PASS=sua_senha_aqui
```

### 6. Rodar a aplicação
```bash
python main.py
```

---

## 👨‍💻 Autor

Desenvolvido por **Gustavo Faria** — [GitHub](https://github.com)
