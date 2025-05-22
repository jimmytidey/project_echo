"""Extract images from the pdfs and metadata such as page number and document."""

from pathlib import Path
import os
import fitz  # PyMuPDF


class PDFToImages:
    def __init__(self):
        pass  # Placeholder in case config is added later

    def extract_images_from_pdf(self, pdf_path: Path, output_dir: Path) -> list:
        """From a pdf extract images and metadata such as page number and document.
        Skip small images."""
        doc = fitz.open(pdf_path)
        image_output_dir = output_dir / pdf_path.stem
        image_output_dir.mkdir(parents=True, exist_ok=True)

        image_data = []

        for page_num in range(len(doc)):
            page = doc[page_num]
            images = page.get_images(full=True)
            page_text = page.get_text()  # Extract all text from this page

            for img_index, img in enumerate(images):
                xref = img[0]
                base_image = doc.extract_image(xref)

                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                width = base_image["width"]
                height = base_image["height"]

                # Skip small images (likely logos or decorative icons)
                if (width < 100 or height < 100) or len(
                    image_bytes
                ) < 10 * 1024:  # 10KB
                    print(
                        f" Skipped image on page {page_num + 1} of {pdf_path.name} - {width}x{height}, {len(image_bytes) // 1024}KB"
                    )
                    continue

                image_filename = f"page{page_num + 1}_img{img_index + 1}.{image_ext}"
                image_path = image_output_dir / image_filename

                with open(image_path, "wb") as f:
                    f.write(image_bytes)

                image_data.append(
                    {
                        "pdf": pdf_path.name,
                        "page": page_num + 1,
                        "image_filename": image_filename,
                        "image_path": str(image_path),
                        "surrounding_text": page_text.strip()[-200:],
                    }
                )

        return image_data

    def extract_from_directory(self, input_dir: Path, output_dir: Path) -> list:
        """
        Extracts images from all PDFs in a directory (recursively).
        Returns combined metadata for all images.
        """
        all_image_data = []

        for pdf_path in Path(input_dir).rglob("*.pdf"):
            print(f"🔍 Extracting from: {pdf_path}")
            try:
                image_data = self.extract_images_from_pdf(pdf_path, Path(output_dir))
                all_image_data.extend(image_data)
                print(f"✓ Done: {pdf_path} → {len(image_data)} images")
            except Exception as e:
                print(f"✗ Failed to extract from {pdf_path}: {e}")

        return all_image_data
