user_bans = {}

def update_ban_status(user_id: str, decision: dict):
    action = decision.get("action", "REVIEW")  # Default to "REVIEW" if "action" is missing

    if action == "BLOCK":
        ban_duration_days = decision.get("ban_duration_days", 1)
        user_bans[user_id] = user_bans.get(user_id, 0) + 1
        print(f"Banned user {user_id} for {ban_duration_days} days. Total bans: {user_bans[user_id]}")

    elif action == "ALLOW":
        print(f"User {user_id} content allowed.")
    else:
        print(f"User {user_id} content under review.")

def get_violation_count(user_id: str) -> int:
    return user_bans.get(user_id, 0)

