
import subprocess
import os
import re

result = subprocess.run(
    ["git", "ls-files", "-z"],
    stdout=subprocess.PIPE,
    check=True
)

paths = [p for p in result.stdout.split(b"\0") if p]

reserved = re.compile(
    r"^(CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|COM[1-9¹²³]|LPT[1-9¹²³])$",
    re.IGNORECASE
)

def invalid_path(path):
    path = os.fsdecode(path)

    for part in path.split("/"):
        if any(ord(c) < 32 or c in '<>:"\\|?*' for c in part):
            return True
        if part.endswith((" ", ".")):
            return True

        name = part.rstrip(" .").split(".", 1)[0]
        if reserved.match(name):
            return True

    return False

def too_long(path):
    full = os.path.abspath(os.fsdecode(path))

    # Windows 傳統 MAX_PATH 限制，保留部分餘裕
    return len(full) >= 260

missing = []

for p in paths:
    path = os.fsdecode(p)

    if invalid_path(p) or too_long(p):
        continue

    if not os.path.lexists(path):
        missing.append(p)

print("合法且長度未超限，但仍然缺失：", len(missing))

for p in missing:
    print(repr(os.fsdecode(p)))
