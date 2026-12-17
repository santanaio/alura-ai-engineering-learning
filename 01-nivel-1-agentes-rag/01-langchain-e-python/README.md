# LangChain e Python

- `PromptTemplate` para montar prompts com variáveis (`{travel_days}`, `{childs_quantity}`).
- `ChatOpenAI` funciona com qualquer servidor compatível com a API da OpenAI, inclusive um LLM local, trocando o `base_url`.
- Parâmetros do modelo: `temperature`, `max_completion_tokens` e `reasoning_effort`.
- Configuração via `.env` com `python-dotenv`.

Projeto: [travel-itinerary](./travel-itinerary)
