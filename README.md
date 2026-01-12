# B站番剧大数据分析系统

基于Python Flask和ECharts的B站番剧数据分析与可视化大屏系统。

## 项目简介

本项目是一个完整的数据分析可视化系统，通过采集B站番剧数据，进行多维度分析，并以大屏形式展示分析结果。

### 主要功能

- **数据采集**：自动从B站API采集番剧数据
- **数据分析**：多维度统计分析
- **数据可视化**：ECharts大屏展示
- **实时监控**：动态展示番剧热度和用户偏好

### 技术栈

- 后端：Python Flask
- 数据处理：Pandas
- 数据采集：Requests
- 前端：HTML/CSS/JavaScript
- 可视化：ECharts
- 部署：Docker

## 项目结构

```
├── analysis_results/     # 分析结果数据
├── data_analysis/        # 数据分析脚本
├── data_collection/      # 数据采集脚本
├── data_storage/         # 数据存储相关
├── raw_data/             # 原始数据
├── visualization/        # 可视化展示
│   ├── app.py           # Flask应用
│   └── templates/       # HTML模板
├── requirements.txt      # 依赖包
├── Dockerfile           # Docker配置
└── deploy.sh            # 部署脚本
```

## 快速开始

### 1. 环境准备

```bash
pip install -r requirements.txt
```

### 2. 数据采集

```bash
python data_collection/bilibili_scraper.py
```

### 3. 数据分析

```bash
python data_analysis/analyze_anime.py
```

### 4. 启动服务

```bash
cd visualization
python app.py
```

访问 `http://localhost:5000` 查看可视化界面

## Docker部署

```bash
docker-compose up -d
```

## 功能特色

1. **多维度分析**：番剧类型分布、播放量统计、评分对比
2. **地理可视化**：全国番剧热度分布地图
3. **实时数据**：自动采集最新番剧数据
4. **响应式设计**：适配不同屏幕尺寸的大屏展示

## 数据来源

数据通过B站公开API采集，包括：
- 番剧标题、评分
- 播放量、追番数
- 番剧标签（风格）
- 用户互动数据（弹幕、硬币等）

## 部署说明

详细部署说明请参考 [DEPLOYMENT.md](DEPLOYMENT.md)

## 文件说明

- `raw_data/bilibili_anime.csv`：原始采集数据
- `analysis_results/`：分析结果数据（各类统计结果）
- `visualization/templates/index.html`：可视化前端页面
- `visualization/app.py`：Flask后端服务

## 注意事项

- 请遵守B站API使用规范
- 项目仅供学习交流使用
- 实际部署时注意API请求频率限制