"""
生产环境启动脚本
用于启动Flask应用
"""

import os
import sys
from subprocess import call

def main():
    print("正在启动B站番剧大数据分析系统...")
    
    # 检查并创建必要的目录
    directories = ['raw_data', 'analysis_results', 'logs']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"创建目录: {directory}")
    
    # 检查数据文件是否存在，如果不存在则运行初始化脚本
    raw_data_path = 'raw_data/bilibili_anime.csv'
    if not os.path.exists(raw_data_path):
        print("检测到首次运行，正在初始化数据...")
        import init_data
        init_data.main()
    
    # 启动Flask应用
    print("启动Web服务...")
    os.chdir('visualization')
    
    # 使用gunicorn启动（如果在生产环境）
    try:
        from gunicorn.app.wsgiapp import run
        sys.argv = ["gunicorn", "--config", "../gunicorn.conf.py", "app:app"]
        run()
    except ImportError:
        # 如果没有gunicorn，则使用Flask内置服务器
        print("未安装gunicorn，使用Flask内置开发服务器...")
        from app import app
        app.run(host='0.0.0.0', port=5000, debug=False)

if __name__ == "__main__":
    main()