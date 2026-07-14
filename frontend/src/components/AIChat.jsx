import React, { useState } from "react";
import axios from "axios";

function AIChat() {
  const [question, setQuestion] = useState("");
  const [chat, setChat] = useState([
    { sender: "ai", text: "Hi! I'm your CRM AI. Ask me anything about your logged interactions (e.g., 'Who did I meet today?')" }
  ]);
  const [loading, setLoading] = useState(false);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;

    const userMsg = question;
    setQuestion("");
    setChat((prev) => [...prev, { sender: "user", text: userMsg }]);
    setLoading(true);

  try {
      const response = await axios.post("http://127.0.0.1:8000/chat/", { question: userMsg });
      setChat((prev) => [...prev, { sender: "ai", text: response.data.response }]);
    } catch (err) {
      setChat((prev) => [...prev, { sender: "ai", text: "Could not connect to AI. Is the backend running?" }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ backgroundColor: "#ffffff", padding: "24px", borderRadius: "8px", boxShadow: "0 1px 3px rgba(0,0,0,0.1)", display: "flex", flexDirection: "column", height: "480px" }}>
      <h2 style={{ fontSize: "18px", fontWeight: "600", marginBottom: "15px", color: "#374151" }}>AI Smart Assistant</h2>
      
      {/* Chat Window */}
      <div style={{ flex: 1, overflowY: "auto", marginBottom: "15px", paddingRight: "5px" }}>
        {chat.map((msg, index) => (
          <div key={index} style={{ display: "flex", justifyContent: msg.sender === "user" ? "flex-end" : "flex-start", marginBottom: "10px" }}>
            <div style={{
              maxWidth: "75%",
              padding: "10px 14px",
              borderRadius: "12px",
              fontSize: "14px",
              lineHeight: "1.4",
              backgroundColor: msg.sender === "user" ? "#2563eb" : "#f3f4f6",
              color: msg.sender === "user" ? "#ffffff" : "#1f2937"
            }}>
              {msg.text}
            </div>
          </div>
        ))}
        {loading && <div style={{ fontSize: "12px", color: "#9ca3af" }}>AI is thinking...</div>}
      </div>

      {/* Form Input */}
      <form onSubmit={handleSend} style={{ display: "flex", gap: "10px" }}>
        <input
          type="text"
          placeholder="Ask me anything about your logs..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          style={{ flex: 1, padding: "10px", border: "1px solid #d1d5db", borderRadius: "6px", fontSize: "14px" }}
        />
        <button type="submit" style={{ backgroundColor: "#10b981", color: "#ffffff", padding: "10px 16px", border: "none", borderRadius: "6px", fontWeight: "600", cursor: "pointer" }}>
          Send
        </button>
      </form>
    </div>
  );
}

export default AIChat;