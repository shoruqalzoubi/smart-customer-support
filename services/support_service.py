
"""Service layer for handling customer support requests."""

from functools import lru_cache

from langgraph.checkpoint.memory import InMemorySaver

from agents.supervisor import create_support_supervisor
from infra.llm import get_llm


class SupportService:
    """Manage the lifecycle and execution of the support agent."""

    def __init__(self):
        self.llm = get_llm()
        self.checkpointer = InMemorySaver()

        self.supervisor = create_support_supervisor(
            self.llm,
            checkpointer=self.checkpointer,
        )

    def process_message(
        self,
        message: str,
        conversation_id: str,
    ) -> str:

        if not message or not message.strip():
            raise ValueError("Customer message cannot be empty.")

        result = self.supervisor.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": message.strip(),
                    }
                ]
            },
            config={
                "configurable": {
                    "thread_id": conversation_id,
                }
            },
        )

        # DEBUG: Inspect supervisor and worker messages.
        print("\n========== AGENT DEBUG ==========")

        for index, msg in enumerate(result["messages"]):
            print(f"\n--- MESSAGE {index} ---")
            print("TYPE:", msg.type)
            print("NAME:", getattr(msg, "name", None))
            print("CONTENT:", msg.content)
            print("TOOL CALLS:", getattr(msg, "tool_calls", None))

        print("\n=================================\n")

        # Return the final AI response.
        for msg in reversed(result["messages"]):
            if msg.type == "ai" and msg.content:
                return msg.content

        return "Sorry, I could not generate a response."


@lru_cache(maxsize=1)
def get_support_service() -> SupportService:
    """Return a shared support service instance."""

    return SupportService()
