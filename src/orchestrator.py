from langchain_core.messages import HumanMessage

from agents.hunter import create_hunter_agent
from agents.presenter import PresenterAgent
from models.hunter_models import HunterResult


def run_giftguard(description: str) -> str:
    hunter_agent, hunter_parser = create_hunter_agent()
    hunter_raw = hunter_agent.invoke(
        {"messages": [HumanMessage(content=f"Find the best gift for: {description}")]}
    )
    hunter_result: HunterResult = hunter_parser.parse(
        hunter_raw["messages"][-1].content
    )

    presenter = PresenterAgent()
    presenter_response = presenter.run(hunter_result=hunter_result)

    return presenter_response
