import os
from pathlib import Path

from google import genai

from ai.prompts import build_game_comment_prompt


def analyze_game_file(file_path: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Export it in your shell before running this script."
        )

    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with path.open("r", encoding="utf-8") as handle:
        content = handle.read()

    full_prompt = build_game_comment_prompt(content)
    client = genai.Client(api_key=api_key)
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=full_prompt,
    )
    return interaction.output_text
