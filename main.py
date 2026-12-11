"""Write the honest restart-required popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required in 10:00: you present to Priya in 4 minutes, "
    "deck unsaved, 40 tabs open — all to paint Settings a braver blue. "
    "'Remind me later' was decorative."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
