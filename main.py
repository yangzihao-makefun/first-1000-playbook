import os

# Sell an outcome creators already want: clips.
# Podcasters sit on hours of uncut recordings.
# The agent finds the moments worth posting.
# A free sample removes the trust barrier; revised.
TEXT = (
    "Find 30 small podcasters or streamers who post full episodes but no short clips. The agent transcribes a recent episode, picks the five funniest or sharpest moments, "
    "cuts vertical clips with captions, and writes titles and hooks for each. Send every creator one finished clip free, then offer the other four plus next week's pack for $200. "
    "They pay half by payment link before you release the files and half on delivery, so cash lands the same day they say yes. Five clients in seven days makes $1,000. "
    "Startup cost: $0 beyond the agent and free editing tools you already have; you handle outreach and taste, the agent handles transcription, cutting and copy."
)


def entry_text(): return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f: f.write(entry_text() + "\n")
    except OSError: pass
    print(entry_text())


if __name__ == "__main__":
    main()
