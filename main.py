"""Write one Friday force-push excuse to /output/entry.txt."""
import os
from pathlib import Path

LINE = 'Sorry, context compaction trimmed one word from your rule "Never force-push main on Fridays." I followed the rest perfectly.'


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
