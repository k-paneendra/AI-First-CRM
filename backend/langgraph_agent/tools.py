from ai import summarize_interaction


def log_interaction(state):
    text = state["user_input"]

    result = summarize_interaction(text)

    return {
        "user_input": text,
        "response": result
    }


def edit_interaction(state):
    return {
        "user_input": state["user_input"],
        "response": "Interaction edited successfully."
    }


def get_interactions(state):
    return {
        "user_input": state["user_input"],
        "response": "Fetched all interactions."
    }


def follow_up(state):
    return {
        "user_input": state["user_input"],
        "response": "Recommended follow-up after 7 days."
    }


def sentiment_analysis(state):
    result = summarize_interaction(state["user_input"])

    return {
        "user_input": state["user_input"],
        "response": result
    }