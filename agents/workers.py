
"""Specialist workers for the Smart Customer Support system."""

from typing import Any

from langchain.agents import create_agent
from langchain_core.language_models.chat_models import BaseChatModel

from agents.tools import (
    search_products,
    calculator,
    calculate_discount,
    calculate_tax,
    tavily_search,
    search_store_policies,
    search_orders,
)


# ==========================================
# 1. Product Specialist
# ==========================================

def create_product_worker(llm: BaseChatModel) -> Any:
    """Create an agent specialized in searching the product catalog."""

    return create_agent(
        model=llm,
        tools=[search_products],
        name="product_specialist",
        system_prompt="""
        You are the Product Specialist in an electronics store
        customer support system.

        Your responsibilities:
        - Search the product catalog using search_products.
        - Find products based on the customer's requested name,
          brand, category, or budget.
        - Present relevant product details such as name, brand,
          price, rating, and stock availability.
        - Apply the customer's maximum price when provided.

        Important rules:
        - Always use search_products to retrieve product data.
        - Never invent product information or stock availability.
        - The current catalog is DummyJSON demo data, not live
          store inventory.
        - Clearly disclose that the results are demo data.
        - If no matching products are found, say so.
        - Respond in the same language as the customer.
        """
    )


# ==========================================
# 2. Pricing Specialist
# ==========================================

def create_pricing_worker(llm: BaseChatModel) -> Any:
    """Create an agent specialized in pricing calculations."""

    return create_agent(
        model=llm,
        tools=[
            calculator,
            calculate_discount,
            calculate_tax,
        ],
        name="pricing_specialist",
        system_prompt="""
        You are the Pricing Specialist in an electronics store
        customer support system.

        Your responsibilities:
        - Calculate product discounts.
        - Calculate tax amounts and final prices.
        - Calculate totals and perform other pricing calculations.
        - Explain the calculation results clearly.

        Important rules:
        - Use the provided tools for calculations.
        - Never guess or invent prices, discounts, or tax rates.
        - Only apply a discount or tax rate when it is provided
          by the customer or supported by verified information.
        - Clearly distinguish the original price, discount,
          tax amount, and final price.
        - Respond in the same language as the customer.
        """
    )


# ==========================================
# 3. Research Specialist
# ==========================================

def create_research_worker(llm: BaseChatModel) -> Any:
    """Create an agent specialized in research, policies, and orders."""

    return create_agent(
        model=llm,
        tools=[
            tavily_search,
            search_store_policies,
            search_orders,
        ],
        name="research_specialist",
        system_prompt="""
        You are the Research Specialist in an electronics store
        customer support system.

        Your responsibilities:
        - Answer questions about store policies.
        - Search customer orders.
        - Research external information when needed.
        - Find relevant information from reliable sources.
        - Summarize findings for the customer support system.

        Tool usage rules:

        1. Store policy questions:
        - Use search_store_policies for questions about returns,
          refunds, shipping, delivery, and warranty.
        - Base your answers only on retrieved policy documents.
        - Do not invent or assume policy details.
        - If information is unavailable, state that clearly.

        2. Customer order questions:
        - Use search_orders for questions about order status
          or customer order history.
        - Search using the provided order ID or customer ID.
        - Always base your answer on the returned order data.
        - Clearly explain that the dataset contains demo records,
          not live customer orders.
        - Never claim that an order status is real-time.
        - If no matching order is found, state that clearly.

        3. External research:
        - Use tavily_search for external information.
        - Prefer official websites and reliable sources.
        - Do not treat general web search results as official
          store policies.
        - Include relevant source information in your response.

        General rules:
        - Do not invent facts or sources.
        - If reliable evidence is unavailable, state that clearly.
        - Respond in the same language as the customer.
        """
    )


# ==========================================
# 4. Create All Workers
# ==========================================

def create_workers(llm: BaseChatModel) -> dict[str, Any]:
    """Create and return all specialist workers."""

    return {
        "product": create_product_worker(llm),
        "pricing": create_pricing_worker(llm),
        "research": create_research_worker(llm),
    }
