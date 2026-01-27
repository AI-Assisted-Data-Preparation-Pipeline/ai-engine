from fastapi import APIRouter
from app.service.code_generate_service import generate_code
from app.api.schema.code_generate import CodeGenerateRequest, CodeGenerateResponse

router = APIRouter(prefix="/api/v1")


@router.post(
    "/generate",
    response_model=CodeGenerateResponse,
)
def generate(request: CodeGenerateRequest):
    return generate_code(
        file_names=request.file_names, 
        user_input=request.user_input,
    )