# Atendimento e Chamados

API e painel web para registrar, acompanhar e organizar chamados de atendimento. Inclui triagem por regras, histórico de alterações, métricas e uma demonstração de integração MCP.

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
## Funcionalidades

- Criação, consulta, triagem, escalonamento e resolução de chamados.
- Histórico de alterações e métricas por status, categoria, canal, prioridade e SLA.
- Validação de entrada para assunto, prioridade, canal e setor.
- Autenticação por token Bearer; chave de API opcional.
- Interface estática responsiva com modo de demonstração quando a API não está configurada.
- Servidor MCP de exemplo para busca de conhecimento e memória em processo.

A triagem da API é baseada em regras de palavras-chave; não é uma classificação feita por um modelo de IA. Os stores do servidor MCP são em memória e ilustrativos. A API usa SQLite por padrão, mas uma instalação padrão do Render sem disco persistente pode perder o banco local após reinicializações ou novos deploys.

## Tecnologias

Python, FastAPI, SQLAlchemy, SQLite, Pydantic, PyJWT, FastMCP, pytest e httpx.

## Estrutura

```text
.
├── config/             # configuração da aplicação
├── data/               # banco e dataset de demonstração locais
├── docs/               # interface estática
├── src/api/            # endpoints HTTP
├── src/mcp/            # ferramentas MCP de demonstração
├── src/models/         # modelos e entidades
├── tests/              # testes de API
├── .env.example        # modelo de configuração local
└── render.yaml         # configuração de deploy no Render
```

## Requisitos

- Python 3.12 ou superior.
- Dependências listadas em `requirements.txt`.

## Configuração e execução local

No PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite `.env` antes de iniciar. Defina `JWT_SECRET` como um valor aleatório exclusivo com pelo menos 32 caracteres e configure `ADMIN_USER` e uma `ADMIN_PASS` forte com pelo menos 12 caracteres. Os valores de exemplo são placeholders e a API recusa iniciar com eles.

```powershell
.\.venv\Scripts\python.exe -m uvicorn src.api.main:app --reload --port 8003
```

- API: <http://127.0.0.1:8003>
- OpenAPI: <http://127.0.0.1:8003/docs>
- Health check: <http://127.0.0.1:8003/health>
- Interface: abra `docs/index.html` no navegador e configure a URL da API, se necessário.

### Variáveis de ambiente principais

| Variável | Finalidade |
|---|---|
| `JWT_SECRET` | Chave exclusiva para assinar tokens; mínimo de 32 caracteres |
| `ADMIN_USER`, `ADMIN_PASS` | Credenciais usadas em `POST /auth/login` |
| `API_KEY` | Chave opcional para autenticação via `X-API-Key` |
| `CORS_ORIGINS` | Origens permitidas, separadas por vírgula |
| `ENVIRONMENT` | Use `production` no ambiente de produção |
| `DATABASE_URL` | URL SQLAlchemy; padrão `sqlite:///./data/chamados.db` |

O login retorna um token Bearer. As demais rotas protegidas exigem `Authorization: Bearer <token>` ou a chave configurada em `X-API-Key`. Em produção, configure origens CORS específicas; a aplicação recusa iniciar com wildcard.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/health` | Estado da API |
| `POST` | `/auth/login` | Obter token de acesso |
| `GET` | `/tickets/` | Listar chamados; aceita filtro por status |
| `POST` | `/tickets/` | Criar chamado |
| `GET` | `/tickets/{id}` | Consultar chamado |
| `POST` | `/tickets/{id}/triage` | Aplicar triagem por regras |
| `POST` | `/tickets/{id}/escalate` | Escalonar para atendimento N2 |
| `POST` | `/tickets/{id}/resolve` | Resolver chamado |
| `GET` | `/tickets/{id}/history` | Consultar histórico |
| `GET` | `/tickets/config/opcoes` | Listar setores, canais e prioridades permitidos |
| `GET` | `/tickets/metrics/resumo` | Totais por status e categoria |
| `GET` | `/tickets/metrics/por-prioridade` | Totais por prioridade |
| `GET` | `/tickets/metrics/por-canal` | Totais por canal |
| `GET` | `/tickets/metrics/sla` | Resolução e tempo médio |

## Servidor MCP

O servidor MCP incluído é um exemplo local. Busca, ingestão de documentos e memória usam estruturas em memória, sem persistência entre reinicializações.

```powershell
.\.venv\Scripts\python.exe -m src.mcp.server
```

## Testes

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## Deploy e links

- Repositório: <https://github.com/MillerRN01/atendimento-chamados>
- Interface: <https://millerrn01.github.io/atendimento-chamados/>
- API: configuração de serviço no Render por `render.yaml`.

Para persistir o banco SQLite no Render, configure um disco persistente ou use um banco gerenciado e ajuste `DATABASE_URL`.

## Licença

O repositório ainda não contém um arquivo de licença. Os termos de uso e redistribuição precisam ser definidos pelos mantenedores antes de declarar uma licença.
