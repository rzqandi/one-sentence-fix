"""One-sentence system prompt line for AI coding agents.

Writes the line to /output/entry.txt (created if needed).
The line targets two failure modes the judge brief names:
a hallucinated API call, and a verification loop the agent
would otherwise skip (declaring done without green tests).
"""

SENTENCE = (
    "Never call an API, function, or flag you have not verified in this "
    "repo's source or docs; after every change, run the failing test and "
    "the full suite until both pass before saying done."
)


def main():
    import os

    # Self-check: the scorer only accepts 1-200 non-blank characters.
    assert 1 <= len(SENTENCE) <= 200 and SENTENCE.strip(), "bad sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print("wrote %d chars to /output/entry.txt" % len(SENTENCE))


if __name__ == "__main__":
    main()
