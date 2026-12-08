@echo off
cd /d %~dp0

:: 遍歷當前目錄下的所有子資料夾
for /r %%d in (.) do (
    if "%%d" neq "." (
        :: 移動子資料夾中的所有文件到當前目錄
        for %%f in ("%%d\*") do (
            if not "%%f" == "%~dp0" (
                move "%%f" "%~dp0"
            )
        )
    )
)

echo 文件已成功移動到當前目錄。
pause
