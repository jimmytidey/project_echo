import os
import json
from openai import OpenAI
from typing import List, Dict

class MarkdownSemanticChunker:
    def __init__(self, api_key: str = None, model: str = "gpt-4.1"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not provided.")
        self.client = OpenAI(api_key=self.api_key)
        self.model = model

    def send_prompt(self, markdown_text: str) -> List[Dict[str, str]]:
        prompt = (
            "Please read the following file and return a list of strings that indicate break points "
            "for semantically chunking the file into approximately 1000 word sections. Feel free to make "
            "them significantly longer or shorter in order to keep each chunk focused on a single topic. "
            "Please pay special attention to markdown headings.\n\n"
            "Please return the break points as strings that are suitable for use in a Python split() call - ie. exactly as they apepar in the text - a plain string, not a markdown code snippet.\n\n"
            "Please also summarise how each chunk relates to the context of the overall document.\n\n"
            "Provide the response as a JSON array that can be evaluated directly into Python, ie. with no further text or commentary beyond a json object."
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
                {"role": "user", "content": markdown_text}
            ],
            temperature=1,
        )

        content = response.choices[0].message.content
        print(f"Raw AI Response Content:\n---\n{content}\n---") # DEBUG PRINT
        clean_content = content.strip().strip('```json').strip('```').strip()
        print(f"Cleaned Content for JSON Parsing:\n---\n{clean_content}\n---") # DEBUG PRINT
        try:
            result = json.loads(clean_content)
            print(f"Parsed JSON Result:\n---\n{result}\n---") # DEBUG PRINT
            print(f"Type of Parsed Result: {type(result)}") # DEBUG PRINT
            # Add validation here before returning
            if not isinstance(result, list):
                raise ValueError(f"Expected a list from JSON, but got {type(result)}")
            for i, item in enumerate(result):
                if not isinstance(item, dict):
                    raise ValueError(f"Expected item at index {i} to be a dict, but got {type(item)}")
                if 'split_on' not in item or 'summary' not in item:
                    raise ValueError(f"Expected item at index {i} to have 'split_on' and 'summary' keys. Got: {item.keys()}")
            return result
        except json.JSONDecodeError as e:
            # Also print the content that failed to parse
            print(f"Content that failed JSON parsing:\n---\n{clean_content}\n---")
            raise ValueError(f"Failed to parse JSON response: {e}")
        except ValueError as e: # Catch the new validation errors
            print(f"JSON structure validation failed: {e}")
            print(f"Problematic JSON Data:\n---\n{result if 'result' in locals() else clean_content}\n---")
            # Decide how to handle this - maybe return an empty list?
            # Option 1: Re-raise the error
            raise
            # Option 2: Return an empty list to indicate failure to chunk
            # return []
            # Option 3: Return the whole text as one chunk (modify calling function)
            # return [{"split_on": None, "summary": "Could not process AI response."}] # Requires handling in process_markdown

    def chunk_markdown(self, markdown_text: str, split_points: List[str]) -> List[str]:
        """
        Splits the markdown text into chunks based on the provided split points.
        Each split point is a string that indicates where to split the text.
        """
        chunks = []
        remaining_text = markdown_text
        for point in split_points:
            idx = remaining_text.find(point)
            if idx != -1:
                chunk = remaining_text[:idx]
                chunks.append(chunk.strip())
                remaining_text = remaining_text[idx:]
            else:
                # If the split point is not found, append the remaining text and break
                break
        if remaining_text:
            chunks.append(remaining_text.strip())
        return chunks

    def process_markdown(self, markdown_text: str) -> List[Dict[str, str]]:
        """
        Processes the markdown text by sending it to ChatGPT to get split points and summaries,
        then returns a list of dictionaries containing each chunk and its summary.
        """
        response_data = self.send_prompt(markdown_text)

        # Check if the response is valid and non-empty
        if not response_data: # Handles empty list or other falsy values if send_prompt returns them on error
            print("Warning: No valid split points received. Treating entire document as one chunk.")
            # Option: Return the whole doc as one chunk
            return [{"chunk": markdown_text.strip(), "summary": "Document processed as a single chunk (no split points provided)."}]
            # Option: Return empty list if no chunks should be generated
            # return []

        # If response_data is valid, proceed as before
        try:
            split_points = [item['split_on'] for item in response_data]
            summaries = [item['summary'] for item in response_data]
        except (TypeError, KeyError) as e:
            # This catch block is a safety net if validation in send_prompt is bypassed or fails
            print(f"Error processing response structure: {e}. Response data was: {response_data}")
            # Handle error - maybe return single chunk as above?
            return [{"chunk": markdown_text.strip(), "summary": f"Error processing AI response: {e}"}]


        print(f"Split points: {split_points}")
        chunks = self.chunk_markdown(markdown_text, split_points)

        # Ensure we have the same number of chunks and summaries
        if len(chunks) != len(summaries):
            print(f"Warning: Mismatch between number of chunks ({len(chunks)}) and summaries ({len(summaries)}). Using available summaries.")
            # Adjust summaries length or handle appropriately
            min_len = min(len(chunks), len(summaries))
            chunks = chunks[:min_len]
            summaries = summaries[:min_len]
            if not chunks: # If min_len was 0
                return [{"chunk": markdown_text.strip(), "summary": "Processing resulted in zero valid chunks/summaries."}]


        return [{"chunk": chunk, "summary": summary} for chunk, summary in zip(chunks, summaries)]

    def process_directory(self, input_dir: str, output_dir: str):
        """
        Recursively processes all Markdown files in the input directory and saves the chunked outputs
        in the output directory, preserving the directory structure. Skips files that have already been processed.
        """
        for root, _, files in os.walk(input_dir):
            for file in files:
                if file.lower().endswith(".md"):
                    input_path = os.path.join(root, file)
                    relative_path = os.path.relpath(input_path, input_dir)
                    output_base = os.path.splitext(os.path.join(output_dir, relative_path))[0]
                    output_dirname = os.path.dirname(output_base)
                    os.makedirs(output_dirname, exist_ok=True)

                    # Check if any chunked files already exist for this input file
                    existing_chunks = [f for f in os.listdir(output_dirname)
                                       if f.startswith(os.path.basename(output_base) + "_chunk_") and f.endswith(".md")]
                    if existing_chunks:
                        print(f"Skipping already processed file: {input_path}")
                        continue

                    with open(input_path, "r", encoding="utf-8") as f:
                        markdown_content = f.read()

                    try:
                        results = self.process_markdown(markdown_content)
                        for idx, result in enumerate(results):
                            chunk_filename = f"{output_base}_chunk_{idx + 1}.md"
                            with open(chunk_filename, "w", encoding="utf-8") as out_file:
                                out_file.write(f"# Summary\n{result['summary']}\n\n")
                                out_file.write(result['chunk'])
                    except Exception as e:
                        print(f"Error processing {input_path}: {e}")
