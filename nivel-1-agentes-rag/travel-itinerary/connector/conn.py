import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()


def load_settings():
    BASE_URL = os.getenv("LOCAL_LLM_URL") or "http://localhost:1235/v1"
    API_KEY = os.getenv("LLM_API_KEY") or "local"

    prompt_template = PromptTemplate(
        template="""
        Sugira uma cidade dado o meu interesse por {interest}.
        """,
        input_variables=["interest"],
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

chain = prompt_template | model | StrOutputParser()

res = chain.invoke({"interest": "praias"})

print(res)
