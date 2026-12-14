"""Write the locked oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "My mattress came with a 100-night trial, so I gave night 37 "
    "my full commitment until 10 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
