setlocal enabledelayedexpansion
cd /d "%~dp0"

rem 一次取得所有子資料夾（含自身？不含，只處理子資料夾）
rem 用 for /d /r 遞迴，並記錄路徑長度以便由深到淺
set "tmp=%temp%\folders_%random%.txt"
if exist "%tmp%" del "%tmp%"

for /d /r %%d in (*) do (
    echo %%~fd>>"%tmp%"
)

rem 按路徑長度由長到短排序（近似由深到淺；同長度再按字串反序）
rem 用 PowerShell 排序最可靠
powershell -NoProfile -Command ^
  "Get-Content '%tmp%' | Sort-Object { $_.Length } -Descending | Set-Content '%tmp%.sorted'"

for /f "usebackq delims=" %%d in ("%tmp%.sorted") do (
    rem 先嘗試直接刪除（不加 /s，只刪空資料夾）
    rd "%%d" 2>nul
    if exist "%%d" (
        rem 刪除失敗：修屬性（含隱藏/系統/唯讀）後重試
        attrib -R -S -A -H "%%d" /S /D >nul 2>nul
        rd "%%d" 2>nul
    )
)

del "%tmp%" "%tmp%.sorted" >nul 2>nul
endlocal