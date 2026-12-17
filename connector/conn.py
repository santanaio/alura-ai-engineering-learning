import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def load_settings():
    BASE_URL = os.getenv("LOCAL_LLM_URL") or "http://localhost:1235/v1"
    API_KEY = os.getenv("LLM_API_KEY") or "local"

    model = ChatOpenAI(
        base_url=BASE_URL, api_key=API_KEY, model="qwen3.5-4b", temperature=0.5
    )

    return model


travel_days = 7
childs_quantity = 3

prompt = f"Crie um roteiro de viagem de {travel_days} dias, para uma família com {childs_quantity} crianças."

model = load_settings()

res = model.invoke(prompt)

print(res)