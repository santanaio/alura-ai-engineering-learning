<h1 align="center">Travel Itinerary</h1>

<p align="center">

![linguagem](https://img.shields.io/badge/linguagem-Python-3776AB?logo=python&logoColor=white)
![stack](https://img.shields.io/badge/stack-LangChain-1C3C3C?logo=langchain&logoColor=white)
![status](https://img.shields.io/badge/status-em%20andamento-F59E0B)

</p>

> Gerador de roteiros de viagem para famílias usando LangChain e um LLM local.

## Tecnologias

| Camada | Tecnologias |
| --- | --- |
| LLM | LangChain, LangChain OpenAI, LangGraph |
| Ambiente | Python 3.12, uv, python-dotenv |

## Requisitos

- [uv](https://docs.astral.sh/uv/)
- Servidor de LLM compatível com a API da OpenAI (padrão: `http://localhost:1235/v1`, configurável com `LOCAL_LLM_URL` e `LLM_API_KEY` no `.env`)

## Como executar

```bash
uv sync
uv run python connector/conn.py
```
