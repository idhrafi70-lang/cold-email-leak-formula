import os

ENTRY = (
    "Formula: [Name], [specific problem] costing [company] ~$[amount]/month?\n"
    "Example: Maya, broken checkout links costing Northwind ~$4,800/month?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
