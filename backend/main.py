from fastapi import FastAPI
from moderation import moderate_content
from ban_policy import update_ban_status, get_violation_count
from appeal import review_appeal
from models import ModerationRequest, AppealRequest


app = FastAPI()


@app.post("/moderate")
def moderate(req: ModerationRequest):
    print("Moderating content for user:", req.user_id)
    violations = get_violation_count(req.user_id)
    decision = moderate_content(req.user_id, req.content, req.previous_violations)
    update_ban_status(req.user_id, decision)
    return {"decision": decision}

@app.post("/appeal")
def appeal(req: AppealRequest):
    return review_appeal(req.user_id, req.ban_reason, req.appeal_text)
    
