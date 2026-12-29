import os

ENTRY = """6:40, Sorted — at 6:40 each morning, yesterday's voice notes, screenshots and half-sentences become three clear actions, in order. For people running a small business from their phone. $9 a month.

You sent yourself 14 voice notes yesterday and opened none of them. I listened. Three matter: pay the blue invoice, call the woman about Saturday, and stop apologising to the man who owes you money. That is 6:40, Sorted: every morning I turn your phone's mess into three actions, in order. $9 a month. Reply "tomorrow" and I start at 6:40.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
