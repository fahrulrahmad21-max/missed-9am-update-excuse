"""Write one excuse for missing a 9 AM call to /output/entry.txt."""

APOLOGY = "Sorry - I joined at 8:59,"
SETBACK = "got forced into an update,"
PUNCHLINE = "and came back just in time to hear 'thanks, everyone.'"

LINE = f"{APOLOGY} {SETBACK} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
