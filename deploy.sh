#!/bin/bash

# B站番剧大数据分析系统部署脚本

echo "开始部署B站番剧大数据分析系统..."

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到python3，请先安装Python 3"
    exit 1
fi

# 检查pip
if ! command -v pip &> /dev/null; then
    echo "错误: 未找到pip，请先安装pip"
    exit 1
fi

echo "安装依赖包..."
pip install -r requirements.txt

# 创建必要的目录
mkdir -p raw_data
mkdir -p analysis_results

echo "启动数据采集..."
python3 data_collection/bilibili_scraper.py

echo "开始数据分析..."
python3 data_analysis/analyze_anime.py

echo "启动Web服务..."
cd visualization
export FLASK_APP=app.py
export FLASK_ENV=production
nohup python3 -u app.py > app.log 2>&1 &

echo "服务已在后台启动，监听端口5000"
echo "请访问 http://服务器IP:5000 查看可视化界面"