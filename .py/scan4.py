
import subprocess

def git(*args):
    return subprocess.run(
        ["git", *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True
    ).stdout

# index 中存在、但工作目錄不存在的路徑
deleted = set(git("ls-files", "--deleted", "-z").split(b"\0"))
deleted.discard(b"")

# 本地 HEAD 提交中實際存在的路徑
head = set(git("ls-tree", "-r", "-z", "--name-only", "HEAD").split(b"\0"))
head.discard(b"")

# HEAD 仍有記錄：這些是真正尚未解決的刪除
real_deletions = deleted & head

# HEAD 已經沒有記錄：這些才是值得檢查的 index 殘留
stale = deleted - head

print("工作目錄缺失的 tracked files：", len(deleted))
print("HEAD 仍然存在的路徑：", len(real_deletions))
print("HEAD 已不存在的路徑：", len(stale))

print("\n--- HEAD 仍存在的路徑 ---")
for p in sorted(real_deletions):
    print(repr(p.decode("utf-8", errors="replace")))

print("\n--- HEAD 已不存在的路徑 ---")
for p in sorted(stale):
    print(repr(p.decode("utf-8", errors="replace")))
