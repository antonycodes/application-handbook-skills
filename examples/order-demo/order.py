def can_approve(role: str, state: str) -> bool:
    return role == "manager" and state == "pending"

def approve(role: str, state: str) -> str:
    if not can_approve(role, state):
        raise PermissionError("not allowed")
    return "approved"
