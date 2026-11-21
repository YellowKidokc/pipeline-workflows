"""KJV verse finder + lookup. The model never supplies verse text; this file does.
find_refs(text)  -> list of (label, book_index, chapter, v_start, v_end) found by pattern in the text itself
lookup(ref)      -> exact KJV text, or None if the reference doesn't exist
parse_ref(str)   -> turns a reference string ("1 Cor 13:4-7") into the same tuple
Data: data/kjv.json (public domain KJV, 66 books). Portable: path is relative to this file.
"""
import json, re, pathlib
DATA = pathlib.Path(__file__).resolve().parent / "data" / "kjv.json"
_BIBLE = None
NAMES = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings",
 "1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Solomon","Isaiah","Jeremiah",
 "Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah",
 "Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians",
 "Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter",
 "1 John","2 John","3 John","Jude","Revelation"]
EXTRA = {"Gen":0,"Gn":0,"Ex":1,"Exod":1,"Lev":2,"Num":3,"Deut":4,"Dt":4,"Josh":5,"Judg":6,"Sam":8,"Kgs":10,"Chron":12,"Neh":15,
 "Esth":16,"Ps":18,"Psa":18,"Psalm":18,"Prov":19,"Pr":19,"Eccl":20,"Eccles":20,"Song":21,"Song of Songs":21,"Canticles":21,"Isa":22,
 "Is":22,"Jer":23,"Lam":24,"Ezek":25,"Dan":26,"Hos":27,"Obad":30,"Jon":31,"Mic":32,"Nah":33,"Hab":34,"Zeph":35,"Hag":36,"Zech":37,
 "Mal":38,"Matt":39,"Mt":39,"Mk":40,"Lk":41,"Jn":42,"Rom":44,"Cor":45,"Gal":47,"Eph":48,"Phil":49,"Col":50,"Thess":51,"Tim":53,
 "Tit":55,"Philem":56,"Heb":57,"Jas":58,"Pet":59,"Rev":65,"Revelations":65}
NUMBERED = {"Samuel":8,"Sam":8,"Kings":10,"Kgs":10,"Chronicles":12,"Chron":12,"Corinthians":45,"Cor":45,"Thessalonians":51,
 "Thess":51,"Timothy":53,"Tim":53,"Peter":59,"Pet":59,"John":61,"Jn":61}

def _index():
    idx = {}
    for i, n in enumerate(NAMES):
        if n[0].isdigit(): continue
        idx[n.lower()] = i
    for k, v in EXTRA.items():
        if k not in NUMBERED: idx[k.lower()] = v
    return idx
IDX = _index()
_book_alt = sorted(set(list(IDX) + [k.lower() for k in NUMBERED]), key=len, reverse=True)
REF_RE = re.compile(r"\b(?:(?P<num>[123]|I{1,3})\s*)?(?P<book>" + "|".join(re.escape(b) for b in _book_alt) +
                    r")\.?\s+(?P<ch>\d{1,3})\s*:\s*(?P<v1>\d{1,3})(?:\s*[-–]\s*(?P<v2>\d{1,3}))?", re.I)

def bible():
    global _BIBLE
    if _BIBLE is None: _BIBLE = json.loads(DATA.read_text(encoding="utf-8-sig"))
    return _BIBLE

def _resolve(num, book):
    b = book.lower().rstrip(".")
    if num:
        n = {"i": 1, "ii": 2, "iii": 3}.get(num.lower(), None) or int(num)
        for k, base in NUMBERED.items():
            if k.lower() == b:
                start = base if k not in ("John", "Jn") else 61   # 1 John = index 61
                return start + n - 1 if start + n - 1 < 66 and NAMES[start + n - 1].startswith(str(n)) else None
        return None
    return IDX.get(b)

def find_refs(text):
    out, seen = [], set()
    for m in REF_RE.finditer(text):
        bi = _resolve(m.group("num"), m.group("book"))
        if bi is None: continue
        ch, v1 = int(m.group("ch")), int(m.group("v1")); v2 = int(m.group("v2") or v1)
        key = (bi, ch, v1, v2)
        if key in seen: continue
        seen.add(key); out.append((label(key), bi, ch, v1, v2))
    return out

def label(key):
    bi, ch, v1, v2 = key
    return f"{NAMES[bi]} {ch}:{v1}" + (f"-{v2}" if v2 != v1 else "")

def parse_ref(s):
    r = find_refs(s)
    return r[0] if r else None

def lookup(ref):
    _, bi, ch, v1, v2 = ref
    try:
        chap = bible()[bi]["chapters"][ch - 1]
        verses = chap[v1 - 1:v2]
        if not verses or v1 < 1: return None
        return " ".join(re.sub(r"\{[^}]*\}", "", v).strip() for v in verses)   # drop {translator notes}
    except (IndexError, KeyError): return None

if __name__ == "__main__":
    t = "As John 1:1 says, and 1 Cor 13:4-7, Gen 3:1, Rom. 8:28, Psalm 23:1, 2 Tim 3:16, 1 John 4:8."
    for r in find_refs(t): print(r[0], "->", lookup(r))
