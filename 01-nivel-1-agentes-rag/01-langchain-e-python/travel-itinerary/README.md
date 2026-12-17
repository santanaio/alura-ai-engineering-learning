# ✈️ Travel Itinerary com LangChain

> Módulo: [Nível 1 › 01 - LangChain e Python](../README.md)

**Status:** 🚧 Em andamento

Gerador de roteiros de viagem usando **LangChain** (`PromptTemplate` + `ChatOpenAI`) apontando para um LLM local com API compatível com OpenAI.

## Stack

- Python 3.12 + [uv](https://docs.astral.sh/uv/)
- `langchain`, `langchain-openai`, `langgraph`, `pypdf`, `dotenv`

## Como rodar

```bash
cd 01-nivel-1-agentes-rag/01-langchain-e-python/travel-itinerary
```

```bash
uv sync
```

```bash
uv run python connector/conn.py
```

Variáveis de ambiente opcionais (`.env`):

| Variável | Padrão |
|---|---|
| `LOCAL_LLM_URL` | `http://localhost:1235/v1` |
| `LLM_API_KEY` | `local` |
