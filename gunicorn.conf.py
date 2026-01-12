"""
Gunicorn配置文件
用于生产环境部署
"""

# 服务器绑定地址和端口
bind = "0.0.0.0:5000"

# 工作进程数
workers = 4

# 工作模式
worker_class = "sync"

# 工作进程最大处理请求数
max_requests = 1000
max_requests_jitter = 100

# 超时时间
timeout = 30
keepalive = 2

# 日志配置
accesslog = "logs/access.log"
errorlog = "logs/error.log"
loglevel = "info"

# 启用守护进程模式（后台运行）
daemon = False

# 进程PID文件
pidfile = "app.pid"

# 预加载应用
preload_app = True

# 最大并发连接数
worker_connections = 1000