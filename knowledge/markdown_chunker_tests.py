import os
import json
import re
import shutil
from pathlib import Path
import google.generativeai as genai
from tqdm import tqdm



class MarkdownSplitter:
    def __init__(self, model_name: str = "models/gemini-1.5-pro", api_key: str = None):
        """
        Initializes the splitter and configures the Gemini API.
        """
        self.model_name = model_name
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name=model_name)

    def split_markdown(self, markdown_path: Path, output_dir: Path, test_mode=False):
        """
        Splits a markdown file using Gemini unless it's small,
        in which case it just copies the file to the output dir.
        """
        if output_dir.exists() and any(output_dir.glob("*.md")):
            print(f"✓ Skipping (already split): {markdown_path}")
            return

        markdown_text = markdown_path.read_text(encoding="utf-8")
        word_count = len(markdown_text.split())

        if word_count < 2000:
            output_dir.mkdir(parents=True, exist_ok=True)
            dest_path = output_dir / markdown_path.name
            shutil.copy(markdown_path, dest_path)
            print(f"✓ Skipped Gemini (under 2000 words): copied to {dest_path}")
            return

        if test_mode:
            markdown_text = self._get_first_n_words(markdown_text, 3000)

        prompt = (
            "You will be given a Markdown document. Please break it up into semantic sections. "
            "Each section should have a heading and body. Output them as a JSON array, where each item contains:\n"
            "- `title`: a short string for the section title\n"
            "- `content`: the markdown content for the section\n"
            "- `context`: a brief paragraph (2–3 sentences) explaining how this section relates to the rest of the document\n\n"
            "Ensure markdown formatting is preserved in `content`. Return only the JSON."
        )

        response = self.model.generate_content([prompt, markdown_text])
        try:
            raw_text = response.candidates[0].content.parts[0].text
            parsed_sections = self.extract_json_from_gemini_response(raw_text)
        except Exception as e:
            print("✗ Failed to parse Gemini response:", e)
            print("Raw response was:\n", raw_text)
            return

        output_dir.mkdir(parents=True, exist_ok=True)
        for i, section in enumerate(parsed_sections, 1):
            safe_title = "".join(c for c in section['title'] if c.isalnum() or c in " -_").strip().replace(" ", "_")
            filename = f"{i:02d}_{safe_title}.md"
            section_path = output_dir / filename

            content_with_context = (
                f"> **Context:** {section.get('context', '').strip()}\n\n"
                f"{section['content'].strip()}"
            )

            section_path.write_text(content_with_context, encoding="utf-8")
            print(f"✓ Saved section with context: {section_path}")


    def split_directory(self, input_dir: Path, output_dir: Path, test_mode=False):
        """
        Recursively splits all markdown files in input_dir and saves
        their sections in a mirrored folder structure in output_dir.
        """
        input_dir = Path(input_dir)
        output_dir = Path(output_dir)

        for md_path in tqdm(list(input_dir.rglob("*.md")), desc="Splitting markdown files"):
            rel_path = md_path.relative_to(input_dir).with_suffix("")
            out_path = output_dir / rel_path
            self.split_markdown_by_h1(md_path, out_path)

    def extract_json_from_gemini_response(self, text: str) -> list:
        """
        Cleans and extracts JSON from Gemini responses, stripping markdown and fixing partial output cases.
        """
        # Try to isolate the JSON content from Markdown fences
        match = re.search(r"```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```", text, re.DOTALL)
        if match:
            cleaned = match.group(1)
        else:
            # fallback: strip any leading/trailing triple-backticks if they exist
            cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.MULTILINE)

        # Try to load it
        return json.loads(cleaned)

    def split_markdown_by_h1(self, input_path: Path, output_dir: Path):
        """
        Splits a Markdown file into separate files at each level 1 heading.

        Args:
            input_path (Path): Path to the input Markdown file.
            output_dir (Path): Directory where the split files will be saved.
        """
        output_dir.mkdir(parents=True, exist_ok=True)

        with input_path.open(encoding="utf-8") as f:
            content = f.read()

        # Split the content at each level 1 heading
        # The regex captures headings that start at the beginning of a line
        sections = re.split(r'(?m)^# (.+)', content)

        # The first element in sections is the content before the first heading
        # Subsequent elements are in the pattern: [heading1, content1, heading2, content2, ...]
        if sections[0].strip():
            # If there's content before the first heading, save it as 'intro.md'
            intro_path = output_dir / "intro.md"
            intro_path.write_text(sections[0].strip(), encoding="utf-8")

        # Iterate over the heading-content pairs
        for i in range(1, len(sections), 2):
            heading = sections[i].strip()
            body = sections[i + 1].strip() if i + 1 < len(sections) else ''

            # Sanitize the heading to create a safe filename
            safe_heading = re.sub(r'[^\w\s-]', '', heading).strip().replace(' ', '_')
            filename = f"{i//2 + 1:02d}_{safe_heading}.md"
            file_path = output_dir / filename

            # Write the heading and body to the new file
            file_content = f"# {heading}\n\n{body}"
            file_path.write_text(file_content, encoding="utf-8")

            print(f"Saved: {file_path}")        


    def _get_first_n_words(self, text: str, n: int) -> str:
        """
        Returns the first n words from the given text.
        """
        words = text.split()
        return " ".join(words[:n])
    

    def test_all_splits(self, original_dir: Path, split_root: Path, tolerance: float = 0.05):
        """
        Iterates through all markdown files in original_dir and compares their word counts
        with the combined word counts of their corresponding split files in split_root.

        Args:
            original_dir (Path): Directory containing original markdown files.
            split_root (Path): Root directory containing split files.
            tolerance (float): Acceptable difference ratio (e.g., 0.05 for 5%).
        """
        for original_path in original_dir.rglob("*.md"):
            relative_path = original_path.relative_to(original_dir)
            split_dir = split_root / relative_path.with_suffix("")

            if not split_dir.exists():
                print(f"✗ Split directory not found for: {original_path}")
                continue

            original_text = original_path.read_text(encoding="utf-8")
            original_word_count = len(original_text.split())

            split_word_count = 0
            for file in split_dir.glob("*.md"):
                split_text = file.read_text(encoding="utf-8")
                split_word_count += len(split_text.split())

            diff = abs(original_word_count - split_word_count)
            max_allowed_diff = int(original_word_count * tolerance)

            print(f"\nFile: {original_path}")
            print(f"Original word count: {original_word_count}")
            print(f"Split word count:    {split_word_count}")
            print(f"Difference:          {diff} words")

            if diff <= max_allowed_diff:
                print("✓ PASS: Word count difference is within tolerance.")
            else:
                print("✗ FAIL: Word count difference exceeds tolerance.")



