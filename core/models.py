
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


# 1. Incoming customer request
class CustomerRequest(BaseModel):
    """Represents an incoming customer support request."""

    message: str = Field(
        min_length=1,
        description="The customer's original message."
    )

    customer_id: str | None = Field(
        default=None,
        description="Optional customer identifier."
    )


# 2. Product information
class Product(BaseModel):
    """Represents a product retrieved from the product catalog."""

    model_config = ConfigDict(
        extra="ignore",
        populate_by_name=True
    )

    id: int
    title: str
    description: str = ""
    category: str | None = None
    brand: str | None = None

    price: float = Field(ge=0)
    discount_percentage: float | None = Field(
        default=None,
        alias="discountPercentage",
        ge=0,
        le=100
    )

    rating: float | None = Field(default=None, ge=0, le=5)
    stock: int = Field(ge=0)

    thumbnail: str | None = None
    images: list[str] = Field(default_factory=list)


# 3. Order item
class OrderItem(BaseModel):
    """Represents a product included in an order."""

    product_id: int
    title: str
    quantity: int = Field(gt=0)
    unit_price: float = Field(ge=0)


# 4. Order information
class Order(BaseModel):
    """Represents a customer order."""

    order_id: str
    customer_id: str | None = None
    status: str

    total_amount: float = Field(ge=0)

    items: list[OrderItem] = Field(default_factory=list)

    data_source: str = Field(
        default="demo",
        description="Indicates whether the order comes from demo or historical data."
    )


# 5. Individual agent response
class AgentResponse(BaseModel):
    """Represents the result returned by an individual worker."""

    worker_name: str
    answer: str

    success: bool = True

    data: dict[str, Any] = Field(default_factory=dict)
    sources: list[str] = Field(default_factory=list)

    error: str | None = None


# 6. Final customer support response
class SupportResponse(BaseModel):
    """Represents the final response returned to the customer."""

    answer: str

    products: list[Product] = Field(default_factory=list)
    order: Order | None = None

    sources: list[str] = Field(default_factory=list)
    workers_used: list[str] = Field(default_factory=list)
