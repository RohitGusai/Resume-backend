# schemas.py
from pydantic import BaseModel, Field
from typing import List


class DeterministicMatch(BaseModel):
    match_score: int = Field(description="Match score from 0 to 100 based on fit")
    matched_skills: List[str] = Field(
        description="Skills present in both resume and JD"
    )
    missing_hard_skills: List[str] = Field(
        description="Required hard skills missing from resume"
    )
    missing_soft_skills: List[str] = Field(
        description="Soft skills mentioned in JD but missing in resume"
    )
    experience_years_required: float = Field(
        description="Years of experience required by JD"
    )
    experience_years_found: float = Field(
        description="Years of experience detected in resume"
    )


class QualitativeAnalysis(BaseModel):
    summary: str = Field(description="2-3 sentence overview of overall candidate fit")
    strengths: List[str] = Field(description="Top 3 candidate strengths relative to JD")
    critical_gaps: List[str] = Field(
        description="Top areas where candidate fails to meet core expectations"
    )


class ActionableFeedback(BaseModel):
    section: str = Field(
        description="Resume section to improve (e.g., Projects, Experience, Skills)"
    )
    issue: str = Field(description="What is currently missing or weak")
    recommendation: str = Field(
        description="Exact actionable advice or bullet point rewrite suggestion"
    )


class AnalysisResponse(BaseModel):
    deterministic_match: DeterministicMatch
    qualitative_analysis: QualitativeAnalysis
    actionable_feedback: List[ActionableFeedback]
