import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()


def load_settings():
    BASE_URL = os.getenv("LOCAL_LLM_URL") or "http://localhost:1235/v1"
    API_KEY = os.getenv("LLM_API_KEY") or "local"

    prompt_template = PromptTemplate(
        template="""
        Crie um roteiro de viagem de {travel_days} dias, 
        para uma família com {childs_quantity} crianças.
        """
    )

    model = ChatOpenAI(
        base_url=BASE_URL,
        api_key=API_KEY,
        model="qwen3.5-4b",
        temperature=0.5,
        reasoning_effort="none",
        max_completion_tokens=1500,
    )

    return model, prompt_template


model, prompt_template = load_settings()

travel_days = 7
childs_quantity = 3

prompt = prompt_template.format(
    travel_days=travel_days, childs_quantity=childs_quantity
)

res = model.invoke(prompt)

print(res)
