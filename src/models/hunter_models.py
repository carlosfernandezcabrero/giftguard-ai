from pydantic import BaseModel, Field


class ScoredProduct(BaseModel):
    name: str
    description: str
    brand: str
    price_range: str
    links: list[str]


class ScoredProductWithScore(ScoredProduct):
    score: float


class HunterResult(BaseModel):
    recommended_product: ScoredProductWithScore = Field(
        description="The best gift candidate selected by The Hunter"
    )
    alternatives: list[ScoredProductWithScore] = Field(
        description="Other evaluated products"
    )
    justification: str = Field(
        description="Explanation of why this product is the best gift"
    )
