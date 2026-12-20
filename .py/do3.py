
import subprocess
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
    path = path.decode("utf-8", errors="surrogateescape")

    for part in path.split("/"):
        if any(ord(c) < 32 or c in '<>:"\\|?*' for c in part):
            return True
        if part.endswith((" ", ".")):
            return True

        name = part.rstrip(" .").split(".", 1)[0]
        if reserved.match(name):
            return True

    return False

invalid = [p for p in paths if invalid_path(p)]

print("準備從 index 移除：", len(invalid), "個路徑")

for p in invalid:
    print(repr(p))

if input("\n確認移除？(y/N): ").lower() == "y":
    result = subprocess.run(
        ["git", "--literal-pathspecs", "-c", "core.protectNTFS=false","update-index", "--force-remove", "-z","--stdin"],
        input=b"\0".join(invalid) + b"\0",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    print("Exit code:", result.returncode)
    print(result.stderr.decode("utf-8", errors="backslashreplace"))
