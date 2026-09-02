# services.py
import os
from google import genai
from google.genai import types
from app.models.schemas import AnalysisResponse
from dotenv import load_dotenv

load_dotenv()  

# Ensure GEMINI_API_KEY environment variable is set
GEMINI_API_KEY = os.getenv("Resume_Key")

if not GEMINI_API_KEY:
    raise ValueError("Resume_Key environment variable is missing!")

client = genai.Client(api_key=GEMINI_API_KEY)


def analyze_resume_vs_jd(resume_text: str, jd_text: str) -> AnalysisResponse:
    prompt = f"""
You are an expert Applicant Tracking System (ATS) and Senior Technical Recruiter.
Analyze the candidate's resume against the provided Job Description (JD).

### RESUME TEXT:
{resume_text}

### JOB DESCRIPTION:
{jd_text}

Perform a rigorous evaluation and output the results matching the required JSON schema.
"""

    # We use structured outputs via response_schema
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=AnalysisResponse,
            # temperature=0.2,  # Low temperature for consistent scoring
        ),
    )

    # Convert returned JSON string back into the Pydantic model
    return AnalysisResponse.model_validate_json(response.text)
