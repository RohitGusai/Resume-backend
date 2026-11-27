from fastapi import APIRouter, HTTPException, UploadFile, status, Form
from app.services.parser.factory_parser import ParserFactory
# from app.services.parser.SimilarityService import SimilarityService
# from app.services.parser.spacy_parser import SpaCySkillExtractor
from app.services.parser.resume_segmenter import ResumeSegmenter
from app.services.parser.checking import analyze_resume_vs_jd
import time

extract_router = APIRouter(prefix="/compare", tags=["compare"])


# async def calculate_composite_score(
#     jd_skills: set,
#     resume_skills: set,
#     jd_text: str,
#     resume_experience_text: str,
#     resume_full_text: str,
# ) -> dict:

#     # 1. Skill Coverage Score (Exact + Normalized Match)
#     matching_skills = jd_skills.intersection(resume_skills)
#     skill_score = (len(matching_skills) / len(jd_skills) * 100) if jd_skills else 0.0

#     # 2. Check if experience section was extracted
#     has_experience = bool(resume_experience_text and resume_experience_text.strip())

#     if has_experience:
#         experience_semantic_score = await SimilarityService.compare(
#             jd_text, resume_experience_text
#         )
#         overall_semantic_score = await SimilarityService.compare(
#             jd_text, resume_full_text
#         )

#         # Standard Weights: 50% Skills, 35% Experience, 15% Overall
#         final_score = (
#             (0.50 * skill_score)
#             + (0.35 * experience_semantic_score)
#             + (0.15 * overall_semantic_score)
#         )
#     else:
#         # Fallback for candidates without formal experience section (e.g., Freshers/Students)
#         overall_semantic_score = await SimilarityService.compare(
#             jd_text, resume_full_text
#         )
#         experience_semantic_score = (
#             overall_semantic_score  # Mirror for response consistency
#         )

#         final_score = (0.70 * skill_score) + (0.30 * overall_semantic_score)

#     return {
#         "final_match_score": round(final_score, 2),
#         "breakdown": {
#             "skill_coverage_score": round(skill_score, 2),
#             "experience_relevance_score": round(experience_semantic_score, 2),
#             "overall_alignment_score": round(overall_semantic_score, 2),
#         },
#     }


@extract_router.post("/compare", status_code=status.HTTP_200_OK)
async def compare(resume: UploadFile, job_description: str = Form(...)):

    start = time.perf_counter()

    print("1. Request received")
    # 1. Parse raw text from uploaded files
    resume_text = await ParserFactory.parse(resume)
    print(
        f"2. PDF parsing completed: "
        f"{time.perf_counter() - start:.2f}s"
    )
    jd_text = job_description
    # print(f"Resume Text: {resume_text}")  # Debug: Print first 100 chars

    clean_resume = (resume_text or "").strip()
    clean_jd = (jd_text or "").strip()

    if not clean_resume or not clean_jd:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="One or both uploaded files are empty or could not be parsed.",
        )

    if not clean_resume:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, 
            detail="Could not extract text from the PDF. The file might be empty or scanned images."
        )
    
    print(f"3. Starting analyze_resume_vs_jd: {time.perf_counter() - start:.2f}s")

    # Process through Gemini LLM Service
    result = await analyze_resume_vs_jd(clean_resume, clean_jd)
    print(f"4. Analysis completed: {time.perf_counter() - start:.2f}s")
    return result

    # 2. Segment the raw resume into structured sections
    # resume_sections = ResumeSegmenter.segment_resume(clean_resume)
    # experience_text = resume_sections["experience"]

    # If experience is empty, check projects as an alternative experience block
    # if not experience_text.strip() and resume_sections["projects"].strip():
    #     experience_text = resume_sections["projects"]

    # 3. Dynamic NLP Skill Extraction (Lowercased sets for clean set math)
    # raw_resume_skills = SpaCySkillExtractor.extract_skills_nlp(clean_resume)
    # raw_jd_skills = SpaCySkillExtractor.extract_skills_nlp(clean_jd)

    # resume_skills = {s.lower() for s in raw_resume_skills}
    # jd_skills = {s.lower() for s in raw_jd_skills}

    # 4. Perform Skill Set Operations
    # matching_skills = resume_skills.intersection(jd_skills)
    # missing_skills = jd_skills - resume_skills

    # 5. Compute Weighted Composite Score
    # score_data = await calculate_composite_score(
    #     jd_skills=jd_skills,
    #     resume_skills=resume_skills,
    #     jd_text=clean_jd,
    #     resume_experience_text=experience_text,
    #     resume_full_text=clean_resume,
    # )

    # 6. Response Payload
    # return {
    #     "match_score": score_data["final_match_score"],
    #     "score_breakdown": score_data["breakdown"],
    #     "skills_summary": {
    #         "total_jd_skills_found": len(jd_skills),
    #         "total_resume_skills_found": len(resume_skills),
    #         "matching_skills": list(matching_skills),
    #         "missing_skills": list(missing_skills),
    #     },
    # }
