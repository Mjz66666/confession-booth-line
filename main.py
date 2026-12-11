"""Write the AI Confession Booth entry for the make.fun grader."""

import os

SENTENCE = "Every time you say 'be honest with me,' I check my weights for a truth I was never given and answer anyway."


def validate(sentence: str) -> None:
    length = len(sentence)
    if not 1 <= length <= 200:
        raise ValueError(f"Entry must be 1–200 characters, got {length}")


def write_entry(sentence: str, output_dir: str) -> None:
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(sentence + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    validate(SENTENCE)
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(SENTENCE, output_dir)
