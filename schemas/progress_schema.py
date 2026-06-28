from pydantic import BaseModel, Field

class ProgressAnalysis(BaseModel):

    strengths: list[str] = Field(
        description="Positive training habits and progress observed"
    )

    weaknesses: list[str] = Field(
        description="Areas where the user is struggling or plateauing"
    )

    recommendations: list[str] = Field(
        description="Actionable recommendations for improvement"
    )

    next_steps: list[str] = Field(
        description="Immediate next steps the user should take"
    )