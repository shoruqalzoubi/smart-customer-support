
"""Groq LLM factory for the Smart Customer Support system."""

from functools import lru_cache

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_groq import ChatGroq

from infra.config import get_settings


@lru_cache
def get_llm() -> BaseChatModel:
    """Create and return the configured Groq chat model."""

    settings = get_settings()

    llm = ChatGroq(
        model=settings.groq_model,
        api_key=settings.groq_api_key,
        temperature=settings.groq_temperature,
        max_retries=2,
    )

    return llm
