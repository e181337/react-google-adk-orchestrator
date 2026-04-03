from typing import Any, Dict

def build_initial_state(user_question: str) -> Dict[str, any]:
    return {
        "user_question": user_question,
        "step_count": 0,
        "search_history": [],
        "latest_search_results": None,
        "latest_calculation": None,
        "final_answer": None,
        "errors": [],
        "decision": None,
    }
