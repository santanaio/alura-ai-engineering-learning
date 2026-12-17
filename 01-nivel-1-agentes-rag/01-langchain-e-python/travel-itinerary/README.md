# ✈️ travel-itinerary

Gera roteiros de viagem para famílias usando LangChain (`PromptTemplate` + `ChatOpenAI`) com um LLM rodando localmente. Ainda está em construção.

## Rodando

Precisa do [uv](https://docs.astral.sh/uv/) e de um servidor de LLM compatível com a API da OpenAI.

```bash
uv sync
```

```bash
uv run python connector/conn.py
```

Por padrão ele usa `http://localhost:1235/v1`. Para trocar, defina `LOCAL_LLM_URL` e `LLM_API_KEY` num `.env`.
