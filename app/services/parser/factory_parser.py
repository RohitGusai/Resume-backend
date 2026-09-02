from app.services.parser.pdf_parser import PDFParser 
from app.services.parser.doc_parser import DOCXParser
from fastapi import UploadFile
import re


class ParserFactory:
    @staticmethod
    async def parse(file: UploadFile) -> str:
        filename = file.filename.lower()
        if filename.endswith(".pdf"):
            return await PDFParser.extract_text(file)
        if filename.endswith(".docx"):
            return await DOCXParser.extract_text(file)
        raise ValueError(
            "Unsupported file type."
        )

    @staticmethod
    def extract_skills(text, skill_set):
        text = text.lower()

        found = set()

        for skill in skill_set:
            skill_pattern = re.escape(skill.lower())
            # Lookbehind and lookahead to safely handle C++, C#, .NET, Node.js without \b issues
            pattern = r"(?<!\w)" + skill_pattern + r"(?!\w)"

            if re.search(pattern, text):
                found.add(skill)

        return found