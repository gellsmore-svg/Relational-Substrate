"""Check every block-quoted Scripture passage in the v2 manuscript against a KJV text.

Usage: python3 -I books/v2/tools/check_kjv_quotes.py /path/to/pg10.txt [manuscript files...]
The KJV text is Project Gutenberg eBook #10 (public domain), supplied by the caller and not
bundled. Comparison ignores case, punctuation and apostrophe style. A quote is EXACT if it equals
the cited range, PARTIAL if it is a contiguous part of it, ELIDED if it is split at "..." and every
piece is a contiguous part of the range in order, and MISMATCH otherwise. Anything but EXACT fails:
the book quotes whole verses (revision 2.9.2). Add -v to see PARTIAL and ELIDED quotes.
"""
import re, sys
from pathlib import Path

BOOKS = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Solomon","Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians","Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter","1 John","2 John","3 John","Jude","Revelation"]
ALIAS = {"Psalm": "Psalms", "Song of Songs": "Song of Solomon"}

def index(src):
    lines = Path(src).read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("1:1 In the beginning God created"))
    end = next(i for i, l in enumerate(lines) if "END OF THE PROJECT GUTENBERG" in l)
    parts = re.split(r"(?:(?<=\s)|^)(\d+):(\d+)\s", "\n".join(lines[start:end]))
    idx, book = {}, -1
    for i in range(1, len(parts), 3):
        c, v = int(parts[i]), int(parts[i + 1])
        if c == 1 and v == 1:
            book += 1
        chunks = [ch_ for ch_ in parts[i + 2].strip().split("\n\n")
                  if not re.match(r"\s*(\*\*\*|The (First|Second|Third|Fourth|Fifth)? ?(Book|Gospel|Epistle|Acts|Revelation|Lamentations|Proverbs|Song|Ecclesiastes|Psalms|General|New Testament|Old Testament)|Ecclesiastes|The Song|The Lamentations|The Proverbs|Book of)", ch_)]
        idx[(BOOKS[book], c, v)] = " ".join(" ".join(chunks).split())
    return idx

def norm(t):
    t = t.replace("’", "'").replace("‘", "'").replace("'", "")
    return " ".join(re.sub(r"[^A-Za-z0-9 ]", " ", t).lower().split())

def cited(idx, ref):
    m = re.match(r"(.+?) (\d+):(.+)$", ref.strip())
    if not m:
        return None
    book, ch, rest = ALIAS.get(m.group(1), m.group(1)), int(m.group(2)), m.group(3)
    out = []
    for piece in rest.replace(" ", "").split(","):
        if ":" in piece:  # e.g. 2:1-3 after a comma
            ch, piece = int(piece.split(":")[0]), piece.split(":")[1]
        a, _, b = piece.partition("-")
        for v in range(int(a), int(b or a) + 1):
            if (book, ch, v) not in idx:
                return None
            out.append(idx[(book, ch, v)])
    return " ".join(out)

def elided_ok(raw, target):
    """True if each "..."-separated piece occurs in target, in order."""
    pos = 0
    for piece in (norm(x) for x in raw.split("...")):
        if not piece:
            continue
        at = target.find(piece, pos)
        if at < 0:
            return False
        pos = at + len(piece)
    return True

def main():
    idx = index(sys.argv[1])
    files = [a for a in sys.argv[2:] if a != "-v"] or sorted(str(p) for p in (Path(__file__).resolve().parents[1] / "manuscript").glob("[0-9][0-9]-*.md"))
    stats = {"EXACT": 0, "PARTIAL": 0, "ELIDED": 0, "MISMATCH": 0, "UNPARSED": 0}
    for f in files:
        lines = Path(f).read_text(encoding="utf-8").splitlines()
        buf = []
        for n, line in enumerate(lines, 1):
            q = re.match(r"^> `(.*)`\s*$", line)
            r = re.match(r"^> \*([1-3]?\s?[A-Z][A-Za-z ]+ \d+:[\d,\-: ]+)\*\s*$", line)
            if q:
                buf.append(q.group(1)); continue
            if r and buf:
                ref = r.group(1); text = cited(idx, ref); quote = norm(" ".join(buf))
                if text is None:
                    kind = "UNPARSED"
                elif quote == norm(text):
                    kind = "EXACT"
                elif quote in norm(text):
                    kind = "PARTIAL"
                elif "..." in " ".join(buf) and elided_ok(" ".join(buf), norm(text)):
                    kind = "ELIDED"
                else:
                    kind = "MISMATCH"
                stats[kind] += 1
                if kind in ("MISMATCH", "UNPARSED") or (kind in ("PARTIAL", "ELIDED") and "-v" in sys.argv):
                    print(f"{kind} {Path(f).name}:{n} {ref}\n  ms : {' '.join(buf)[:300]}\n  kjv: {(text or '')[:300]}")
            buf = [] if not q else buf
    print(stats)
    return 1 if any(n for kind, n in stats.items() if kind != "EXACT") else 0

if __name__ == "__main__":
    sys.exit(main())
