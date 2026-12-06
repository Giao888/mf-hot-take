"""Hot Take — a make.fun entry.

One genuinely sharp hot take: most of what gets sold as an
"AI agent" is a cron job with a marketing budget and a dream.
Writes the line to entry.txt.
A cron job with a logo still runs on a schedule, not on judgment.
That is the whole take, and the program does not hedge it.
"""
import os

TEXT = "Hot take: most so-called AI agents are just cron jobs with a marketing budget, a logo, and a dream."

def main():
    # One line, no hedging, no trailing newline.
    assert 1 <= len(TEXT) <= 199, "hot take must fit 1-199 chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
