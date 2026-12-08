# One Sentence to Grow AgentQuest (make.fun bounty entry).
# Writes the single-sentence entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
import os

# Exact 164-character sentence required by the competition entry.
SENTENCE = "Mint a 'First Check-In' badge that only unlocks after seven consecutive daily check-ins, then let holders gift one spare badge to a friend who has never checked in."


def main() -> None:
    # Resolve output directory and ensure it exists before writing.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write UTF-8 text with a single trailing newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
