
import subprocess

def git(*args, input_data=None):
    return subprocess.run(
        ["git", *args],
        input=input_data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

# 取得工作目錄中被判定為刪除的檔案
deleted = {
    p for p in git("ls-files", "--deleted", "-z").stdout.split(b"\0")
    if p
}

# 取得 HEAD 中存在的檔案
head = {
    p for p in git("ls-tree", "-r", "-z", "--name-only", "HEAD").stdout.split(b"\0")
    if p
}

# 只處理 HEAD 仍然存在、但工作目錄已經缺失的檔案
targets = sorted(deleted & head)

print("準備移除的路徑數量：", len(targets))
for p in targets:
    print(repr(p.decode("utf-8", errors="replace")))

if len(targets) != 6:
    raise RuntimeError("預期應有 6 個檔案，數量不符，已中止操作。")

# 從 index 強制移除
result = git(
    "-c", "core.protectNTFS=false",
    "update-index",
    "--force-remove",
    "-z",
    "--stdin",
    input_data=b"\0".join(targets) + b"\0"
)

print("\nExit code:", result.returncode)
print(result.stderr.decode("utf-8", errors="replace"))

if result.returncode != 0:
    raise RuntimeError("移除 index 項目失敗，請勿繼續提交。")

print("\n完成。")
