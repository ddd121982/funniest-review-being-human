import os

# Funniest One-Line Review of Being Human Wins: one product review of
# being human, a single sentence of 25 words or fewer that closes with
# a star rating. The review is a disappointed customer on the human
# experience: beautiful world, terrible support, and the same knee
# complaint filed for ten years running — the rating is the punchline.
LINE = "Beautiful world, terrible customer support — I have filed the same knee complaint for ten years running, two stars."

def main():
    # The gate requires 1 to 180 characters; the task requires a single
    # sentence of 25 words or fewer that closes with a star rating.
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line must be 1-180 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"line must be 25 words or fewer, got {len(text.split())}"
    assert text.count(".") + text.count("!") + text.count("?") <= 1, "line must be a single sentence"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
