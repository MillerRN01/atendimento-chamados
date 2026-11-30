from fastmcp import FastMCP

mcp = FastMCP("atendimento-mcp")

# In-memory stores (substituir por SQLite/Chroma em producao)
_kb: list[dict] = []
_memory: dict[str, list[dict]] = {}


@mcp.tool()
def kb_search(query: str, limit: int = 5) -> list[dict]:
    """Busca na base de conhecimento por termos simples."""
    q = query.lower()
    hits = [d for d in _kb if q in d.get("title", "").lower() or q in d.get("content", "").lower()]
    return hits[:limit]


@mcp.tool()
def kb_ingest(title: str, content: str) -> dict:
    """Ingere um documento na base de conhecimento."""
    _kb.append({"title": title, "content": content})
    return {"status": "ok", "total": len(_kb)}


@mcp.tool()
def account_get_user(external_user_id: str) -> dict:
    """Retorna dados basicos do cliente (mock)."""
    return {"id": external_user_id, "name": "Cliente Exemplo", "email": f"{external_user_id}@example.com"}


@mcp.tool()
def memory_write(external_user_id: str, note: str) -> dict:
    """Escreve uma nota na memoria de longo prazo do cliente."""
    _memory.setdefault(external_user_id, []).append({"note": note})
    return {"status": "ok", "count": len(_memory[external_user_id])}


@mcp.tool()
def memory_get_all(external_user_id: str) -> list[dict]:
    """Retorna toda a memoria de longo prazo do cliente."""
    return _memory.get(external_user_id, [])


if __name__ == "__main__":
    mcp.run()
