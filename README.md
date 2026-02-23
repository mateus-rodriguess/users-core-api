# 🧠 Users Core API

API RESTful para gerenciamento de usuários, construída com FastAPI, utilizando MongoDB como persistência e preparada para integração com Kafka para eventos, além de suporte a testes com Pytest e tipagem com mypy.

### 🚀 Tabela de Conteúdos

- 🏗️ Tecnologias
- 📦 Instalação
- ⚙️ Configuração
- ▶️ Executando a Aplicação
- 📌 Endpoints
- 🧪 Testes

---

### ℹ️ Sobre

Esta API serve como núcleo de gerenciamento de usuários para sistemas distribuídos. Possui endpoints CRUD para usuários e está organizada para aplicações modernas com:

- 🏗️FastAPI para rotas e documentação automática

- 📦 MongoDB para armazenamento de documentos

- ▶️ Kafka para produção/consumo de eventos

- 🧪 Pytest para garantir qualidade de código

- ⚙️ mypy para tipagem estática

---

### 🧰 Tecnologias

Este projeto utiliza:

Recurso Uso

- FastAPI Framework web principal
- MongoDB Banco de dados NoSQL
- Kafka Sistema de eventos
- Pytest Testes automatizados
- mypy Tipagem estática
- Uvicorn Servidor ASGI

---

### 📥 Instalação

Clone o projeto:

git clone https://github.com/mateus-rodriguess/users-core-api.git
cd users-core-api

Crie e ative um ambiente virtual (recomendado):

```bash
uv sync
```

Instale as dependências:

```bash
uv sync
```

### ⚙️ Configuração

Copie o arquivo de exemplo de ambiente:

```bash
cp .env.example .env
```

Edite .env com as configurações:

Ajuste os valores conforme seu ambiente.

---

### ▶️ Executando a Aplicação

Inicie a API:

```bash
fastapi dev
```

A documentação automática estará disponível em:

🧾 Swagger UI — http://localhost:8000/docs

📄 Redoc — http://localhost:8000/redoc

---

### 🧪 Testes

Execute os testes automatizados com:

```bash
uv run pytest
```
