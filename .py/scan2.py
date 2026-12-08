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

invalid = []
missing_valid = []

for path in paths:
    if invalid_path(path):
        invalid.append(path)
    elif not os.path.lexists(os.fsdecode(path)):
        missing_valid.append(path)

print("總檔案數：", len(paths))
print("Windows 不相容路徑：", len(invalid))
print("合法但尚未建立的檔案：", len(missing_valid))
print("\n--- 合法但缺失的前 30 個檔案 ---")

for p in missing_valid[:30]:
    print(repr(os.fsdecode(p)))

print("\n--- 不相容路徑的前 30 個 ---")

for p in invalid[:30]:
    print(repr(os.fsdecode(p)))
