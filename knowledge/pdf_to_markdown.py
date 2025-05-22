"""Convert pdfs to markdown files for chunking."""

import os
import io
import tempfile
from pathlib import Path
import fitz  # PyMuPDF
import google.generativeai as genai
from tqdm import tqdm


class PDFToMarkdown:
    def __init__(self, model_name: str = "models/gemini-1.5-pro", api_key: str = None):
        """
        Initializes the converter, configures the Gemini API,
        and clears any partial session state if needed.
        """
        self.model_name = model_name
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name=model_name)
        self._cleanup_state()

    def _cleanup_state(self):
        """
        Placeholder cleanup if persistent temp storage is used later.
        Currently, nothing to do for in-memory processing.
        """
        pass  # Can be expanded if using cached files or logs later

    def convert_pdf(self, pdf_path: Path) -> str:
        """
        Converts an entire PDF to Markdown by processing each page in memory.
        Adds page numbers and shows progress.
        """
        doc = fitz.open(pdf_path)
        markdown_pages = []

        for i in tqdm(range(len(doc)), desc=f"Converting {pdf_path.name}", unit="page"):
            page_pdf = self._extract_page_as_pdf_bytes(doc, i)
            page_markdown = self._convert_pdf_bytes_to_markdown(
                page_pdf, page_num=i + 1
            )
            markdown_pages.append(page_markdown)

        return "\n\n".join(markdown_pages)

    def _extract_page_as_pdf_bytes(self, doc: fitz.Document, page_number: int) -> bytes:
        """
        Extracts a single page from a PDF document as bytes in memory.
        """
        single_doc = fitz.open()
        single_doc.insert_pdf(doc, from_page=page_number, to_page=page_number)
        buffer = io.BytesIO()
        single_doc.save(buffer)
        single_doc.close()
        return buffer.getvalue()

    def _convert_pdf_bytes_to_markdown(self, pdf_bytes: bytes, page_num: int) -> str:
        """
        Uploads in-memory PDF bytes by saving to a temporary file,
        then converts it to Markdown and adds a page header.
        """
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(pdf_bytes)
            tmp_file_path = tmp_file.name

        try:
            uploaded_file = genai.upload_file(
                path=tmp_file_path, display_name=f"page_{page_num}.pdf"
            )
            response = self.model.generate_content(
                [
                    uploaded_file,
                    "Please extract the content from this PDF page and format it as Markdown. "
                    "Do not include any other text or formatting. Just the content of the page. "
                    "Do not summarise, please reproduce the full content."
                    "Please do your best to faithfully refelect the structure of the document in the mark down, using heading levels that reflect the structure of the document. (eg. '#heading', '### sub sub heading', etc.)"
                    "In many documents, single digit will be used to represent headings (eg. '1. Title'), and decimals to represent subheadings (eg. '1.1 Subtitle'), and so on.",
                ]
            )
            markdown = f"<pageno> Page {page_num}</pageno>\n\n{response.text.strip()}"
            return markdown
        finally:
            os.remove(tmp_file_path)

    def convert_directory(self, input_dir: Path, output_dir: Path) -> None:
        """
        Recursively converts PDFs in input_dir to markdown files in output_dir.
        Shows progress and preserves directory structure.
        """
        input_dir = Path(input_dir)
        output_dir = Path(output_dir)

        for pdf_path in input_dir.rglob("*.pdf"):
            relative_path = pdf_path.relative_to(input_dir).with_suffix(".md")
            markdown_path = output_dir / relative_path

            if markdown_path.exists():
                print(f"✓ Skipping (already exists): {markdown_path}")
                continue

            markdown_path.parent.mkdir(parents=True, exist_ok=True)

            try:
                markdown_content = self.convert_pdf(pdf_path)
                markdown_path.write_text(markdown_content, encoding="utf-8")
                print(f"✓ Converted: {pdf_path} → {markdown_path}")
            except Exception as e:
                print(f"✗ Failed to convert {pdf_path}: {e}")
