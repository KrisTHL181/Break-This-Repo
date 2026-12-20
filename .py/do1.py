
import subprocess
import re

# 從 Git index 取得所有檔案路徑
result = subprocess.run(
    ["git", "ls-files", "-z"],
    stdout=subprocess.PIPE,
    check=True
)

paths = result.stdout.split(b"\0")
paths = [p for p in paths if p]

# Windows 保留裝置名稱
reserved = re.compile(
    rb"^(CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|COM[1-9]|LPT[1-9])$",
    re.IGNORECASE
)

def invalid_path(path):
    for part in path.split(b"/"):
        # Windows 不允許的字元及控制字元
        if any(c < 32 or c in b'<>:"\\|?*' for c in part):
            return True

        # Windows 不允許檔名以空格或句點結尾
        if part.endswith((b" ", b".")):
            return True

        # 檢查保留裝置名稱，包括帶副檔名的情況
        name = part.rstrip(b" .").split(b".", 1)[0]
        if reserved.match(name):
            return True

    return False

excluded = [p for p in paths if invalid_path(p)]
included = [p for p in paths if not invalid_path(p)]

print(f"總檔案數：{len(paths)}")
print(f"排除檔案數：{len(excluded)}")
print(f"準備 checkout：{len(included)} 個檔案")

print("\n排除的路徑：")
for p in excluded:
    print(repr(p))

# 將合法路徑交給 Git checkout-index
if input("\n確認執行 checkout？(y/N): ").lower() == "y":
    result = subprocess.run(
        ["git", "checkout-index", "--force", "--stdin", "-z"],
        input=b"\0".join(included) + b"\0",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    print("Git exit code:", result.returncode)

    print("\n--- stdout ---")
    print(result.stdout.decode("utf-8", errors="backslashreplace"))

    print("\n--- stderr ---")
    print(result.stderr.decode("utf-8", errors="backslashreplace"))

    if result.returncode == 0:
        print("\nCheckout 完成")
    else:
        print("\nCheckout 仍有錯誤")