# Personal Finance App

## Sobre o Projeto

Aplicação web para acompanhar finanças pessoais de forma simples, organizando gastos e facilitando a análise do orçamento mensal.

Funcionalidades:
- Cadastro de compras parceladas, assinaturas, despesas, cartões, categorias e rendas
- Cálculo automático da primeira fatura com base no dia de fechamento do cartão
- Filtro de compras por cartão e categoria, e visualização por mês
- Resumo mensal com total gasto, renda e saldo
- Gráficos de gasto por cartão e distribuição dos gastos do mês

---

## Estrutura do Projeto

```text
.
├── .streamlit/            # Configuração do tema
├── app/
│   ├── charts/            # Gráficos Plotly
│   ├── components/        # Dialogs de cadastro e filtros
│   ├── database/          # Engine, sessão e Base
│   ├── models/            # Modelos ORM
│   ├── pages/             # Páginas da interface
│   ├── repositories/      # Acesso ao banco (queries SQLAlchemy)
│   ├── services/          # Orquestração (sessão + repositório + transform)
│   ├── transforms/        # Transformações com pandas
│   └── main.py            # Entrada do Streamlit (navegação e cadastros)
├── docs/                  # Diagrama ER (DBML)
├── sql/
│   ├── ddl/               # Criação das tabelas
│   └── seed/              # Dados iniciais (cartões e categorias)
├── tests/                 # Testes unitários e de integração
├── .dockerignore
├── .env.example
├── .gitignore
├── .python-version
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
└── uv.lock
```

---

## Stack Tecnológica

| Tecnologia | Uso |
|---|---|
| Python 3.11 | Linguagem principal |
| Streamlit | Interface web |
| Plotly | Gráficos |
| pandas | Transformação e formatação dos dados |
| SQLAlchemy | ORM e queries |
| PyMySQL | Driver de conexão com o MySQL |
| MySQL 8.4 | Banco de dados |
| Docker / Docker Compose | Containerização e orquestração |
| uv | Gerenciamento de dependências |
| pytest / Testcontainers | Testes (integração com MySQL em container) |

---

## Como Executar

### Pré-requisitos
- Docker

### Passos

1. Clone o repositório:

```bash
git clone https://github.com/gustavocljesus/personal-finance-app-streamlit.git
cd personal-finance-app-streamlit
```

2. Crie o arquivo `.env` e preencha as variáveis:

```bash
cp .env.example .env
```

3. Suba o ambiente:

```bash
docker compose up -d
```

4. Acesse a aplicação em http://localhost:8501

### Seed (opcional)

Popula o banco com cartões e categorias de exemplo:

```bash
docker compose cp sql/seed/seed.sql mysql:/tmp/seed.sql
docker compose exec mysql sh -c 'mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE" < /tmp/seed.sql'
```