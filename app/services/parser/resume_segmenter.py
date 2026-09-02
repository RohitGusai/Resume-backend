import re


class ResumeSegmenter:
    """Segments raw parsed resume text into logical sections."""

    SECTION_PATTERNS = {
        "experience": r"(work\s+experience|professional\s+experience|employment\s+history|work\s+history|experience)",
        "skills": r"(technical\s+skills|skills\s+&\s+technologies|core\s+competencies|skills)",
        "education": r"(education|academic\s+background|qualifications)",
        "projects": r"(projects|key\s+projects|personal\s+projects)",
    }

    @classmethod
    def segment_resume(cls, resume_text: str) -> dict[str, str]:
        if not resume_text:
            return {
                "experience": "",
                "skills": "",
                "education": "",
                "projects": "",
                "summary": "",
            }

        lines = resume_text.splitlines()
        sections = {
            "experience": [],
            "skills": [],
            "education": [],
            "projects": [],
            "summary": [],
        }
        current_section = "summary"

        for line in lines:
            clean_line = line.strip().lower()
            if not clean_line:
                continue

            matched_header = False
            for section_name, pattern in cls.SECTION_PATTERNS.items():
                # Detect header lines (short lines matching section keywords)
                if len(clean_line.split()) <= 4 and re.search(
                    r"^" + pattern + r"[\s:]*$", clean_line
                ):
                    current_section = section_name
                    matched_header = True
                    break

            if not matched_header:
                sections[current_section].append(line)

        return {key: "\n".join(value).strip() for key, value in sections.items()}
