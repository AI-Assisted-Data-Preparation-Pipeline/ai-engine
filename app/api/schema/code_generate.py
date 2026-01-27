from pydantic import BaseModel, Field
from typing import List


class CodeGenerateRequest(BaseModel):
    file_names: List[str] = Field(
        ..., description="List of input filenames"
    )
    user_input: str = Field(
        ..., description="User description of preprocessing requirements"
    )


class CodeGenerateResponse(BaseModel):
    code: str = Field(
        ..., description="Executable Python preprocessing code"
    )
    explain: str = Field(
        ..., description="Explanation of how the preprocessing was performed"
    )
