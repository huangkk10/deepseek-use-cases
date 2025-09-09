@echo off
chcp 65001 >nul
echo 🚀 開始清理 DeepSeek 專案重複檔案...
echo.

cd /d "d:\Codes\proj_smi\deepseek_research"
python clean_duplicate_files.py

echo.
echo ✨ 清理完成！
pause
