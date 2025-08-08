from pydantic import BaseModel

class ModerationRequest(BaseModel):
    user_id: int
    content: str
    previous_violations: int = 0

class AppealRequest(BaseModel):
    user_id: int
    ban_reason: str
    appeal_text: str