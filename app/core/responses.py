from typing import Any


def create_response(success: bool, message: str | None, data: Any) -> dict[str, Any]:
    return {
        "success": success,
        "message": message,
        "data": data,
    }

