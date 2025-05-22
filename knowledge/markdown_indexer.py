"""Indexes chunks. Creates index.md that contains filepaths and summaries of the chunks."""

import os
from pathlib import Path
import google.generativeai as genai
from tqdm import tqdm
import re


class MarkdownIndexer:
    def __init__(self, api_key: str = None, model_name: str = "models/gemini-1.5-pro"):
        """
        Initializes the indexer with a Gemini model.
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name=model_name)

    def generate_summary(self, markdown_text: str, filename: str = "") -> str:
        """
        Generates a ~100-word summary of the provided markdown content.
        """
        prompt = (
            f"Summarise the following Markdown document in around 50 words. "
            f"Be factual and neutral, and highlight key topics covered. List keywords as 'tags' at the end of the summary.\n\n{markdown_text}"
        )
        response = self.model.generate_content(prompt)
        return response.text.strip()

    def _get_already_indexed_paths(self, index_path: Path) -> set:
        """
        Parses the existing index file and extracts already-indexed relative paths.
        """
        if not index_path.exists():
            return set()

        index_content = index_path.read_text(encoding="utf-8")
        # Match lines like: ## [some/path/file.md](some/path/file.md)
        matches = re.findall(r"\[([^\]]+\.md)\]\([^)]+\)", index_content)
        return set(matches)

    def index_markdown_folder(self, folder: Path, output_file: Path = None):
        """
        Indexes only markdown files not already summarized in index.md.
        """
        folder = Path(folder)
        output_path = output_file or (folder / "index.md")
        already_indexed = self._get_already_indexed_paths(output_path)

        markdown_files = sorted(folder.rglob("*.md"))
        new_entries = []

        for md_file in tqdm(markdown_files, desc="Indexing new markdown files"):
            relative_path = md_file.relative_to(folder).as_posix()

            if md_file == output_path or relative_path in already_indexed:
                continue  # Skip index file and already summarized files

            try:
                content = md_file.read_text(encoding="utf-8")
                summary = self.generate_summary(content, filename=md_file.name)
                entry = f"## [{relative_path}]({relative_path})\n\n{summary}\n"
                new_entries.append(entry)
            except Exception as e:
                print(f"✗ Failed to index {md_file}: {e}")

        if new_entries:
            with output_path.open("a", encoding="utf-8") as f:
                f.write("\n".join(new_entries))
            print(f"✓ Appended {len(new_entries)} new summaries to {output_path}")
        else:
            print("✓ No new files to index.")
