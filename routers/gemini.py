from fastapi import APIRouter

from service import geminiService

router = APIRouter()

@router.get("/{image_name}")
def call(image_name: str):

    gemini = geminiService.GeminiService('AIzaSyDKVOyY4Lds4PqNLzXedZlzI6veDORY50I', 'gemini-1.5-flash')


    return ""
