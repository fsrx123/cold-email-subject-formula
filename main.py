"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [name], saw [flaw] at [company] — [peer] fixed it: [metric] [number]\n"
    "Example: maya, saw checkout asks zip twice at fernway — bolt fixed it: abandonment -18%"
)


def main():
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) < 40
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
