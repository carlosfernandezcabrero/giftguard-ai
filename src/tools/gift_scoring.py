import math
from typing import Dict

from langchain.tools import tool


@tool
def gift_scoring(product: Dict) -> Dict:
    """
    Calculates a generic emotional/value score (0–100) for any product.
    The score is independent of price and based on quality and perception signals.
    """

    score = 0.0

    rating = product.get("rating")
    if isinstance(rating, (int, float)):
        score += min((rating / 5.0) * 45.0, 45.0)

    reviews = product.get("reviews")
    if isinstance(reviews, int) and reviews > 0:
        score += min(math.log10(reviews + 1) * 12.5, 25.0)

    description = product.get("description")
    if isinstance(description, str) and description:
        richness = min(len(description) / 600.0, 1.0)
        score += richness * 20.0

    if product.get("brand"):
        score += 10.0

    product["score"] = round(min(score, 100.0), 2)

    return product
