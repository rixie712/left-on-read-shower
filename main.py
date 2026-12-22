"""Left-on-read excuse, first draft after team review.
Concrete scene, absurd consequence: the reply was
composed, felt, and promoted to sent without sending.
"""

import os

LINE = 'Sorry — I read it, composed the perfect reply in my head, felt the relief of having answered, and promoted that feeling to sent.'


def main() -> None:
    assert len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
