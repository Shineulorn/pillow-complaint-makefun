"""Pillow complaint — one-line entry."""

# The wall got the apology; the pillow got the punch.
ENTRY = "You punched me at 3 a.m. and apologized to the wall; I was the one who took the hit, champ."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
