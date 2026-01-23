import requests
from langchain.tools import tool

from configs.default import ALLOWED_PRODUCTS_SOURCES, SERPAPI_API_KEY
from models.hunter_models import ScoredProduct

SERPAPI_URL = "https://serpapi.com/search"


@tool
def products_search(query: str) -> list[ScoredProduct]:
    """
    Performs a real Google Shopping search using SerpAPI.
    Returns a list of ScoredProduct objects that contains important information about product.
    """

    params = {
        "engine": "google_shopping",
        "q": query,
        "hl": "es",
        "gl": "es",
        "api_key": SERPAPI_API_KEY,
        "safe": "active",
    }
    products_response = requests.get(SERPAPI_URL, params=params)
    products_response.raise_for_status()
    products = products_response.json().get("shopping_results", [])

    selected_products: list[ScoredProduct] = []
    i = 0
    while len(selected_products) < 5 and products and i < len(products):
        product = products[i]
        i += 1

        source = product.get("source")
        if source not in ALLOWED_PRODUCTS_SOURCES:
            continue

        product_response = requests.get(
            product.get("serpapi_immersive_product_api"),
            params={"api_key": SERPAPI_API_KEY},
        )
        product_response.raise_for_status()
        product_details = product_response.json().get("product_results")

        price_range = product_details.get("price_range", None)
        links_to_buy = [
            store.get("link") for store in product_details.get("stores", [])
        ]
        description = product_details.get("about_the_product", {}).get(
            "description", None
        )

        if not price_range or not links_to_buy or not description:
            continue

        selected_products.append(
            ScoredProduct(
                name=product_details.get("title"),
                links=links_to_buy,
                description=description,
                brand=product_details.get("brand", ""),
                price_range=price_range,
            )
        )

    return selected_products
