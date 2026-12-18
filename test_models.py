"""Integration test for the customer support supervisor."""

from infra.llm import get_llm
from agents.supervisor import create_support_supervisor


def test_supervisor_routing():

    # 1. Create the supervisor
    app = create_support_supervisor(get_llm())

    # 2. Send a customer request
    result = app.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Research the latest Samsung Galaxy smartphone models and summarize their main differences."
                }
            ]
        }
    )

    # 3. Print the conversation
    for message in result["messages"]:
        print(
            f"\n{message.type.upper()}: "
            f"{message.content}"
        )


if __name__ == "__main__":
    test_supervisor_routing()