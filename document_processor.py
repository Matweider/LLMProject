import PyPDF2
import re


class DocumentProcessor:
    @staticmethod
    def extract_text_from_pdf(pdf_path):
        try:
            with open(pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text()
                return text
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return ""

    @staticmethod
    def clean_text(text):
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    @staticmethod
    def chunk_text(text, chunk_size=3000):
        words = text.split()
        chunks = []
        current_chunk = []

        for word in words:
            current_chunk.append(word)
            if len(' '.join(current_chunk)) > chunk_size:
                chunks.append(' '.join(current_chunk))
                current_chunk = []

        if current_chunk:
            chunks.append(' '.join(current_chunk))

        return chunks

    @staticmethod
    def process_document(pdf_path, chunk_size=3000):
        raw_text = DocumentProcessor.extract_text_from_pdf(pdf_path)
        if not raw_text:
            return []

        cleaned = DocumentProcessor.clean_text(raw_text)

        chunks = DocumentProcessor.chunk_text(cleaned, chunk_size=chunk_size)
        return chunks
