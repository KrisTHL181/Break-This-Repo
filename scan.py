import subprocess
import re

result = subprocess.run(
    ["git", "ls-tree", "-r", "--name-only", "-z", "HEAD"],
    stdout=subprocess.PIPE,
    check=True
)

paths = result.stdout.decode("utf-8", errors="surrogateescape").split("\0")

invalid_chars = set('<>:"/\\|?*')
reserved = re.compile(
    r"^(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])$",
    re.IGNORECASE
)

invalid_paths = []

for path in paths:
    if not path:
        continue

    parts = path.split("/")

    for part in parts:
        if (
            any(c in invalid_chars - {"/"} for c in part)
            or part.endswith((" ", "."))
            or reserved.match(part)
        ):
            invalid_paths.append(path)
            break

print(f"共找到 {len(invalid_paths)} 個不相容路徑：")

for path in invalid_paths:
    print(repr(path))
