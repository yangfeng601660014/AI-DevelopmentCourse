@echo off
REM ============================================================
REM AutoGPT 开源版 Windows 安装脚本
REM 布道者
REM ============================================================
setlocal enabledelayedexpansion

set AUTOGPT_REPO=https://github.com/Significant-Gravitas/AutoGPT.git
set AUTOGPT_DIR=AutoGPT
set BRANCH=stable

echo ============================================
echo    AutoGPT 开源版 安装脚本 (Windows)
echo    来源: %AUTOGPT_REPO%
echo ============================================
echo.

echo [1/5] 检查 Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found! Please install Python 3.10+
    exit /b 1
)

echo [2/5] 克隆 AutoGPT...
if exist "%AUTOGPT_DIR%" (
    echo   AutoGPT 目录已存在，更新...
    cd %AUTOGPT_DIR% && git pull origin %BRANCH% && cd ..
) else (
    git clone -b %BRANCH% %AUTOGPT_REPO% %AUTOGPT_DIR%
)

echo [3/5] 创建虚拟环境...
python -m venv %AUTOGPT_DIR%\.venv

echo [4/5] 安装依赖...
cd %AUTOGPT_DIR%
call .venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
cd ..

echo [5/5] 配置环境...
if not exist "%AUTOGPT_DIR%\.env" (
    copy %AUTOGPT_DIR%\.env.template %AUTOGPT_DIR%\.env
    echo.
    echo WARNING: 请编辑 %AUTOGPT_DIR%\.env 填入 OpenAI API Key
)

echo.
echo ✅ AutoGPT 安装完成!
echo    运行命令: python main.py
echo.
pause