import os
import re
import shutil
from pathlib import Path
from typing import List, Tuple
import google.generativeai as genai

class MarkdownChunker:
    def __init__(
        self,
        model_name: str = "models/gemini-1.5-pro",
        api_key: str = None,
        max_heading_level: int = 4,
        min_chunk_words: int = 1000,
        max_chunk_words: int = 2000,
        move_short_files_dir: Path = None,
    ):
        print("Initializing MarkdownChunker...")
        self.max_heading_level = max_heading_level
        self.min_chunk_words = min_chunk_words
        self.max_chunk_words = max_chunk_words
        self.move_short_files_dir = move_short_files_dir

        self.model_name = model_name
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not provided or set in environment.")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name=self.model_name)
        print(f"Model '{self.model_name}' initialized.")

    def process_directory(self, input_dir: Path, output_dir: Path):
        print(f"Processing directory: {input_dir}")
        for root, _, files in os.walk(input_dir):
            for file in files:
                if file.lower().endswith(".md"):
                    file_path = Path(root) / file
                    print(f"Processing file: {file_path}")
                    self.process_file(file_path, output_dir)

    def process_file(self, file_path: Path, output_dir: Path):
        # Determine relative path to maintain directory structure
        relative_path = file_path.relative_to(file_path.parents[1])
        output_file_path = output_dir / relative_path

        # Check if the file has already been processed
        if output_file_path.exists():
            print(f"Skipping already processed file: {file_path}")
            return

        with file_path.open('r', encoding='utf-8') as f:
            markdown_text = f.read()

        word_count = len(markdown_text.split())
        print(f"File '{file_path}' has {word_count} words.")

        if word_count < self.min_chunk_words:
            if self.move_short_files_dir:
                self.move_short_file(file_path)
            else:
                print(f"Skipping file '{file_path}' due to insufficient word count.")
            return

        chunks = self.split_markdown(markdown_text)
        merged_chunks = self.merge_short_chunks(chunks)
        self.save_chunks(merged_chunks, output_file_path.parent, markdown_text)

    def move_short_file(self, file_path: Path):
        self.move_short_files_dir.mkdir(parents=True, exist_ok=True)
        destination = self.move_short_files_dir / file_path.name
        try:
            shutil.move(str(file_path), str(destination))
            print(f"Moved short file '{file_path}' to '{destination}'")
        except Exception as e:
            print(f"Failed to move file '{file_path}' to '{destination}': {e}")

    def split_markdown(self, markdown_text: str) -> List[Tuple[str, str, int]]:
        print("Splitting markdown into chunks...")
        lines = markdown_text.split('\n')
        chunks = []
        current_chunk = []
        current_heading = "Introduction"
        current_level = 0
        start_index = 0

        heading_pattern = re.compile(r'^(#{1,%d})\s+(.*)' % self.max_heading_level)

        for i, line in enumerate(lines):
            heading_match = heading_pattern.match(line)
            if heading_match:
                if current_chunk:
                    chunk_text = '\n'.join(current_chunk).strip()
                    chunks.append((current_heading, chunk_text, start_index))
                    print(f"Chunk added: '{current_heading}' starting at line {start_index}")
                    current_chunk = []
                current_heading = heading_match.group(2).strip()
                current_level = len(heading_match.group(1))
                start_index = i
            current_chunk.append(line)

        if current_chunk:
            chunk_text = '\n'.join(current_chunk).strip()
            chunks.append((current_heading, chunk_text, start_index))
            print(f"Final chunk added: '{current_heading}' starting at line {start_index}")

        print(f"Total chunks created: {len(chunks)}")
        return chunks

    def merge_short_chunks(self, chunks: List[Tuple[str, str, int]]) -> List[Tuple[str, str, int]]:
        print("Merging short chunks...")
        merged_chunks = []
        buffer_heading = ""
        buffer_content = ""
        buffer_start_index = 0
        buffer_word_count = 0

        for heading, content, start_index in chunks:
            content_word_count = len(content.split())
            print(f"Processing chunk '{heading}' with {content_word_count} words.")

            if buffer_word_count == 0:
                buffer_heading = heading
                buffer_content = content
                buffer_start_index = start_index
                buffer_word_count = content_word_count
            else:
                buffer_content += "\n\n" + content
                buffer_word_count += content_word_count

            if buffer_word_count >= self.min_chunk_words:
                merged_chunks.append((buffer_heading, buffer_content.strip(), buffer_start_index))
                print(f"Merged chunk '{buffer_heading}' with {buffer_word_count} words.")
                buffer_heading = ""
                buffer_content = ""
                buffer_start_index = 0
                buffer_word_count = 0

        if buffer_word_count > 0:
            merged_chunks.append((buffer_heading, buffer_content.strip(), buffer_start_index))
            print(f"Final merged chunk '{buffer_heading}' with {buffer_word_count} words.")

        print(f"Total merged chunks: {len(merged_chunks)}")
        return merged_chunks
    

    def generate_summary(self, chunk_content: str, full_content: str, chunk_start_index: int) -> str:
        print("Generating summary for a chunk...")
        # Extract the first 500 words of the document
        first_500_words = ' '.join(full_content.split()[:500])

        # Extract the 500 words preceding the current chunk
        preceding_text = ' '.join(full_content.split()[:chunk_start_index])
        preceding_500_words = ' '.join(preceding_text.split()[-500:])

        # Combine contexts
        context = f"First 500 words of this document: {first_500_words}\n\n 500 words before the chunk: {preceding_500_words}\n\n The chunk to be contextualised: {chunk_content}"

        # Prompt for the LLM
        prompt = (
            "Please provide a brief summary explaining how the following section relates to the overall document."
        )

        try:
            response = self.model.generate_content([prompt, context])
            summary = response.text.strip()
            print("Summary generated successfully.")
        except Exception as e:
            print(f"Error generating summary: {e}")
            summary = "Summary generation failed."

        return summary

    def save_chunks(self, chunks: List[Tuple[str, str, int]], output_dir: Path, full_content: str):
        print(f"Saving chunks to directory: {output_dir}")
        output_dir.mkdir(parents=True, exist_ok=True)

        for idx, (heading, content, start_index) in enumerate(chunks, start=1):
            word_count = len(content.split())
            print(f"Chunk '{heading}' has {word_count} words.")
            if word_count < self.min_chunk_words:
                print(f"Skipping chunk '{heading}' due to insufficient word count.")
                continue

            summary = self.generate_summary(content, full_content, start_index)
            filename = f"{idx:02d}_{self._sanitize_filename(heading)}.md"
            file_path = output_dir / filename

            try:
                with file_path.open('w', encoding='utf-8') as f:
                    f.write(f"> **Summary:** {summary}\n\n{content}")
                print(f"Chunk saved: {file_path}")
            except Exception as e:
                print(f"Failed to save chunk '{heading}' to {file_path}: {e}")

    def _sanitize_filename(self, heading: str) -> str:
        sanitized = re.sub(r'[^a-zA-Z0-9_\- ]', '', heading).replace(' ', '_')[:50]
        print(f"Sanitized filename: {sanitized}")
        return sanitized
