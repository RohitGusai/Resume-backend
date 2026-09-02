import fitz  # PyMuPDF


class PDFParser:
    @staticmethod
    async def extract_text(file) -> str:
        """
        Extract all text from a PDF file-like object.
        """

        try:
            pdf_bytes = await file.read()
            pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

            pages = []

            for page in pdf:
                pages.append(page.get_text())

            pdf.close()

            return "\n".join(pages).strip()
        
        except Exception as e:
            raise ValueError(f"Failed to extract text from PDF: {e}")

       