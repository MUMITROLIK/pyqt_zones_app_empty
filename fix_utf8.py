from pathlib import Path

ROOT = Path(__file__).parent
CANDIDATES = ["cp1251", "cp1252", "latin-1"]

def is_utf8(data: bytes) -> bool:
    try:
        data.decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False

def convert_file(p: Path) -> bool:
    data = p.read_bytes()

    if is_utf8(data):
        return False

    for enc in CANDIDATES:
        try:
            text = data.decode(enc)
            backup = p.with_suffix(p.suffix + ".bak")
            if not backup.exists():
                backup.write_bytes(data)
            p.write_text(text, encoding="utf-8", newline="\n")
            print("[OK] " + str(p) + " (" + enc + " to utf-8)")
            return True
        except UnicodeDecodeError:
            continue

    print("[FAIL] " + str(p) + " (unknown encoding)")
    return False

changed = 0
for p in ROOT.rglob("*.py"):
    if p.name == "fix_utf8.py":
        continue
    if convert_file(p):
        changed += 1

print("")
print("Done. Converted: " + str(changed) + " file(s).")
