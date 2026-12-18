
"""Tools used by the Smart Customer Support agents."""
import json

from core.models import Order
import math
import requests
import re
from simpleeval import simple_eval
from langchain_core.tools import tool
from pathlib import Path
from infra.config import get_settings
from langchain_tavily import TavilySearch
from core.models import Product
from core.rules import (
    validate_price,
    validate_discount,
    validate_tax,
)


# ==========================================
# 1. Product Search Tool
# ==========================================

@tool
def search_products(
    query: str = "",
    max_price: float | None = None,
    in_stock: bool = False,
) -> dict:
    """
    Search the electronics product catalog.

    Args:
        query: Product name, brand, or keywords.
        max_price: Optional maximum product price.
        in_stock: If True, return only products currently in stock.

    Returns:
        Matching products from the demo catalog.
    """

    if max_price is not None:
        validate_price(max_price)

    try:
        response = requests.get(
            "https://dummyjson.com/products?limit=0",
            timeout=15,
        )
        response.raise_for_status()

        raw_products = response.json().get("products", [])

    except requests.RequestException as error:
        return {
            "success": False,
            "error": f"Product catalog request failed: {error}",
            "products": [],
        }

    products = []

    search_terms = query.lower().split()

    for raw_product in raw_products:
        product = Product.model_validate(raw_product)

        searchable_text = " ".join([
            product.title,
            product.description,
            product.brand or "",
            product.category or "",
        ]).lower()

        # Match all query words
        if search_terms and not all(
            term in searchable_text for term in search_terms
        ):
            continue

        # Apply maximum price filter
        if max_price is not None and product.price > max_price:
            continue

        # Apply stock filter
        if in_stock and product.stock <= 0:
            continue

        products.append(product.model_dump())

    return {
        "success": True,
        "data_source": "DummyJSON demo catalog",
        "notice": (
            "These are demo product records, not live store inventory."
        ),
        "total_found": len(products),
        "products": products[:10],
    }


# ==========================================
# 2. Calculator Tool
# ==========================================

@tool
def calculator(expression: str) -> float:
    """
    Evaluate a mathematical expression.

    Example:
        expression = "(200 - 20) * 1.16"
    """

    try:
        result = simple_eval(expression)

        if isinstance(result, bool) or not isinstance(
            result, (int, float)
        ):
            raise ValueError("Expression must produce a numeric result.")

        if not math.isfinite(result):
            raise ValueError("Result must be a finite number.")
        return round(float(result), 2)

   

    except Exception as error:
        raise ValueError(
            f"Could not calculate the expression: {error}"
        ) from error


# ==========================================
# 3. Discount Calculation Tool
# ==========================================

@tool
def calculate_discount(
    price: float,
    discount_percentage: float,
) -> dict:
    """
    Calculate the discount amount and final price.

    Args:
        price: Original product price.
        discount_percentage: Discount percentage between 0 and 100.
    """

    validate_price(price)
    validate_discount(discount_percentage)

    discount_amount = price * (discount_percentage / 100)
    final_price = price - discount_amount

    return {
        "original_price": round(price, 2),
        "discount_percentage": discount_percentage,
        "discount_amount": round(discount_amount, 2),
        "final_price": round(final_price, 2),
    }


# ==========================================
# 4. Tax Calculation Tool
# ==========================================

@tool
def calculate_tax(
    price: float,
    tax_percentage: float,
) -> dict:
    """
    Calculate tax amount and total price.

    Args:
        price: Original price before tax.
        tax_percentage: Tax percentage between 0 and 100.
    """

    validate_price(price)
    validate_tax(tax_percentage)

    tax_amount = price * (tax_percentage / 100)
    total_price = price + tax_amount

    return {
        "original_price": round(price, 2),
        "tax_percentage": tax_percentage,
        "tax_amount": round(tax_amount, 2),
        "total_price": round(total_price, 2),
    }


# ==========================================
# 5. External Research Tool
# ==========================================




@tool
def tavily_search(query: str) -> list[dict]:
    """
    Search the web for external and up-to-date information.

    Prefer official and reliable sources when researching
    product information or other external questions.
    """

    try:
        settings = get_settings()

        if not settings.tavily_api_key:
            raise ValueError(
                "Tavily API key is missing. "
                "Please configure TAVILY_API_KEY in .env."
            )

        search_tool = TavilySearch(
            tavily_api_key=settings.tavily_api_key,
            max_results=3,
            search_depth="advanced",
            topic="general",
        )

        results = search_tool.invoke({"query": query})

        return results

    except Exception as error:
        raise RuntimeError(
            f"External research failed: {error}"
        ) from error


POLICIES_DIR = Path(__file__).resolve().parents[1] / "data" / "policies"


@tool
def search_store_policies(query: str) -> str:
    """Search TechStore policy documents for information relevant to a customer question."""

    if not query.strip():
        return "Please provide a policy-related search query."

    if not POLICIES_DIR.exists():
        return "Policy directory was not found."

    policy_files = list(POLICIES_DIR.glob("*.md"))

    if not policy_files:
        return "No policy documents are available."

    query_terms = set(re.findall(r"[a-zA-Z0-9]+", query.lower()))

    scored_policies = []

    for file_path in policy_files:
        content = file_path.read_text(encoding="utf-8")
        content_terms = set(
            re.findall(r"[a-zA-Z0-9]+", content.lower())
        )

        score = len(query_terms.intersection(content_terms))

        if score > 0:
            scored_policies.append((score, file_path.name, content))

    if not scored_policies:
        return "No relevant information was found in the available store policies."

    scored_policies.sort(key=lambda item: item[0], reverse=True)

    results = []

    for score, filename, content in scored_policies[:2]:
        results.append(
            f"Policy document: {filename}\n{content}"
        )

    return "\n\n---\n\n".join(results)

ORDERS_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "sample_data"
    / "order.json"
)


@tool
def search_orders(
    order_id: str | None = None,
    customer_id: str | None = None,
) -> str:
    """
    Search demo orders by order ID or customer ID.

    Provide at least one search parameter.
    """

    if not order_id and not customer_id:
        return "Please provide an order ID or customer ID."

    if not ORDERS_FILE.exists():
        return "Order data file was not found."

    try:
        with ORDERS_FILE.open("r", encoding="utf-8") as file:
            raw_data = json.load(file)

        orders = [
            Order.model_validate(order)
            for order in raw_data.get("orders", [])
        ]

    except (json.JSONDecodeError, OSError, ValueError) as error:
        return f"Could not read order data: {error}"

    matching_orders = []

    for order in orders:
        if order_id and order.order_id.lower() != order_id.lower():
            continue

        if customer_id and (
            not order.customer_id
            or order.customer_id.lower() != customer_id.lower()
        ):
            continue

        matching_orders.append(order.model_dump())

    if not matching_orders:
        return "No matching orders were found in the demo dataset."

    result = {
        "success": True,
        "data_source": raw_data.get("data_source", "demo"),
        "notice": raw_data.get(
            "notice",
            "These are demo orders, not live customer orders.",
        ),
        "total_found": len(matching_orders),
        "orders": matching_orders,
    }

    return json.dumps(result, indent=2)
