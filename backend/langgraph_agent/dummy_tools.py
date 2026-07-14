def edit_interaction(state):
    return {
        "response": "Interaction edited successfully."
    }


def search_history(state):
    return {
        "response": "Found 5 previous interactions with Dr. Sharma."
    }


def schedule_followup(state):
    return {
        "response": "Follow-up scheduled for next week."
    }


def next_best_action(state):
    return {
        "response": "Recommend providing diabetes samples and scheduling a product demo."
    }