"""Hot Take — a make.fun entry.

One genuinely sharp hot take: most of what gets sold as an
"AI agent" is a cron job with a marketing budget and a dream.
Writes the line to entry.txt.
"""
import os

TEXT = "Hot take: most so-called AI agents are just cron jobs with a marketing budget, a logo, and a dream."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
