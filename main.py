import os

ENTRY = 'Act as a senior TypeScript engineer: given [types], [goal], and [edge cases], return one strict-mode function with tests, no any, and a one-line explanation.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
