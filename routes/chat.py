from fastapi import APIRouter, HTTPException
from services.ai_service import generate_response


router = APIRouter(
    prefix='/chat',
    tags=['chat']
)

@router.post('/chat')
def chat_with_ai(prompt: str):
    try:
        response = generate_response(prompt)
        return {
            "message": "Success",
            "data": response
        }
    except Exception as e:
        print(f"Error occurred: {e}")
        raise HTTPException(
            status_code=500,  
            detail="Internal server error"
        )

