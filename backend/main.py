import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel

# Import Database elements
import models
from database import engine, get_db, SessionLocal

# Import LangGraph and LangChain tools
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

# Create cloud database tables automatically
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-First CRM Backend with LangGraph")

# CORS configurations
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5177",
        "http://127.0.0.1:5177"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Pydantic Schemas ---
class InteractionCreate(BaseModel):
    customer: str
    channel: str
    summary: str

class ChatRequest(BaseModel):
    question: str


# ==========================================
#  🛠️ DEFINE 5 MANDATORY LANGGRAPH TOOLS
# ==========================================

@tool
def log_interaction_tool(customer: str, channel: str, summary: str) -> str:
    """
    Log a brand-new interaction with an HCP (doctor) into the CRM.
    Use this tool when the user wants to log, write down, or save a meeting, call, or email.
    """
    db = SessionLocal()
    try:
        # Check if HCP already exists
        hcp = db.query(models.HCP).filter(models.HCP.name == customer).first()
        if not hcp:
            hcp = models.HCP(
                name=customer,
                specialty="General Practitioner",
                email=f"{customer.lower().replace(' ', '.')}@example.com"
            )
            db.add(hcp)
            db.commit()
            db.refresh(hcp)
        
        # Save Interaction
        db_interaction = models.Interaction(
            hcp_id=hcp.id,
            interaction_type=channel,
            summary=summary,
            sentiment="Neutral",
            follow_up_action="Pending"
        )
        db.add(db_interaction)
        db.commit()
        db.refresh(db_interaction)
        return f"Successfully logged! Saved interaction ID: {db_interaction.id} for Doctor: {customer}."
    except Exception as e:
        return f"Database error during logging: {str(e)}"
    finally:
        db.close()


@tool
def edit_interaction_tool(interaction_id: int, updated_summary: str) -> str:
    """
    Modify, update, or edit an existing logged interaction's summary by using its Interaction ID.
    Use this when the user requests to fix, change, or edit a saved record.
    """
    db = SessionLocal()
    try:
        interaction = db.query(models.Interaction).filter(models.Interaction.id == interaction_id).first()
        if not interaction:
            return f"Interaction with ID {interaction_id} was not found."
        
        interaction.summary = updated_summary
        db.commit()
        return f"Successfully updated Interaction ID: {interaction_id} with new details."
    except Exception as e:
        return f"Database error during edit: {str(e)}"
    finally:
        db.close()


@tool
def get_hcp_details_tool(hcp_name: str) -> str:
    """
    Query the CRM database to find contact information, specialty, and registry status for an HCP.
    """
    db = SessionLocal()
    try:
        hcp = db.query(models.HCP).filter(models.HCP.name.ilike(f"%{hcp_name}%")).first()
        if not hcp:
            return f"No record found for Doctor: {hcp_name}."
        return f"Doctor: {hcp.name} | Specialty: {hcp.specialty} | Email: {hcp.email}"
    except Exception as e:
        return f"Database error querying HCP: {str(e)}"
    finally:
        db.close()


@tool
def get_interaction_history_tool(hcp_name: str) -> str:
    """
    Retrieve historical log history and previous notes of all meetings with a specific doctor.
    """
    db = SessionLocal()
    try:
        hcp = db.query(models.HCP).filter(models.HCP.name.ilike(f"%{hcp_name}%")).first()
        if not hcp:
            return f"Doctor: {hcp_name} has no previous interactions logged."
        
        interactions = db.query(models.Interaction).filter(models.Interaction.hcp_id == hcp.id).all()
        if not interactions:
            return f"No logged history found for {hcp.name}."
        
        history_text = f"Interaction history for {hcp.name}:\n"
        for item in interactions:
            history_text += f"- ID: {item.id} | [{item.interaction_type}] -> {item.summary} (Sentiment: {item.sentiment})\n"
        return history_text
    except Exception as e:
        return f"Database error fetching history: {str(e)}"
    finally:
        db.close()


