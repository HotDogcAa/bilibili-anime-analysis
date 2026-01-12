@echo off
chcp 65001 >nul
echo 开始部署B站番剧大数据分析系统...

REM 检查Python环境
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到python，请先安装Python 3
    pause
    exit /b 1
)

echo 安装依赖包...
pip install -r requirements.txt

echo 创建必要目录...
if not exist "raw_data" mkdir raw_data
if not exist "analysis_results" mkdir analysis_results

echo 启动数据采集...
python data_collection\bilibili_scraper.py

echo 开始数据分析...
python data_analysis\analyze_anime.py

echo 启动Web服务...
cd visualization
start /b python app.py

echo.
echo 服务已启动，监听端口5000
echo 请访问 http://localhost:5000 查看可视化界面
echo.
pause