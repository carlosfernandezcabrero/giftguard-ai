from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

from configs.default import OPENAI_API_KEY
from models.hunter_models import HunterResult

SYSTEM_PROMPT = Path("src/prompts/presenter_prompt.txt")


class PresenterAgent:
    def __init__(self) -> None:
        llm = ChatOpenAI(
            model="gpt-4o-mini", temperature=0.3, api_key=SecretStr(OPENAI_API_KEY)
        )

        system_prompt = SYSTEM_PROMPT.read_text()
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                (
                    "human",
                    "Here is the structured gift recommendation:\n{hunter_result}",
                ),
            ]
        )

        self.chain = prompt | llm

    def run(self, hunter_result: HunterResult) -> str:
        response = self.chain.invoke({"hunter_result": hunter_result.model_dump()})
        return str(response.content)
