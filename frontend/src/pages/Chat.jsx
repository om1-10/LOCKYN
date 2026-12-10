
import { useEffect, useRef, useState } from "react";
import DashboardSidebar from "../components/DashboardSidebar";
import "../styles/dashboard.css";
import "../styles/chat.css";

const suggestions = [
  "Summarize my documents",
  "What is our onboarding process?",
  "Find information about policies",
  "Explain the key points in a document",
];

export default function Chat() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [isTyping, setIsTyping] = useState(false);

  const bottomRef = useRef(null);
  const replyTimerRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
      block: "end",
    });
  }, [messages, isTyping]);

  useEffect(() => {
    return () => clearTimeout(replyTimerRef.current);
  }, []);

  function sendMessage(question) {
    const trimmed = question.trim();

    if (!trimmed || isTyping) return;

    const userMessage = {
      id: crypto.randomUUID(),
      role: "user",
      content: trimmed,
    };

    setMessages((previous) => [...previous, userMessage]);
    setInput("");
    setIsTyping(true);

    // Simulated reply for frontend preview only.
    replyTimerRef.current = setTimeout(() => {
      const assistantMessage = {
        id: crypto.randomUUID(),
        role: "assistant",
        content:
          "This is a preview of LOCKYN Intelligence. Once the FastAPI backend is connected, I will search only documents authorized for your role and department, then generate an answer using the available context.",
        sources: [
          {
            name: "Example source",
            detail: "Demo reference — not retrieved",
          },
        ],
      };

      setMessages((previous) => [
        ...previous,
        assistantMessage,
      ]);
      setIsTyping(false);
    }, 1100);
  }

  function startNewChat() {
    clearTimeout(replyTimerRef.current);
    setMessages([]);
    setInput("");
    setIsTyping(false);
  }

  function handleSubmit(event) {
    event.preventDefault();
    sendMessage(input);
  }

  return (
    <div className="dashboard-layout">
      <DashboardSidebar
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
      />

      <main className="dashboard-main chat-main">
        <header className="dashboard-topbar">
          <div className="dashboard-topbar-left">
            <button
              className="dashboard-menu-button"
              type="button"
              aria-label="Open navigation"
              onClick={() => setSidebarOpen(true)}
            >
              ☰
            </button>

            <span>WORKSPACE / AI CHAT</span>
          </div>

          <button
            type="button"
            className="chat-new-button"
            onClick={startNewChat}
          >
            + New Chat
          </button>
        </header>

        <div className="chat-workspace">
          <div className="chat-messages" aria-live="polite">
            {messages.length === 0 ? (
              <div className="chat-welcome">
                <div className="chat-welcome-icon">✧</div>

                <p className="dashboard-eyebrow">
                  LOCKYN INTELLIGENCE / DEMO
                </p>

                <h1>
                  Ask your <span>knowledge.</span>
                </h1>

                <p className="chat-welcome-description">
                  Your documents hold the answers.
                  LOCKYN helps you discover them.
                </p>

                <div className="chat-suggestions">
                  {suggestions.map((suggestion) => (
                    <button
                      type="button"
                      key={suggestion}
                      onClick={() => sendMessage(suggestion)}
                    >
                      <span>✧</span>
                      {suggestion}
                    </button>
                  ))}
                </div>
              </div>
            ) : (
              <div className="chat-thread">
                {messages.map((message) => (
                  <article
                    className={`chat-message ${message.role}`}
                    key={message.id}
                  >
                    <div className="chat-avatar">
                      {message.role === "assistant" ? "L" : "U"}
                    </div>

                    <div className="chat-message-content">
                      <span className="chat-message-author">
                        {message.role === "assistant"
                          ? "LOCKYN AI"
                          : "You"}
                      </span>

                      <p>{message.content}</p>

                      {message.sources && (
                        <div className="chat-sources">
                          <span className="chat-sources-label">
                            DEMO SOURCES
                          </span>

                          {message.sources.map((source) => (
                            <div
                              className="chat-source"
                              key={source.name}
                            >
                              <span>▤</span>

                              <div>
                                <strong>{source.name}</strong>
                                <small>{source.detail}</small>
                              </div>
                            </div>
                          ))}
                        </div>
                      )}
                    </div>
                  </article>
                ))}

                {isTyping && (
                  <div className="chat-message assistant">
                    <div className="chat-avatar">L</div>

                    <div className="chat-typing">
                      <span />
                      <span />
                      <span />
                    </div>
                  </div>
                )}

                <div ref={bottomRef} />
              </div>
            )}
          </div>

          <div className="chat-composer-wrap">
            <form
              className="chat-composer"
              onSubmit={handleSubmit}
            >
              <textarea
                aria-label="Ask LOCKYN a question"
                placeholder="Ask LOCKYN anything about your documents..."
                value={input}
                onChange={(event) => setInput(event.target.value)}
                onKeyDown={(event) => {
                  if (
                    event.key === "Enter" &&
                    !event.shiftKey &&
                    !event.nativeEvent.isComposing
                  ) {
                    event.preventDefault();
                    sendMessage(input);
                  }
                }}
                rows={2}
              />

              <div className="chat-composer-bottom">
                <span>
                  ◈ ROLE-AWARE INTELLIGENCE / DEMO
                </span>

                <button
                  type="submit"
                  aria-label="Send message"
                  disabled={!input.trim() || isTyping}
                >
                  ↑
                </button>
              </div>
            </form>

            <p className="chat-disclaimer">
              Frontend preview only. AI responses and sources
              are simulated until backend integration.
            </p>
          </div>
        </div>
      </main>
    </div>
  );
}
