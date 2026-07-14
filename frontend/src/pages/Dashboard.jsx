import Navbar from "../components/Navbar";
import InteractionForm from "../components/InteractionForm";
import AIChat from "../components/AIChat";

function Dashboard() {
  return (
    <>
      <Navbar />

      <div
        style={{
          maxWidth: "900px",
          margin: "30px auto",
        }}
      >
        <InteractionForm />

        <br />

        <AIChat />
      </div>
    </>
  );
}

export default Dashboard;