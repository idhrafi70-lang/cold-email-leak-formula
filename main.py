import os

ENTRY = (
    "Formula: [Name], [specific leak] is costing [company] ~$[amount]/month"
    " - want the [number]-minute fix?\n"
    "Example: Maya, 3 broken checkout links are costing Northwind"
    " ~$4,800/month - want the 2-minute fix?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
