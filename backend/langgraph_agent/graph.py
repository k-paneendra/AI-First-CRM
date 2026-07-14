from langgraph.graph import StateGraph, END

from .state import AgentState

from .tools import log_interaction
from .dummy_tools import (
    edit_interaction,
    search_history,
    schedule_followup,
    next_best_action,
)

workflow = StateGraph(AgentState)

workflow.add_node("log_interaction", log_interaction)
workflow.add_node("edit_interaction", edit_interaction)
workflow.add_node("search_history", search_history)
workflow.add_node("schedule_followup", schedule_followup)
workflow.add_node("next_best_action", next_best_action)

workflow.set_entry_point("log_interaction")

workflow.add_edge("log_interaction", "edit_interaction")
workflow.add_edge("edit_interaction", "search_history")
workflow.add_edge("search_history", "schedule_followup")
workflow.add_edge("schedule_followup", "next_best_action")
workflow.add_edge("next_best_action", END)

graph = workflow.compile()