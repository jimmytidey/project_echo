"""Indexes extracted images from documents. Creates images_index.md that contains filepaths and description of the images."""

import os
import re
from pathlib import Path
import google.generativeai as genai
from PIL import Image


class ImageIndexer:
    def __init__(self, model_name: str = "models/gemini-1.5-pro"):
        self.api_key = os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name=model_name)

    def describe_image(self, image_path: str) -> str:
        """
        Uses Gemini to describe the image.
        """
        try:
            with Image.open(image_path) as img:
                response = self.model.generate_content(
                    contents=[
                        "Summarise this image in 100 words or less in plain text.",
                        img,
                    ],
                )
                return response.text.strip()
        except Exception as e:
            print(f"✗ Failed to describe {image_path}: {e}")
            return "Description not available."

    def _get_already_indexed_images(self, index_path: str) -> set:
        """
        Parses the index file and extracts already-indexed image filenames.
        """
        if not os.path.exists(index_path):
            return set()

        with open(index_path, encoding="utf-8") as file:
            content = file.read()
        return set(re.findall(r"\*\*Image\*\*: .*?\((.*?)\)", content))

    def index_images(self, image_data, output_dir: Path):
        """
        Indexes the images by creating a Markdown file (images_index.md) inside
        the given output directory.
        """
        index_path = output_dir / "images_index.md"

        index_content = []
        for data in image_data:
            description = self.describe_image(data["image_path"])
            if "logo" in description:
                continue
            image_path = Path(data["image_path"]).as_posix()
            entry = f"## [{image_path}]({image_path})\n\n{description}\n"
            # SURROUNDING TEXT{data['surrounding_text']}\n"
            index_content.append(entry)

        with index_path.open("w", encoding="utf-8") as f:
            f.write("\n".join(index_content))

        print(f"✓ Index file created at: {index_path}")
