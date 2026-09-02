from io import BytesIO
from docx import Document


class DOCXParser:
    @staticmethod
    async def extract_text(file):

        file_bytes = await file.read()

        document = Document(BytesIO(file_bytes))

        return "\n".join(para.text for para in document.paragraphs)
