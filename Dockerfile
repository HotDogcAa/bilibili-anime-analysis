# 使用官方Python基础镜像
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 复制项目文件到容器中
COPY . /app

# 安装依赖
RUN pip install --no-cache-dir -r requirements.txt

# 暴露端口
EXPOSE 5000

# 创建必要目录
RUN mkdir -p raw_data analysis_results

# 启动命令
CMD ["sh", "-c", "python data_collection/bilibili_scraper.py && python data_analysis/analyze_anime.py && cd visualization && python app.py"]