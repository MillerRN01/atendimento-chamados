# 4 - Atendimento e Chamados

Sistema de atendimento e gestao de chamados com triagem automatica por IA, RAG sobre base de conhecimento, escalonamento e integracao com Jira/Slack/Zendesk.

## Objetivo de aprendizagem
Construir um sistema profissional de atendimento e chamados em Python, com triagem automatica, RAG, memoria de longo prazo e integracao com ferramentas de suporte.

## Stack principal
- Python 3.12+
- FastAPI (API)
- SQLAlchemy + SQLite/PostgreSQL (tickets)
- LangGraph / LangChain (orquestracao multi-agente)
- ChromaDB (RAG base de conhecimento)
- FastMCP (servidores MCP: KB, account, memory)
- Ollama (LLM local)
- Streamlit (painel de atendimento)
- httpx / slack-sdk / jira (integracoes)

## Agentes e MCPs recomendados (open source)
- niharikabanothu/Agentops (multi-agente: triage/research/resolution + RAG + MCP)
- shilpamadini/Universal-Decision-Agent-For-Customer-Support (LangGraph + MCP KB/account/memory)
- Dshikha13/ticket-triage-agent (triagem + Slack + Jira + human-in-the-loop)
- yashharkawat/helpdesk-agent (MCP client sobre 3 servidores + guardrails)
- markusvankempen/zendesk-mcp (14 ferramentas Zendesk)
- dbsanfte/topdesk-mcp (MCP Topdesk)
- Azure-Samples/azure_support_ticket_mcp (ciclo de vida Azure)
- Rogue85/kvitok (suporte open-source + MCP + eval)
- ManideepMuddagowni/Customer-Support-Ticket-Automation-Using-AI-Agents-and-MCP (automacao + email + sheets)
- skills: api-and-interface-design, python-testing-patterns, security-review

## APIs e funcoes principais
### API REST (FastAPI)
- POST /tickets - criar chamado
- GET /tickets - listar chamados (filtros: status, prioridade, categoria)
- GET /tickets/{id} - detalhe do chamado
- PUT /tickets/{id} - atualizar chamado
- POST /tickets/{id}/triage - triagem automatica (classificar, priorizar, atribuir)
- POST /tickets/{id}/resolve - tentar resolucao via RAG
- POST /tickets/{id}/escalate - escalar para humano
- POST /tickets/{id}/comment - adicionar comentario/acao
- GET /kb/search - buscar base de conhecimento
- POST /kb/ingest - ingerir documentos na KB
- GET /metrics - metricas de atendimento (SLA, tempo medio, etc.)

### MCP (ferramentas expostas)
- kb_search(query, limit) - busca na base de conhecimento
- account_get_user(external_user_id) - dados do cliente
- account_get_user_reservations(external_user_id) - reservas do cliente
- memory_write(...) / memory_search(...) / memory_get_all(...) - memoria de longo prazo
- get_ticket, get_team_for_category, get_team_members, recommend_assignee
- send_slack_recommendation, add_triage_comment (gated)

### Agentes (funcoes)
- IntakeAgent: normalizar ticket de entrada
- ClassifierAgent: classificar tipo de problema e urgencia
- SupervisorAgent: rotear entre resolver/escalation
- ResolverAgent: tentar resolver via KB + tools (com confidence score)
- ResearchAgent: busca RAG na base de conhecimento
- EscalationAgent: gerar resumo para humano
- TriageAgent: mapear categoria -> equipe -> membro disponivel

### Memoria
- Short-term: estado do LangGraph
- Long-term: SQLite/Chroma com historico de interacoes por cliente

## Estrutura de pastas
src/
  api/        # rotas FastAPI
  agents/     # agentes (intake, classifier, supervisor, resolver, escalation)
  mcp/        # servidores MCP (kb, account, memory)
  models/     # modelos SQLAlchemy
  services/   # regras de negocio
  rag/        # ingestion e retrieval
tests/
docs/
data/
config/
scripts/

## Como iniciar
1. Criar venv: python -m venv .venv
2. Ativar: .venv\Scripts\activate
3. Instalar: pip install -r requirements.txt
4. Ingerir KB: python src/main.py --ingest
5. Rodar API: uvicorn src.api.main:app --reload
6. Rodar MCP: python -m src.mcp.server
7. Rodar painel: streamlit run src/dashboard.py
path: E:\Projetos\4 - Atendimento e Chamados\README.md
## Seguranca
- Segredos via variaveis de ambiente (.env, nunca commitado).
- CORS configuravel via CORS_ORIGINS.
- API key opcional via header X-API-Key (API_KEY).
- Validacao de entrada com Pydantic.
- .gitignore exclui .env, venv, referencias e bancos locais.

## Links
- Repositorio: https://github.com/MillerRN01/atendimento-chamados
- GitHub Pages: https://millerrn01.github.io/atendimento-chamados/
