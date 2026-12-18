
import { useState, type FormEvent } from "react";
import { sendMessage } from "./services/chatService";
import type { ChatMessage } from "./types/chat";
import "./App.css";

function App() {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: crypto.randomUUID(),
      role: "assistant",
      content:
        "Hello! Welcome to TechStore. I'm your AI support assistant. How can I help you today?",
    },
  ]);

  const [input, setInput] = useState("");
  const [conversationId, setConversationId] = useState<string>();
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    const message = input.trim();

    if (!message || isLoading) return;

    const userMessage: ChatMessage = {
      id: crypto.randomUUID(),
      role: "user",
      content: message,
    };

    setMessages((previous) => [...previous, userMessage]);
    setInput("");
    setIsLoading(true);
    setError("");

    try {
      const response = await sendMessage({
        message,
        ...(conversationId
          ? { conversation_id: conversationId }
          : {}),
      });

      setConversationId(response.conversation_id);

      const assistantMessage: ChatMessage = {
        id: crypto.randomUUID(),
        role: "assistant",
        content: response.answer,
      };

      setMessages((previous) => [...previous, assistantMessage]);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong. Please try again.",
      );
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="app-container">
      <section className="chat-card">
        <header className="chat-header">
          <div className="header-icon">AI</div>
          <div>
            <h1>Smart Customer Support</h1>
            <p>TechStore AI Assistant</p>
          </div>
          <span className="status-indicator">Online</span>
        </header>

        <div className="chat-messages">
          {messages.map((message) => (
            <div
              key={message.id}
              className={`message-row ${message.role}`}
            >
              <div className="message-bubble">
                {message.content}
              </div>
            </div>
          ))}

          {isLoading && (
            <div className="message-row assistant">
              <div className="message-bubble typing">
                Thinking...
              </div>
            </div>
          )}
        </div>

        {error && <p className="error-message">{error}</p>}

        <form className="chat-input-form" onSubmit={handleSubmit}>
          <input
            type="text"
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="Type your message..."
            disabled={isLoading}
          />

          <button
            type="submit"
            disabled={!input.trim() || isLoading}
          >
            Send
          </button>
        </form>
      </section>
    </main>
  );
}

export default App;
