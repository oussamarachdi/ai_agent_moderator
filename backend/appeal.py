from ollama_client import query_ollama

def review_appeal(user_id: str, appeal_text: str, ban_reason: str) -> dict:
    prompt = f"""
    You are an appeal reviewer AI.
    User ID : {user_id}
    ban_reason : {ban_reason}
    UserAppeal : {appeal_text}

    Decide :
    - Keep the ban
    - Reduce the ban
    - Remove the ban

    Output JSON:
    {{
        "Decision": "KEEP" | "REDUCE" | "REMOVE",
        "new_ban_duration_days": 0
    }}
    """
    return query_ollama(prompt)
