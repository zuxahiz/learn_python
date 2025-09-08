# Python项目部署指南 🚀

完整的Python项目部署策略，从开发环境到生产环境的最佳实践。

## 📋 部署概览

### 🎯 部署目标
- **可靠性**: 确保应用稳定运行
- **可扩展性**: 支持用户增长和负载增加
- **可维护性**: 便于更新和故障处理
- **安全性**: 保护应用和数据安全
- **性能**: 优化响应时间和吞吐量

### 🔄 部署流程
```
开发环境 → 测试环境 → 预发布环境 → 生产环境
    ↓         ↓           ↓           ↓
  本地测试   集成测试    用户验收测试   线上监控
```

## 🛠️ 环境准备

### 1. 虚拟环境管理

#### 使用virtualenv
```bash
# 安装virtualenv
pip install virtualenv

# 创建虚拟环境
virtualenv venv
# 或指定Python版本
virtualenv -p python3.9 venv

# 激活环境
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt

# 导出依赖
pip freeze > requirements.txt

# 退出环境
deactivate
```

#### 使用conda
```bash
# 创建环境
conda create -n myproject python=3.9

# 激活环境
conda activate myproject

# 安装依赖
conda install numpy pandas
pip install -r requirements.txt

# 导出环境
conda env export > environment.yml

# 从文件创建环境
conda env create -f environment.yml
```

#### 使用pipenv
```bash
# 安装pipenv
pip install pipenv

# 创建项目和虚拟环境
pipenv install

# 安装依赖
pipenv install requests
pipenv install pytest --dev  # 开发依赖

# 激活shell
pipenv shell

# 运行命令
pipenv run python app.py

# 生成requirements.txt
pipenv requirements > requirements.txt
```

### 2. 依赖管理最佳实践

#### requirements文件结构
```
requirements/
├── base.txt          # 基础依赖
├── development.txt   # 开发依赖
├── testing.txt       # 测试依赖
└── production.txt    # 生产依赖
```

**base.txt**:
```txt
Django==4.2.0
psycopg2-binary==2.9.5
redis==4.5.1
celery==5.2.3
gunicorn==20.1.0
```

**development.txt**:
```txt
-r base.txt
django-debug-toolbar==3.2.4
django-extensions==3.2.1
ipython==8.10.0
```

**production.txt**:
```txt
-r base.txt
newrelic==8.6.0
sentry-sdk==1.15.0
```

## 🏗️ 应用服务器配置

### 1. WSGI服务器选择

#### Gunicorn配置
```python
# gunicorn_config.py
import multiprocessing

# 服务器配置
bind = "0.0.0.0:8000"
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "gevent"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100

# 进程管理
preload_app = True
timeout = 30
keepalive = 5

# 日志配置
accesslog = "/var/log/gunicorn/access.log"
errorlog = "/var/log/gunicorn/error.log"
loglevel = "info"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s"'

# 安全
limit_request_line = 4094
limit_request_fields = 100
limit_request_field_size = 8190
```

启动命令:
```bash
gunicorn -c gunicorn_config.py myapp.wsgi:application
```

#### uWSGI配置
```ini
; uwsgi.ini
[uwsgi]
module = myapp.wsgi:application
master = true
processes = 4
threads = 2
socket = /tmp/uwsgi.sock
chmod-socket = 666
vacuum = true
die-on-term = true
logto = /var/log/uwsgi/app.log
```

### 2. 反向代理配置

#### Nginx配置
```nginx
# /etc/nginx/sites-available/myapp
server {
    listen 80;
    server_name example.com www.example.com;
    
    # 重定向到HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name example.com www.example.com;
    
    # SSL配置
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/private.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    
    # 静态文件
    location /static/ {
        alias /var/www/myapp/static/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    location /media/ {
        alias /var/www/myapp/media/;
        expires 7d;
    }
    
    # 应用程序
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # 超时设置
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
    
    # 健康检查
    location /health/ {
        proxy_pass http://127.0.0.1:8000/health/;
        access_log off;
    }
    
    # 安全头
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
}
```

## 🐳 容器化部署

### 1. Docker基础

#### Dockerfile示例
```dockerfile
# Dockerfile
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 创建非root用户
RUN adduser --disabled-password --gecos '' appuser

# 复制requirements并安装Python依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 设置权限
RUN chown -R appuser:appuser /app
USER appuser

# 健康检查
HEALTH CHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD python manage.py check || exit 1

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["gunicorn", "-c", "gunicorn_config.py", "myapp.wsgi:application"]
```

#### .dockerignore
```
.git
.gitignore
README.md
Dockerfile
.dockerignore
.env
.venv
__pycache__
*.pyc
.pytest_cache
.coverage
htmlcov/
```

