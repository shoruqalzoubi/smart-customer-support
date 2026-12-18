
"""Business rules for the Smart Customer Support system."""

from core.models import Product, Order


# ==========================================
# 1. Pricing Rules
# ==========================================

def validate_price(price: float) -> None:
    """Ensure that a price is not negative."""

    if price < 0:
        raise ValueError("Price cannot be negative.")


def validate_percentage(
    percentage: float,
    name: str = "Percentage"
) -> None:
    """Ensure that a percentage is between 0 and 100."""

    if not 0 <= percentage <= 100:
        raise ValueError(f"{name} must be between 0 and 100.")


def validate_discount(discount_percentage: float) -> None:
    """Validate a discount percentage."""

    validate_percentage(discount_percentage, "Discount")


def validate_tax(tax_percentage: float) -> None:
    """Validate a tax percentage."""

    validate_percentage(tax_percentage, "Tax")


# ==========================================
# 2. Product Rules
# ==========================================

def is_product_available(product: Product) -> bool:
    """Check whether a product is currently in stock."""

    return product.stock > 0


def can_fulfill_quantity(
    product: Product,
    quantity: int
) -> bool:
    """Check whether the requested quantity is available."""

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return product.stock >= quantity


def get_product_availability(product: Product) -> str:
    """Return a human-readable product availability status."""

    if product.stock <= 0:
        return "out_of_stock"

    return "in_stock"


# ==========================================
# 3. Order Rules
# ==========================================

def is_demo_data(order: Order) -> bool:
    """Check whether an order comes from demo data."""

    return order.data_source.lower() == "demo"


def is_historical_data(order: Order) -> bool:
    """Check whether an order comes from historical data."""

    return order.data_source.lower() == "historical"


def get_order_data_notice(order: Order) -> str:
    """Return a notice explaining the reliability of order data."""

    if is_demo_data(order):
        return (
            "This order belongs to demo data. "
            "Its status does not represent a real-time order."
        )

    if is_historical_data(order):
        return (
            "This order comes from historical data. "
            "Its status does not represent live order tracking."
        )

    return (
        "The order data source is not verified. "
        "Do not present its status as real-time information."
    )


# ==========================================
# 4. Policy Rules
# ==========================================

def has_policy_evidence(policy_content: str | None) -> bool:
    """Check whether policy information is available."""

    return bool(policy_content and policy_content.strip())


def get_missing_policy_notice() -> str:
    """Return a notice when no policy evidence is available."""

    return (
        "No verified store policy information was found. "
        "Do not invent or assume policy details."
    )
