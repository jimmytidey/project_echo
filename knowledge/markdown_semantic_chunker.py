"""Chunks markdown files. To allow these to be read into llm."""

import os
import json
import shutil
from openai import OpenAI
from typing import List, Dict


class MarkdownSemanticChunker:
    def __init__(self, api_key: str = None, model: str = "gpt-4-1106-preview"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not provided.")
        self.client = OpenAI(api_key=self.api_key)
        self.model = model

    def send_prompt(self, markdown_text: str) -> Dict[str, List[Dict[str, str]]]:
        prompt = """
        Please analyze the following markdown text and identify semantic breakpoints for chunking the document into sections of approximately 1000 words each. For each breakpoint, provide:
        - "split_string": A string indicating where to split the text.
        - "section_summary": A brief summary explaining how the chunk relates to the overall document. The goal of the summary is to make the chunk more understandable to an LLM without prior context.
        Return the response as a JSON object with a single key "break_points" that maps to a list of these dictionaries.
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
                {"role": "user", "content": "\n\nText to analyze:\n\n" + markdown_text},
            ],
            temperature=1,
            response_format={"type": "json_object"},
        )

        content = response.choices[0].message.content
        try:
            result = json.loads(content)
            if "break_points" not in result:
                raise ValueError("Expected 'break_points' key in the response.")
            return result
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse JSON response: {e}")
        except ValueError as e:
            raise ValueError(f"Invalid response structure: {e}")

    def chunk_markdown(self, markdown_text: str, split_points: List[str]) -> List[str]:
        chunks = []
        remaining_text = markdown_text
        for point in split_points:
            idx = remaining_text.find(point)
            if idx != -1:
                chunk = remaining_text[:idx]
                chunks.append(chunk.strip())
                remaining_text = remaining_text[idx:]
            else:
                break
        if remaining_text:
            chunks.append(remaining_text.strip())
        return chunks

    def process_markdown(self, markdown_text: str) -> List[Dict[str, str]]:
        response_data = self.send_prompt(markdown_text)

        break_points = response_data.get("break_points", [])
        if not break_points:
            return [
                {
                    "chunk": markdown_text.strip(),
                    "summary": "Entire document as a single chunk.",
                }
            ]

        split_strings = [bp["split_string"] for bp in break_points]
        summaries = [bp["section_summary"] for bp in break_points]

        chunks = self.chunk_markdown(markdown_text, split_strings)

        if len(chunks) != len(summaries):
            min_len = min(len(chunks), len(summaries))
            chunks = chunks[:min_len]
            summaries = summaries[:min_len]

        return [
            {"chunk": chunk, "summary": summary}
            for chunk, summary in zip(chunks, summaries)
        ]

    def process_directory(self, input_dir: str, output_dir: str):
        """
        Recursively processes all Markdown files in the input directory and saves the chunked outputs
        in the output directory, preserving the directory structure. Skips files that have already been processed.
        Copies files with fewer than 1,500 words directly without chunking.
        For files that are split into multiple chunks, each chunk is placed into its own folder.
        """
        for root, _, files in os.walk(input_dir):
            for file in files:
                if file.lower().endswith(".md"):
                    input_path = os.path.join(root, file)
                    relative_path = os.path.relpath(input_path, input_dir)
                    output_base = os.path.splitext(
                        os.path.join(output_dir, relative_path)
                    )[0]
                    output_dirname = os.path.dirname(output_base)
                    os.makedirs(output_dirname, exist_ok=True)

                    # Determine output paths
                    output_path = output_base + ".md"
                    chunk_folder = output_base + "_chunks"

                    # Check if the file has already been processed
                    if os.path.exists(output_path) or os.path.isdir(chunk_folder):
                        print(f"Skipping already processed file: {input_path}")
                        continue

                    with open(input_path, "r", encoding="utf-8") as f:
                        markdown_content = f.read()

                    word_count = len(markdown_content.split())
                    if word_count < 1500:
                        # Copy the file directly to the output directory
                        os.makedirs(os.path.dirname(output_path), exist_ok=True)
                        shutil.copyfile(input_path, output_path)
                        print(f"Copied short file without chunking: {input_path}")
                        continue

                    try:
                        results = self.process_markdown(markdown_content)
                        if len(results) > 1:
                            # Create a dedicated folder for the chunks
                            os.makedirs(chunk_folder, exist_ok=True)
                            for idx, result in enumerate(results):
                                chunk_filename = f"chunk_{idx + 1}.md"
                                chunk_path = os.path.join(chunk_folder, chunk_filename)
                                with open(
                                    chunk_path, "w", encoding="utf-8"
                                ) as out_file:
                                    out_file.write(
                                        f"# Summary\n{result['summary']}\n\n"
                                    )
                                    out_file.write(result["chunk"])
                        else:
                            # Save the single chunk directly
                            with open(output_path, "w", encoding="utf-8") as out_file:
                                out_file.write(
                                    f"# Summary\n{results[0]['summary']}\n\n"
                                )
                                out_file.write(results[0]["chunk"])
                    except Exception as e:
                        print(f"Error processing {input_path}: {e}")