#### 构建和运行
```bash
# 构建镜像
docker build -t myapp:latest .

# 运行容器
docker run -d \
  --name myapp \
  -p 8000:8000 \
  -e DATABASE_URL=postgresql://user:pass@db:5432/mydb \
  myapp:latest

# 查看日志
docker logs -f myapp

# 进入容器
docker exec -it myapp bash
```

### 2. Docker Compose

#### docker-compose.yml
```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/myapp
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
    
  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=myapp
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./backups:/backups
    ports:
      - "5432:5432"
    restart: unless-stopped
    
  redis:
    image: redis:6-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped
    
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
      - static_volume:/var/www/static
    depends_on:
      - app
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
  static_volume:
```

#### 管理命令
```bash
# 启动所有服务
docker-compose up -d

# 查看状态
docker-compose ps

# 查看日志
docker-compose logs -f app

# 更新应用
docker-compose build app
docker-compose up -d app

# 清理
docker-compose down -v
```

## ☁️ 云平台部署

### 1. Heroku部署

#### 配置文件

**Procfile**:
```
web: gunicorn myapp.wsgi:application
worker: celery worker -A myapp
scheduler: celery beat -A myapp
```

**runtime.txt**:
```
python-3.9.16
```

**app.json**:
```json
{
  "name": "My Python App",
  "description": "A Python web application",
  "image": "heroku/python",
  "repository": "https://github.com/username/myapp",
  "keywords": ["python", "django"],
  "env": {
    "SECRET_KEY": {
      "description": "Django secret key",
      "generator": "secret"
    },
    "DEBUG": {
      "description": "Enable debug mode",
      "value": "False"
    }
  },
  "addons": [
    "heroku-postgresql:hobby-dev",
    "heroku-redis:hobby-dev"
  ],
  "buildpacks": [
    {
      "url": "heroku/python"
    }
  ]
}
```

#### 部署流程
```bash
# 安装Heroku CLI
# 登录Heroku
heroku login

# 创建应用
heroku create myapp-prod

# 设置环境变量
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set DEBUG=False

# 添加数据库
heroku addons:create heroku-postgresql:hobby-dev

# 部署
git push heroku main

# 运行迁移
heroku run python manage.py migrate

# 查看日志
heroku logs --tail
```

### 2. AWS部署

#### Elastic Beanstalk
```yaml
# .ebextensions/python.config
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: myapp.wsgi:application
  aws:elasticbeanstalk:application:environment:
    DJANGO_SETTINGS_MODULE: myapp.settings.production
    
commands:
  01_migrate:
    command: "source /opt/python/run/venv/bin/activate && python manage.py migrate --noinput"
    leader_only: true
```

#### ECS Fargate
```yaml
# task-definition.json
{
  "family": "myapp",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "256",
  "memory": "512",
  "executionRoleArn": "arn:aws:iam::ACCOUNT:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "web",
      "image": "myapp:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "DATABASE_URL",
          "value": "postgresql://..."
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/myapp",
          "awslogs-region": "us-west-2",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

## 🔄 CI/CD流水线

### 1. GitHub Actions

#### .github/workflows/deploy.yml
```yaml
name: Deploy to Production

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:13
        env:
          POSTGRES_PASSWORD: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
          
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: 3.9
        
    - name: Cache dependencies
      uses: actions/cache@v3
      with:
        path: ~/.cache/pip
        key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
        
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements/testing.txt
        
    - name: Run tests
      run: |
        python -m pytest
        
    - name: Run linting
      run: |
        flake8 .
        black --check .
        
    - name: Security check
      run: |
        bandit -r .
        safety check

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Deploy to production
      run: |
        # 部署脚本
        ./deploy.sh
      env:
        DEPLOY_KEY: ${{ secrets.DEPLOY_KEY }}
```

### 2. 蓝绿部署脚本

#### deploy.sh
```bash
#!/bin/bash
set -e

# 配置
APP_NAME="myapp"
NEW_VERSION=$(date +%Y%m%d-%H%M%S)
BACKUP_DIR="/opt/backups"

echo "🚀 开始部署 $APP_NAME v$NEW_VERSION"

# 1. 备份当前版本
echo "📦 备份当前版本..."
mkdir -p $BACKUP_DIR
tar -czf $BACKUP_DIR/$APP_NAME-$(date +%Y%m%d-%H%M%S).tar.gz /opt/$APP_NAME

# 2. 下载新版本
echo "⬇️ 下载新版本..."
wget -O /tmp/$APP_NAME-$NEW_VERSION.tar.gz "https://releases.example.com/$APP_NAME-$NEW_VERSION.tar.gz"

