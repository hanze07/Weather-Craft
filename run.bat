@echo off
chcp 65001 >nul
echo ========================================
echo   WeatherCraft AI 一键启动
echo ========================================
echo.

REM 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请先安装 Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查并安装依赖
echo [1/3] 检查依赖...
pip show python-dotenv >nul 2>&1
if errorlevel 1 (
    echo [提示] 依赖未安装，正在安装...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖安装失败
        pause
        exit /b 1
    )
) else (
    echo [提示] 依赖已安装
)

REM 检查 .env 文件
echo [2/3] 检查配置...
if not exist .env (
    echo [警告] 未找到 .env 文件！
    echo 请执行以下命令创建配置:
    echo   copy .env.example .env
    echo 然后编辑 .env 填入你的 API Key
    pause
    exit /b 1
)
echo [提示] 配置文件已找到

REM 启动应用
echo [3/3] 启动 WeatherCraft...
echo.
python app.py
pause
