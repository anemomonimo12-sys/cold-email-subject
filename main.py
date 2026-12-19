import os

ENTRY = (
    "Formula: [Name], [specific leak you spotted] is costing "
    "[company] [$ lost/week]; worth a 2-min fix?\n"
    "Example: Maya, $9 shipping at checkout is costing "
    "Northwind ~$4,200/week; worth a 2-min fix?\n"
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
