# FastAPI Cars 

API para gerenciamento de carros, construída com **FastAPI** e **SQLAlchemy**.  
Inclui endpoints completos para operações **CRUD** (Create, Read, Update, Delete), integração com **Alembic** para migrações de banco de dados e suporte a documentação automática via **OpenAPI**.

---

## 📁 Estrutura do Projeto

```
fastapi-cars/
├── database/
│   └── database.py           # Configuração da conexão e sessão do banco
├── docs/
│   └── index.md              # Documentação gerada pelo MkDocs
├── fast_car_api/
│   ├── __init__.py
│   └── app.py                # Ponto de entrada principal da aplicação FastAPI
├── migrations/               # Diretório de migrações Alembic
│   ├── versions/
│   │   └── b2a165a100bf_create_cars_table.py
│   ├── README
│   ├── env.py
│   └── script.py.mako
├── models/
│   └── cars.py               # Definição da tabela e modelo Cars (ORM)
├── routers/
│   └── routers.py            # Rotas e endpoints da API
├── schemas/
│   └── schemas.py            # Schemas Pydantic (validação e serialização)
├── tests/
│   └── .gitkeep              # Placeholder para testes futuros
├── .gitignore
├── README.md
├── alembic.ini
├── mkdocs.yml
├── pyproject.toml
└── requirements.txt
```

---

## ⚙️ Configuração do Ambiente

1. **Clonar o repositório:**
   ```
   git clone https://github.com/Rildian/crud-w-cars
   cd fastapi-cars
   ```

2. **Criar e ativar o ambiente virtual:**
   ```
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   .venv\Scripts\activate   # Windows
   ```

3. **Instalar dependências:**
   ```
   pip install -r requirements.txt
   ```

4. **Executar migrações do banco:**
   ```
   alembic upgrade head
   ```

5. **Iniciar a aplicação:**
   ```
   task run
   ```

---

## 🧱 Estrutura dos Principais Módulos

### `models/cars.py`
Define o modelo ORM da tabela `cars`:

```python
class Cars(Base):
    __tablename__ = "cars"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    color = Column(String, nullable=True)
    factory_year = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
```

---

### `routers/routers.py`
Define os endpoints principais da API.

| Método | Endpoint | Descrição |
|--------|-----------|-----------|
| **POST** | `/api/v1/cars/create-cars` | Cria um novo carro |
| **GET** | `/api/v1/cars/get-car-info` | Lista todos os carros |
| **GET** | `/api/v1/cars/get-the-car-{car_id}` | Retorna um carro específico |
| **PUT** | `/api/v1/cars/edit-car-{car_id}` | Edita todas as informações de um carro |
| **PATCH** | `/api/v1/cars/edit-only-one-feature-{car_id}` | Atualiza um campo específico |
| **DELETE** | `/api/v1/cars/delete-{car_id}` | Remove um carro do banco |

---

### `database/database.py`
Gerencia a conexão e a sessão com o banco de dados via SQLAlchemy.

---

### `schemas/schemas.py`
Define os modelos **Pydantic** usados para validação e serialização de dados.


---

## 🧭 Ferramentas de Desenvolvimento

- **FastAPI** — Framework principal da API.
- **SQLAlchemy** — ORM para manipulação do banco de dados.
- **Alembic** — Controle de versões e migrações.
- **Pydantic** — Validação de dados.
- **Ruff** — Linter e formatador.
- **Taskipy** — Automação de tarefas.
- **MkDocs** — Geração de documentação.

---

## 🧰 Comandos úteis (via Taskipy)

| Comando | Ação |
|----------|------|
| `task run` | Executa a aplicação |
| `task lint` | Executa verificação de estilo |
| `task lint_fix` | Corrige automaticamente problemas de estilo |
| `task format` | Formata o código |
| `task docs` | Inicia servidor local do MkDocs em `127.0.0.1:8001` |

---

## 📜 Repositório
Você pode acessar o repositório do projeto <a href="https://github.com/Rildian/crud-w-cars" target="_blank">clicando aqui</a>
