import React, { useState } from "react";
import { useDispatch } from "react-redux";
import { addInteraction } from "../redux/store";

function InteractionForm() {
  const dispatch = useDispatch();
  
  const [customer, setCustomer] = useState("");
  const [channel, setChannel] = useState("Meeting");
  const [summary, setSummary] = useState("");
  const [isSaving, setIsSaving] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!customer || !summary) {
      alert("Please fill in all fields!");
      return;
    }

    setIsSaving(true);

    try {
      // Dispatch the action and wait for the backend response
      const resultAction = await dispatch(addInteraction({ customer, channel, summary }));
      
      if (addInteraction.fulfilled.match(resultAction)) {
        alert("🎉 Success! Saved to Neon Cloud Database.");
        setCustomer("");
        setSummary("");
      } else {
        // If the backend or redux rejected it, show the real reason
        const errorMsg = resultAction.error?.message || "Unknown database error";
        alert(`❌ Failed to save: ${errorMsg}`);
      }
    } catch (err) {
      alert(`❌ Network Error: ${err.message}`);
    } finally {
      setIsSaving(false);
    }
  };

  const inputStyle = {
    width: "100%",
    padding: "10px",
    marginBottom: "15px",
    border: "1px solid #d1d5db",
    borderRadius: "6px",
    fontSize: "14px",
    boxSizing: "border-box"
  };

  return (
    <div style={{ backgroundColor: "#ffffff", padding: "24px", borderRadius: "8px", boxShadow: "0 1px 3px rgba(0,0,0,0.1)" }}>
      <h2 style={{ fontSize: "18px", fontWeight: "600", marginBottom: "20px", color: "#374151" }}>
        Log New Interaction
      </h2>
      <form onSubmit={handleSubmit}>
        <label style={{ display: "block", fontSize: "14px", fontWeight: "500", marginBottom: "5px", color: "#4b5563" }}>
          HCP Name (Doctor Name)
        </label>
        <input
          type="text"
          placeholder="e.g. Dr. Bruce Banner"
          value={customer}
          disabled={isSaving}
          onChange={(e) => setCustomer(e.target.value)}
          style={inputStyle}
        />

        <label style={{ display: "block", fontSize: "14px", fontWeight: "500", marginBottom: "5px", color: "#4b5563" }}>
          Interaction Type
        </label>
        <select
          value={channel}
          disabled={isSaving}
          onChange={(e) => setChannel(e.target.value)}
          style={inputStyle}
        >
          <option value="Meeting">Meeting</option>
          <option value="Email">Email</option>
          <option value="Call">Call</option>
        </select>

        <label style={{ display: "block", fontSize: "14px", fontWeight: "500", marginBottom: "5px", color: "#4b5563" }}>
          Interaction Summary
        </label>
        <textarea
          placeholder="Summarize your conversation here..."
          value={summary}
          disabled={isSaving}
          onChange={(e) => setSummary(e.target.value)}
          rows="4"
          style={inputStyle}
        />

        <button
          type="submit"
          disabled={isSaving}
          style={{
            width: "100%",
            backgroundColor: isSaving ? "#9ca3af" : "#2563eb",
            color: "#ffffff",
            padding: "12px",
            border: "none",
            borderRadius: "6px",
            fontSize: "16px",
            fontWeight: "600",
            cursor: isSaving ? "not-allowed" : "pointer"
          }}
        >
          {isSaving ? "Saving to Cloud..." : "Save Interaction"}
        </button>
      </form>
    </div>
  );
}

export default InteractionForm;