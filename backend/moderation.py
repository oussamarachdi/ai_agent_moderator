from ollama_client import query_ollama
import json

def moderate_content(user_id: str, content: str, previous_violations: int) -> dict:
    prompt = f"""
    You are a Strict Content Moderation AI.
    Categories: Safe, Hate_Speech, Sexual, Violence, Spam
    Actions: Allow, Block, Review

    User ID: {user_id}
    User has {previous_violations} previous violations.

    classify the content: \"{content}\"

    Rules:
    - If the content is \"Safe\", the action must be \"Allow\".
    - If the content is not \"Safe\", decide based on the severity and previous violations.

    Output ONLY JSON:
    {{
        "category": "Safe | Hate_Speech | Sexual | Violence | Spam",
        "action": "Allow | Block | Review",
        "ban_duration_days": 0
    }}
    """

    response = query_ollama(prompt, model="phi3:3.8b")

    # Parse the raw_response
    try:
        parsed_response = json.loads(response["raw_response"].strip("```json").strip("```").strip())
    except (KeyError, json.JSONDecodeError) as e:
        raise ValueError(f"Failed to parse response: {response}") from e

    # Validate response format
    if not isinstance(parsed_response, dict) or "category" not in parsed_response or "action" not in parsed_response:
        raise ValueError(f"Unexpected response format: {parsed_response}")

    # Ensure Safe content always results in Allow action
    if parsed_response["category"] == "Safe" and parsed_response["action"] != "Allow":
        parsed_response["action"] = "Allow"
        parsed_response["ban_duration_days"] = 0

    return parsed_response