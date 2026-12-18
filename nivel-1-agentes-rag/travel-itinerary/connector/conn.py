import os

from dotenv import load_dotenv
from langchain_core.globals import set_debug
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from validator import LocationValidator, RestaurantValidator

load_dotenv()

set_debug(True)


def load_settings():
    BASE_URL = os.getenv("LOCAL_LLM_URL") or "http://localhost:1235/v1"
    API_KEY = os.getenv("LLM_API_KEY") or "local"

    location_parser = JsonOutputParser(pydantic_object=LocationValidator)
    restaurant_parser = JsonOutputParser(pydantic_object=RestaurantValidator)

    location_prompt_template = PromptTemplate(
        template="""
        Sugira uma cidade dado o meu interesse por {interest}.
        {output_type}
        """,
        input_variables=["interest"],
        partial_variables={"output_type": location_parser.get_format_instructions()},
    )

    restaurant_prompt_template = PromptTemplate(
        template="""
        Sugira restaurantes populares entre locais em {city}.
        {output_type}
        """,
        partial_variables={"output_type": restaurant_parser.get_format_instructions()},
    )

    culture_prompt_template = PromptTemplate(
        template="""
        Sugira atividades e locais culturais em {city}.
        """,
    )

    model = ChatOpenAI(
        base_url=BASE_URL,
        api_key=API_KEY,
        model="qwen3.5-4b",
        temperature=0.5,
        reasoning_effort="none",
        max_completion_tokens=1500,
    )

    return (
        model,
        location_prompt_template,
        restaurant_prompt_template,
        culture_prompt_template,
        location_parser,
        restaurant_parser,
    )


(
    model,
    location_prompt_template,
    restaurant_prompt_template,
    culture_prompt_template,
    location_parser,
    restaurant_parser,
) = load_settings()

first_chain = location_prompt_template | model | location_parser
second_chain = restaurant_prompt_template | model | restaurant_parser
third_chain = culture_prompt_template | model | StrOutputParser()

chain = first_chain | second_chain | third_chain

res = chain.invoke({"interest": "praias"})

print(res)
