
"""Main entry point for the Smart Customer Support system."""

from agents.supervisor import create_support_supervisor
from infra.llm import get_llm


def create_application():
    """Initialize and return the customer support application."""

    llm = get_llm()

    supervisor = create_support_supervisor(llm)

    return supervisor


def run_support_request(app, message: str) -> str:
    """Process a customer request and return the final response."""

    if not message or not message.strip():
        raise ValueError("Customer message cannot be empty.")

    result = app.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message,
                }
            ]
        }
    )

    # Retrieve the final response from the conversation
    for msg in reversed(result["messages"]):
        if msg.type == "ai" and msg.content:
            return msg.content

    return "Sorry, I could not generate a response."


def main():
    """Run the interactive customer support application."""

    app = create_application()

    print("\nSmart Customer Support System")
    print("Type 'exit' to quit.\n")

    while True:
        message = input("Customer: ").strip()

        if message.lower() in {"exit", "quit"}:
            print("Support session ended.")
            break

        try:
            response = run_support_request(app, message)

            print(f"\nSupport: {response}\n")

        except Exception as error:
            print(f"\nError processing request: {error}\n")


if __name__ == "__main__":
    main()
