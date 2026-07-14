import React from "react";
import { Provider } from "react-redux";
import { store } from "./redux/store";
import Navbar from "./components/Navbar";
import InteractionForm from "./components/InteractionForm";
import AIChat from "./components/AIChat";

function App() {
  return (
    <Provider store={store}>
      <div style={{ fontFamily: "'Inter', sans-serif", backgroundColor: "#f9fafb", minHeight: "100vh" }}>
        <Navbar />
        <div style={{ padding: "20px", maxWidth: "1200px", margin: "0 auto" }}>
          <h1 style={{ fontSize: "28px", fontWeight: "700", marginBottom: "20px", color: "#111827" }}>
            Log HCP Interaction
          </h1>
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "20px" }}>
            <InteractionForm />
            <AIChat />
          </div>
        </div>
      </div>
    </Provider>
  );
}

export default App;