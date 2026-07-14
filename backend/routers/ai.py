from fastapi import APIRouter
from ai import generate_response

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/chat")
def chat(message: str):
    response = generate_response(message)

    return {
        "response": response
    }