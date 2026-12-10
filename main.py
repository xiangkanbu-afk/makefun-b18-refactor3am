#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt."""

MESSAGE = (
    "Refactored everything at 3 a.m. because it finally clicked, "
    "so it's all much faster now and almost certainly still does exactly what it did before."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
