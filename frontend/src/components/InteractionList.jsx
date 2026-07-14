import React from "react";
import { useSelector } from "react-redux";

function InteractionList() {
  // Grab the list of logged interactions and loading states from Redux
  const { list, loading, error } = useSelector((state) => state.interactions);

  return (
    <div style={{
      backgroundColor: "#ffffff",
      padding: "24px",
      borderRadius: "8px",
      boxShadow: "0 1px 3px rgba(0,0,0,0.1)",
      marginTop: "20px",
      gridColumn: "1 / -1" // Tells the table to span across the entire width of the page
    }}>
      <h2 style={{ fontSize: "18px", fontWeight: "600", marginBottom: "15px", color: "#374151" }}>
        Logged Interaction History
      </h2>

      {loading && <p style={{ color: "#4b5563" }}>Fetching latest database entries...</p>}
      {error && <p style={{ color: "#ef4444" }}>Error loading logs: {error}</p>}
      {!loading && list.length === 0 && (
        <p style={{ color: "#9ca3af" }}>No interactions logged in this session yet.</p>
      )}

      {!loading && list.length > 0 && (
        <div style={{ overflowX: "auto" }}>
          <table style={{ width: "100%", borderCollapse: "collapse", textAlign: "left", fontSize: "14px" }}>
            <thead>
              <tr style={{ borderBottom: "2px solid #e5e7eb", color: "#4b5563", fontWeight: "600" }}>
                <th style={{ padding: "12px 10px" }}>Doctor Name (HCP)</th>
                <th style={{ padding: "12px 10px" }}>Type</th>
                <th style={{ padding: "12px 10px" }}>Interaction Summary</th>
                <th style={{ padding: "12px 10px" }}>AI Sentiment</th>
                <th style={{ padding: "12px 10px" }}>AI Follow-up Action</th>
              </tr>
            </thead>
            <tbody>
              {list.map((item) => (
                <tr key={item.id} style={{ borderBottom: "1px solid #f3f4f6" }}>
                  <td style={{ padding: "12px 10px", fontWeight: "600", color: "#111827" }}>
                    {item.customer}
                  </td>
                  <td style={{ padding: "12px 10px" }}>
                    <span style={{
                      padding: "4px 8px",
                      borderRadius: "12px",
                      fontSize: "12px",
                      fontWeight: "500",
                      backgroundColor: item.channel === "Meeting" ? "#dbeafe" : item.channel === "Call" ? "#d1fae5" : "#fef3c7",
                      color: item.channel === "Meeting" ? "#1e40af" : item.channel === "Call" ? "#065f46" : "#92400e"
                    }}>
                      {item.channel}
                    </span>
                  </td>
                  <td style={{ padding: "12px 10px", color: "#4b5563", maxWidth: "300px" }}>
                    {item.summary}
                  </td>
                  <td style={{ padding: "12px 10px" }}>
                    <span style={{
                      padding: "4px 8px",
                      borderRadius: "12px",
                      fontSize: "12px",
                      fontWeight: "600",
                      backgroundColor: item.sentiment === "Positive" ? "#d1fae5" : item.sentiment === "Negative" ? "#fee2e2" : "#f3f4f6",
                      color: item.sentiment === "Positive" ? "#065f46" : item.sentiment === "Negative" ? "#991b1b" : "#374151"
                    }}>
                      {item.sentiment || "Neutral"}
                    </span>
                  </td>
                  <td style={{ padding: "12px 10px", color: "#6b7280", fontStyle: "italic" }}>
                    {item.follow_up_action || "None detected."}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default InteractionList;