# 3. 部署新版本
echo "🔄 部署新版本..."
mkdir -p /opt/$APP_NAME-$NEW_VERSION
tar -xzf /tmp/$APP_NAME-$NEW_VERSION.tar.gz -C /opt/$APP_NAME-$NEW_VERSION

# 4. 安装依赖
echo "📥 安装依赖..."
cd /opt/$APP_NAME-$NEW_VERSION
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. 数据库迁移
echo "🗄️ 运行数据库迁移..."
python manage.py migrate

# 6. 收集静态文件
echo "📄 收集静态文件..."
python manage.py collectstatic --noinput

# 7. 健康检查
echo "🏥 健康检查..."
python manage.py check --deploy

# 8. 切换软链接（零停机）
echo "🔀 切换版本..."
rm -f /opt/$APP_NAME-current
ln -s /opt/$APP_NAME-$NEW_VERSION /opt/$APP_NAME-current

# 9. 重启服务
echo "🔄 重启服务..."
sudo systemctl reload nginx
sudo systemctl restart myapp

# 10. 验证部署
echo "✅ 验证部署..."
sleep 10
curl -f http://localhost/health/ || {
    echo "❌ 健康检查失败，回滚..."
    # 回滚逻辑
    exit 1
}

echo "🎉 部署完成！"
```

## 📊 监控和日志

### 1. 应用监控

#### 健康检查端点
```python
# views.py
from django.http import JsonResponse
from django.db import connection
import redis
import logging

logger = logging.getLogger(__name__)

def health_check(request):
    """健康检查端点"""
    status = {"status": "ok", "checks": {}}
    
    # 数据库检查
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        status["checks"]["database"] = "ok"
    except Exception as e:
        status["checks"]["database"] = f"error: {e}"
        status["status"] = "error"
        logger.error(f"Database health check failed: {e}")
    
    # Redis检查
    try:
        r = redis.Redis.from_url(settings.REDIS_URL)
        r.ping()
        status["checks"]["redis"] = "ok"
    except Exception as e:
        status["checks"]["redis"] = f"error: {e}"
        status["status"] = "error"
        logger.error(f"Redis health check failed: {e}")
    
    status_code = 200 if status["status"] == "ok" else 503
    return JsonResponse(status, status=status_code)
```

#### 性能监控
```python
# middleware.py
import time
import logging
from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger('performance')

class PerformanceMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.start_time = time.time()
    
    def process_response(self, request, response):
        if hasattr(request, 'start_time'):
            duration = time.time() - request.start_time
            logger.info(
                f"Request {request.method} {request.path} "
                f"took {duration:.2f}s "
                f"status {response.status_code}"
            )
        return response
