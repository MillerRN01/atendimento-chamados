# Atendimento e Chamados

[![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/tests-3%20passing-brightgreen)](#testes)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-online-blue)](https://millerrn01.github.io/atendimento-chamados/)

Sistema de **atendimento e gestão de chamados** com triagem automática por IA, persistência em SQLite e servidor MCP.

## Funcionalidades
- CRUD de tickets
- Triagem automática (classificação por categoria e prioridade)
- Escalonamento e resolução
- Métricas de atendimento (por status e categoria)
- Servidor MCP (KB, memória de longo prazo)
- Frontend responsivo (Tailwind) no GitHub Pages

## Stack
FastAPI, SQLAlchemy, SQLite, LangGraph, LangChain, ChromaDB, FastMCP, pytest

## Arquitetura
```
src/
  api/        # rotas FastAPI (tickets)
  models/     # modelos SQLAlchemy (Ticket)
  database.py # engine e sessão
  mcp/        # servidor MCP (kb, account, memory)
  agents/     # agentes de IA (extensível)
  rag/        # RAG (extensível)
tests/
docs/         # frontend (GitHub Pages)
data/         # datasets reais
```

## Como iniciar
```powershell
cd "E:\Projetos\4 - Atendimento e Chamados"
python iniciar.py
```

## Endpoints principais
| Método | Rota | Descrição |
|---|---|---|
| GET | /health | Status |
| GET | /tickets/ | Listar tickets |
| POST | /tickets/ | Criar ticket |
| GET | /tickets/{id} | Obter ticket |
| POST | /tickets/{id}/triage | Triagem automática |
| POST | /tickets/{id}/resolve | Resolver |
| POST | /tickets/{id}/escalate | Escalar |
| GET | /tickets/metrics/resumo | Métricas |

## Testes
```powershell
.\.venv\Scripts\python.exe -m pytest -q
```
Resultado: 3 testes passando.

## Dados reais
- `data/support_tickets.csv` (dataset de tickets de suporte)

## Agentes e MCPs recomendados
Agentops, Universal-Decision-Agent, ticket-triage-agent, helpdesk-agent, zendesk-mcp, topdesk-mcp

## Segurança
- Segredos via `.env`
- CORS configurável
- API key opcional via `X-API-Key`
- Validação com Pydantic

## Links
- Repositório: https://github.com/MillerRN01/atendimento-chamados
- GitHub Pages: https://millerrn01.github.io/atendimento-chamados/

## Licença
MIT
path: E:\Projetos\4 - Atendimento e Chamados\README.md
## Deploy (Docker)
`ash
docker build -t app .
docker run -p 8000:8000 app
`
Para GitHub Pages, o frontend esta em docs/ e consome a API via URL configuravel no topo da pagina.
