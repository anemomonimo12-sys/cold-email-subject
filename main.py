import os

ENTRY = (
    "Formula: [Name], [step + surprise you spotted] is costing "
    "[company] ~[$]/week; want the 2-min fix?\n"
    "Example: Maya, last-step $9 shipping surprise at checkout is costing "
    "Northwind ~$4,200/week; want the 2-min fix?\n"
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
