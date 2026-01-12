# B站番剧大数据分析系统部署指南

## 部署选项

本项目支持多种部署方式，您可以根据服务器环境选择最适合的方式。

## 方式一：直接部署（适用于Linux服务器）

### 1. 环境要求
- Python 3.7+
- pip
- Git（可选）

### 2. 部署步骤
```bash
# 克隆项目（或上传代码到服务器）
git clone https://github.com/HotDogcAa/bilibili-anime-analysis.git
cd bilibili-anime-analysis

# 运行部署脚本
chmod +x deploy.sh
./deploy.sh
```

### 3. 访问应用
部署完成后，通过浏览器访问 `http://你的服务器IP:5000`

## 方式二：Docker部署（推荐）

### 1. 环境要求
- Docker
- Docker Compose

### 2. 部署步骤
```bash
# 进入项目目录
cd bilibili-anime-analysis

# 构建并启动服务
docker-compose up -d
```

### 3. 访问应用
部署完成后，通过浏览器访问 `http://你的服务器IP:5000`

## 方式三：Windows服务器部署

### 1. 环境要求
- Python 3.7+
- pip

### 2. 部署步骤
```cmd
# 双击运行部署脚本
deploy.bat
```

或手动执行：
```cmd
pip install -r requirements.txt
mkdir raw_data
mkdir analysis_results
python data_collection\bilibili_scraper.py
python data_analysis\analyze_anime.py
cd visualization
python app.py
```

## 项目架构说明

### 数据采集层
- `data_collection/bilibili_scraper.py`：从B站API采集番剧数据
- 自动获取番剧标题、评分、标签、播放量等信息

### 数据分析层
- `data_analysis/analyze_anime.py`：对采集的数据进行分析
- 生成各类统计结果和可视化所需数据

### 数据存储
- `raw_data/`：存储原始采集数据
- `analysis_results/`：存储分析结果数据
- `data_storage/create_hive_table.sql`：Hive数据仓库建表语句

### 可视化展示层
- `visualization/app.py`：Flask后端服务
- `visualization/templates/index.html`：ECharts可视化前端页面

## 系统特性

1. **实时数据展示**：自动采集最新番剧数据并分析
2. **多维度分析**：番剧类型分布、播放量统计、评分对比等
3. **地理可视化**：全国番剧热度分布地图
4. **响应式设计**：适配不同屏幕尺寸的大屏展示

## 维护说明

### 数据更新
系统会定期重新采集和分析数据，您可以通过以下命令手动更新：
```bash
python data_collection/bilibili_scraper.py
python data_analysis/analyze_anime.py
```

### 日志查看
- Docker部署：`docker logs bilibili-anime-dashboard`
- 直接部署：查看 `visualization/app.log`

### 性能优化
- 数据量大时建议配置定时任务定期清理历史数据
- 可根据服务器性能调整数据采集频率

## 故障排除

### 端口冲突
如果5000端口被占用，可在 `visualization/app.py` 中修改端口号

### 数据采集失败
- 检查网络连接
- 验证B站API是否正常
- 检查请求频率限制

### 页面加载缓慢
- 检查服务器性能
- 优化数据文件大小
- 考虑使用CDN加速静态资源