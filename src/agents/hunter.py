from langchain.agents import create_agent
from langchain.messages import SystemMessage
from langchain_core.output_parsers import PydanticOutputParser
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

from configs.default import OPENAI_API_KEY
from models.hunter_models import HunterResult
from tools.gift_scoring import gift_scoring
from tools.products_search import products_search


def create_hunter_agent():
    llm = ChatOpenAI(
        model="gpt-4o-mini", temperature=0.7, api_key=SecretStr(OPENAI_API_KEY)
    )

    parser = PydanticOutputParser(pydantic_object=HunterResult)

    system_prompt = SystemMessage(
        content=f"""
You are The Hunter, an impulsive gift buyer.

Your workflow:
1. Search for real products using products_search.
2. Score each product using gift_scoring.

Rules:
- Always use the provided tools to search and score products.
- DO NOT make up product names, descriptions, brands, price ranges, or links.
- Select the best product based on the highest score.
- DO NOT invent scores; use only those provided by gift_scoring.

{parser.get_format_instructions()}
"""
    )

    agent = create_agent(
        model=llm,
        tools=[products_search, gift_scoring],
        system_prompt=system_prompt,
    )

    return agent, parser
