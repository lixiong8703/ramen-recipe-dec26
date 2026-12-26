import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from line import LINE


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.endswith("scallion.")
    assert "\t" not in LINE and "  " not in LINE
    assert LINE[0].isupper() and LINE.count(".") == 1
    assert "\r" not in LINE and LINE.isascii()
    assert all(LINE[i + 1] == " " for i, ch in enumerate(LINE[:-1]) if ch == ",")
    for token in ("350ml unsalted chicken stock", "20g miso toasted 60 sec until brick-red",
                  "120g fresh noodles boiled 90 sec", "390-sec egg"):
        assert token in LINE, token
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