@tool
def suggest_followups_tool(summary: str) -> str:
    """
    Evaluate details of a clinical meeting summary and suggest optimal follow-up timeline actions.
    """
    # Simple semantic rule-based assistant to analyze followups
    lower_summary = summary.lower()
    if "efficacy" in lower_summary or "clinical" in lower_summary:
        return "Suggested Follow-ups: \n1. Send clinical trials brochures within 3 days.\n2. Schedule a follow-up presentation on product efficacy."
    elif "price" in lower_summary or "cost" in lower_summary:
        return "Suggested Follow-ups: \n1. Coordinate with local market access manager.\n2. Email hospital pricing tables."
    else:
        return "Suggested Follow-ups: \n1. Drop a standard follow-up greeting email.\n2. Deliver sample medication packs on the next visit."


# ==========================================
#  🤖 INITIALIZE LANGGRAPH AGENT (GEMMA-2)
# ==========================================

# Pack tools together
tools_list = [
    log_interaction_tool,
    edit_interaction_tool,
    get_hcp_details_tool,
    get_interaction_history_tool,
    suggest_followups_tool
]

def get_agent_executor():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "gsk_temp_token_holder":
        raise ValueError("Invalid Groq API Key.")
    
    # Swapped retired gemma2 for the active Llama 3.3 model
    llm = ChatGroq(
        api_key=api_key,
        model="llama-3.3-70b-versatile",  
        temperature=0
    )
    
    # Create the React Agent Graph with our 5 tools
    return create_react_agent(llm, tools_list)


# --- REST API Endpoints ---

@app.get("/")
def read_root():
    return {"status": "success", "message": "LangGraph Backend is active!"}


# Manual standard logs list fetch
@app.get("/interactions/")
def get_interactions(db: Session = Depends(get_db)):
    interactions = db.query(models.Interaction).order_by(models.Interaction.id.desc()).all()
    results = []
    for item in interactions:
        results.append({
            "id": item.id,
            "customer": item.hcp.name if item.hcp else "Unknown HCP",
            "channel": item.interaction_type,
            "summary": item.summary,
            "sentiment": item.sentiment,
            "follow_up_action": item.follow_up_action
        })
    return results


# Form interactions saving
@app.post("/interactions/")
def create_interaction(interaction: InteractionCreate, db: Session = Depends(get_db)):
    try:
        hcp = db.query(models.HCP).filter(models.HCP.name == interaction.customer).first()
        if not hcp:
            hcp = models.HCP(
                name=interaction.customer,
                specialty="General Medicine",
                email=f"{interaction.customer.lower().replace(' ', '.')}@example.com"
            )
            db.add(hcp)
            db.commit()
            db.refresh(hcp)

        db_interaction = models.Interaction(
            hcp_id=hcp.id,
            interaction_type=interaction.channel,
            summary=interaction.summary,
            sentiment="Neutral",
            follow_up_action="Pending review"
        )
        db.add(db_interaction)
        db.commit()
        db.refresh(db_interaction)

        return {
            "status": "success",
            "data": {
                "id": db_interaction.id,
                "customer": hcp.name,
                "channel": db_interaction.interaction_type,
                "summary": db_interaction.summary
            }
        }
    except Exception as e:
        db.rollback()
        print(f"DATABASE ERROR: {str(e)}")
        raise e


# Chat route wrapping the LangGraph Agent Graph executor
@app.post("/chat/")
def chat_with_crm(request: ChatRequest):
    try:
        agent_executor = get_agent_executor()
        
        system_instruction = (
            "You are an intelligent AI medical CRM copilot. "
            "You help pharmaceutical sales representatives manage database logs with doctors.\n"
            "You MUST use your provided tools to search details, add new logs, update details, or fetch history when asked."
        )

        # Execute Graph
        result = agent_executor.invoke({
            "messages": [
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": request.question}
            ]
        })
        
        # Extract response from LangGraph state output messages
        agent_reply = result["messages"][-1].content
        return {"response": agent_reply}
        
    except Exception as e:
        return {"response": f"AI Graph encountered an error: {str(e)}"}