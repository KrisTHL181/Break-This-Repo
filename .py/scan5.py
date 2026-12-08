
import subprocess

def git(*args):
    return subprocess.run(
        ["git", *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True
    ).stdout

try:
    upstream = git(
        "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{upstream}"
    ).decode().strip()
except subprocess.CalledProcessError:
    print("目前分支沒有設定 upstream，請先檢查 git branch -vv")
    raise SystemExit

print("目前追蹤的遠端分支：", upstream)

def get_paths(ref):
    data = git("ls-tree", "-r", "-z", "--name-only", ref)
    return set(p for p in data.split(b"\0") if p)

head = get_paths("HEAD")
remote = get_paths(upstream)

deleted = set(
    p for p in git("ls-files", "--deleted", "-z").split(b"\0") if p
)

# 目前本地 HEAD 有、但遠端分支沒有的路徑
local_only = (head - remote) & deleted

# 本地與遠端都還有的路徑
both_have = (head & remote) & deleted

print("\n本地 HEAD 有，但遠端分支沒有：", len(local_only))
for p in sorted(local_only):
    print(repr(p.decode("utf-8", errors="replace")))

print("\n本地與遠端都存在，但工作目錄缺失：", len(both_have))
for p in sorted(both_have):
    print(repr(p.decode("utf-8", errors="replace")))