```

### 2. 日志配置

#### logging配置
```python
# settings/production.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'json': {
            'format': '{"level": "%(levelname)s", "time": "%(asctime)s", "module": "%(module)s", "message": "%(message)s"}',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': '/var/log/myapp/app.log',
            'maxBytes': 1024*1024*10,  # 10MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
        'error_file': {
            'level': 'ERROR',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': '/var/log/myapp/error.log',
            'maxBytes': 1024*1024*10,
            'backupCount': 5,
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
        'myapp': {
            'handlers': ['file', 'error_file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

## 🔐 安全最佳实践

### 1. 环境变量管理

#### .env文件
```bash
# .env (不要提交到版本控制)
SECRET_KEY=your-very-secret-key-here
DEBUG=False
DATABASE_URL=postgresql://user:pass@localhost:5432/mydb
REDIS_URL=redis://localhost:6379/0
ALLOWED_HOSTS=example.com,www.example.com

# 第三方服务
SENTRY_DSN=https://xxx@sentry.io/xxx
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
```

#### 环境变量加载
```python
# settings/base.py
import os
from pathlib import Path
import environ

# 构建路径
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# 环境变量
env = environ.Env(
    DEBUG=(bool, False),
    ALLOWED_HOSTS=(list, []),
)

# 读取.env文件
environ.Env.read_env(BASE_DIR / '.env')

# 配置
DEBUG = env('DEBUG')
SECRET_KEY = env('SECRET_KEY')
ALLOWED_HOSTS = env('ALLOWED_HOSTS')

# 数据库
DATABASES = {
    'default': env.db()
}

# 缓存
CACHES = {
    'default': env.cache()
}
```

### 2. 密钥管理

#### 使用密钥管理服务
```python
# utils/secrets.py
import boto3
from botocore.exceptions import ClientError
import json
import logging

logger = logging.getLogger(__name__)

class SecretManager:
    def __init__(self, region='us-west-2'):
        self.client = boto3.client('secretsmanager', region_name=region)
    
    def get_secret(self, secret_name):
        """从AWS Secrets Manager获取密钥"""
        try:
            response = self.client.get_secret_value(SecretId=secret_name)
            return json.loads(response['SecretString'])
        except ClientError as e:
            logger.error(f"Failed to retrieve secret {secret_name}: {e}")
            raise
    
    def get_database_config(self, secret_name='prod/myapp/database'):
        """获取数据库配置"""
        secret = self.get_secret(secret_name)
        return {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': secret['dbname'],
            'USER': secret['username'], 
            'PASSWORD': secret['password'],
            'HOST': secret['host'],
            'PORT': secret['port'],
        }
```

## 📈 性能优化

### 1. 缓存策略
```python
# settings/production.py
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': env('REDIS_URL'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        },
        'KEY_PREFIX': 'myapp',
        'TIMEOUT': 300,
    }
}

# 会话存储
SESSION_ENGINE = 'django.contrib.sessions.backends.cache'
SESSION_CACHE_ALIAS = 'default'
```

### 2. 数据库优化
```python
# settings/production.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': env('DB_NAME'),
        'USER': env('DB_USER'),
        'PASSWORD': env('DB_PASSWORD'),
        'HOST': env('DB_HOST'),
        'PORT': env('DB_PORT'),
        'OPTIONS': {
            'MAX_CONNS': 20,
            'OPTIONS': {
                'MAX_CONNS': 20,
            }
        },
        'CONN_MAX_AGE': 60,
    }
}
```

## 🚨 故障处理

### 1. 回滚策略
```bash
#!/bin/bash
# rollback.sh
echo "🔄 开始回滚..."

# 获取上一个版本
PREVIOUS_VERSION=$(ls -t /opt/backups/ | head -1)

if [ -z "$PREVIOUS_VERSION" ]; then
    echo "❌ 没有找到备份版本"
    exit 1
fi

echo "📦 回滚到版本: $PREVIOUS_VERSION"

# 停止当前服务
sudo systemctl stop myapp

# 恢复备份
tar -xzf /opt/backups/$PREVIOUS_VERSION -C /opt/

# 切换软链接
rm -f /opt/myapp-current
ln -s /opt/myapp-backup /opt/myapp-current

# 重启服务
sudo systemctl start myapp
sudo systemctl reload nginx

# 验证
sleep 5
curl -f http://localhost/health/ && echo "✅ 回滚成功" || echo "❌ 回滚失败"
```

### 2. 故障监控
```python
# monitoring/alerts.py
import requests
import logging
from django.core.management.base import BaseCommand

logger = logging.getLogger(__name__)

class AlertManager:
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url
    
    def send_alert(self, message, severity='warning'):
        """发送告警消息"""
        payload = {
            'text': f"🚨 [{severity.upper()}] {message}",
            'username': 'myapp-monitor'
        }
        
        try:
            response = requests.post(self.webhook_url, json=payload, timeout=10)
            response.raise_for_status()
            logger.info(f"Alert sent: {message}")
        except Exception as e:
            logger.error(f"Failed to send alert: {e}")
```

## 📋 部署检查清单

### 部署前检查 ✅
- [ ] 代码审查通过
- [ ] 所有测试通过 
- [ ] 安全扫描通过
- [ ] 性能测试通过
- [ ] 备份已创建
- [ ] 数据库迁移脚本准备
- [ ] 环境变量配置正确
- [ ] SSL证书有效
- [ ] 监控告警配置
- [ ] 回滚计划准备

### 部署后验证 ✅
- [ ] 健康检查通过
- [ ] 关键功能测试
- [ ] 性能指标正常
- [ ] 错误日志检查
- [ ] 监控数据正常
- [ ] 用户访问正常
- [ ] 数据完整性检查
- [ ] 第三方服务连接
- [ ] 缓存系统工作
- [ ] 定时任务运行

## 🎯 总结

Python项目部署是一个系统性工程，需要考虑：

### 核心要点
1. **环境一致性**: 开发、测试、生产环境保持一致
2. **自动化部署**: 减少人工错误，提高部署效率
3. **监控告警**: 及时发现和处理问题
4. **安全防护**: 保护应用和数据安全
5. **性能优化**: 确保应用高效运行
6. **故障恢复**: 快速回滚和问题修复

### 最佳实践
- 使用基础设施即代码（IaC）
- 实施蓝绿部署或滚动更新
- 建立完善的监控体系
- 定期进行安全审计
- 持续优化部署流程

记住：**好的部署不仅是上线，更是长期稳定运行的保障！** 🚀
