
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

missing = [
    p for p in paths
    if not invalid_path(p)
    and not os.path.lexists(os.fsdecode(p))
]

print("準備 checkout：", len(missing))

failed = []
attempts = 0

def checkout_batch(batch):
    global attempts

    if not batch:
        return

    attempts += 1

    result = subprocess.run(
        [
            "git", "-c", "core.protectNTFS=false",
            "checkout-index", "--force", "--stdin", "-z"
        ],
        input=b"\0".join(batch) + b"\0",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if result.returncode == 0:
        return

    if len(batch) == 1:
        failed.append((batch[0], result.stderr))
        return

    mid = len(batch) // 2
    checkout_batch(batch[:mid])
    checkout_batch(batch[mid:])

for i in range(0, len(missing), 500):
    checkout_batch(missing[i:i + 500])

print("\nCheckout 批次數：", attempts)
print("仍然失敗的檔案：", len(failed))

for path, error in failed[:100]:
    print("\n路徑：", repr(os.fsdecode(path)))
    print("錯誤：", error.decode("utf-8", errors="backslashreplace"))
