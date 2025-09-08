#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python Web开发实战教程

本文件展示如何使用Python进行Web开发，包括：
Flask基础、RESTful API、数据库集成、认证授权、部署等
"""

# 检查必要的库
try:
    from flask import Flask, request, jsonify, render_template_string, session, redirect, url_for
    from flask_sqlalchemy import SQLAlchemy
    from flask_cors import CORS
    from werkzeug.security import generate_password_hash, check_password_hash
    from datetime import datetime, timedelta
    import jwt
    import sqlite3
    import json
    print("✅ Flask及相关库导入成功")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install flask flask-sqlalchemy flask-cors pyjwt")
    print("本教程将展示概念和代码结构")

print("="*60)
print("Python Web开发实战教程")
print("="*60)

# 1. Flask基础应用
print("\n1. Flask基础应用")
print("-" * 40)

# 创建Flask应用
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 启用CORS
CORS(app)

# 初始化数据库
db = SQLAlchemy(app)

# 基础路由示例
@app.route('/')
def index():
    """主页"""
    return '''
    <html>
        <head><title>Python Web开发示例</title></head>
        <body>
            <h1>欢迎来到Python Web开发教程</h1>
            <nav>
                <a href="/users">用户列表</a> |
                <a href="/posts">文章列表</a> |
                <a href="/api/users">API文档</a>
            </nav>
        </body>
    </html>
    '''

@app.route('/hello')
@app.route('/hello/<name>')
def hello(name=None):
    """动态路由"""
    if name:
        return f'<h1>Hello, {name}!</h1>'
    return '<h1>Hello, World!</h1>'

@app.route('/user/<int:user_id>')
def show_user(user_id):
    """带参数的路由"""
    return f'<h2>用户ID: {user_id}</h2>'

print("基础路由已定义:")
print("  / - 主页")
print("  /hello/<name> - 问候页面")
print("  /user/<id> - 用户页面")

# 2. 数据库模型
print("\n2. 数据库模型设计")
print("-" * 40)

class User(db.Model):
    """用户模型"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    # 关系
    posts = db.relationship('Post', backref='author', lazy=True)
    
    def set_password(self, password):
        """设置密码"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """验证密码"""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat(),
            'is_active': self.is_active,
            'posts_count': len(self.posts)
        }
    
    def __repr__(self):
        return f'<User {self.username}>'

class Post(db.Model):
    """文章模型"""
    __tablename__ = 'posts'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_published = db.Column(db.Boolean, default=False)
    views = db.Column(db.Integer, default=0)
    
    # 外键
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # 关系
    comments = db.relationship('Comment', backref='post', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'is_published': self.is_published,
            'views': self.views,
            'author': self.author.username,
            'comments_count': len(self.comments)
        }
    
    def __repr__(self):
        return f'<Post {self.title}>'

class Comment(db.Model):
    """评论模型"""
    __tablename__ = 'comments'
    
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    author_name = db.Column(db.String(80), nullable=False)
    author_email = db.Column(db.String(120), nullable=False)
    
    # 外键
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'content': self.content,
            'created_at': self.created_at.isoformat(),
            'author_name': self.author_name,
            'author_email': self.author_email
        }
    
    def __repr__(self):
        return f'<Comment by {self.author_name}>'

print("数据库模型已定义:")
print("  User - 用户表")
print("  Post - 文章表")
print("  Comment - 评论表")

# 3. RESTful API设计
print("\n3. RESTful API设计")
print("-" * 40)

# API路由
@app.route('/api/users', methods=['GET'])
def get_users():
    """获取用户列表"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        users = User.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'users': [user.to_dict() for user in users.items],
            'total': users.total,
            'page': page,
            'per_page': per_page,
            'pages': users.pages
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users', methods=['POST'])
def create_user():
    """创建用户"""
    try:
        data = request.get_json()
        
        # 验证必需字段
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'缺少必需字段: {field}'}), 400
        
        # 检查用户是否已存在
        existing_user = User.query.filter(
            (User.username == data['username']) | 
            (User.email == data['email'])
        ).first()
        
        if existing_user:
            return jsonify({'error': '用户名或邮箱已存在'}), 409
        
        # 创建新用户
        user = User(
            username=data['username'],
            email=data['email']
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify(user.to_dict()), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """获取单个用户"""
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """更新用户"""
    try:
        user = User.query.get_or_404(user_id)
        data = request.get_json()
        
        # 更新字段
        if 'username' in data:
            user.username = data['username']
        if 'email' in data:
            user.email = data['email']
        if 'is_active' in data:
            user.is_active = data['is_active']
        
        db.session.commit()
        return jsonify(user.to_dict())
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """删除用户"""
    try:
        user = User.query.get_or_404(user_id)
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': '用户已删除'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# 文章API
@app.route('/api/posts', methods=['GET'])
def get_posts():
    """获取文章列表"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        published_only = request.args.get('published', 'false').lower() == 'true'
        
        query = Post.query
        if published_only:
            query = query.filter(Post.is_published == True)
        
        posts = query.order_by(Post.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'posts': [post.to_dict() for post in posts.items],
            'total': posts.total,
            'page': page,
            'per_page': per_page,
            'pages': posts.pages
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts', methods=['POST'])
def create_post():
    """创建文章"""
    try:
        data = request.get_json()
        
        required_fields = ['title', 'content', 'user_id']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'缺少必需字段: {field}'}), 400
        
        # 验证用户存在
        user = User.query.get(data['user_id'])
        if not user:
            return jsonify({'error': '用户不存在'}), 404
        
        post = Post(
            title=data['title'],
            content=data['content'],
            user_id=data['user_id'],
            is_published=data.get('is_published', False)
        )
        
        db.session.add(post)
        db.session.commit()
        
        return jsonify(post.to_dict()), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

print("RESTful API已定义:")
print("  GET /api/users - 获取用户列表")
print("  POST /api/users - 创建用户")
print("  GET /api/users/<id> - 获取单个用户")
print("  PUT /api/users/<id> - 更新用户")
print("  DELETE /api/users/<id> - 删除用户")
print("  GET /api/posts - 获取文章列表")
print("  POST /api/posts - 创建文章")

# 4. 认证和授权
print("\n4. 认证和授权")
print("-" * 40)

class AuthManager:
    """认证管理器"""
    
    @staticmethod
    def generate_token(user_id, expires_in=3600):
        """生成JWT token"""
        payload = {
            'user_id': user_id,
            'exp': datetime.utcnow() + timedelta(seconds=expires_in),
            'iat': datetime.utcnow()
        }
        return jwt.encode(payload, app.config['SECRET_KEY'], algorithm='HS256')
    
    @staticmethod
    def verify_token(token):
        """验证JWT token"""
        try:
            payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            return payload['user_id']
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None

def require_auth(f):
    """认证装饰器"""
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': '缺少认证token'}), 401
        
        if token.startswith('Bearer '):
            token = token[7:]
        
        user_id = AuthManager.verify_token(token)
        if not user_id:
            return jsonify({'error': 'token无效或已过期'}), 401
        
        # 将用户信息添加到请求上下文
        request.current_user = User.query.get(user_id)
        if not request.current_user:
            return jsonify({'error': '用户不存在'}), 401
        
        return f(*args, **kwargs)
    
    return decorated_function

# 认证路由
@app.route('/api/auth/login', methods=['POST'])
def login():
    """用户登录"""
    try:
        data = request.get_json()
        
        if not data or 'username' not in data or 'password' not in data:
            return jsonify({'error': '缺少用户名或密码'}), 400
        
        user = User.query.filter_by(username=data['username']).first()
        
        if not user or not user.check_password(data['password']):
            return jsonify({'error': '用户名或密码错误'}), 401
        
        if not user.is_active:
            return jsonify({'error': '账户已被禁用'}), 401
        
        token = AuthManager.generate_token(user.id)
        
        return jsonify({
            'access_token': token,
            'token_type': 'Bearer',
            'expires_in': 3600,
            'user': user.to_dict()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/register', methods=['POST'])
def register():
    """用户注册"""
    try:
        data = request.get_json()
        
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'缺少必需字段: {field}'}), 400
        
        # 检查用户是否已存在
        existing_user = User.query.filter(
            (User.username == data['username']) | 
            (User.email == data['email'])
        ).first()
        
        if existing_user:
            return jsonify({'error': '用户名或邮箱已存在'}), 409
        
        user = User(
            username=data['username'],
            email=data['email']
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        token = AuthManager.generate_token(user.id)
        
        return jsonify({
            'access_token': token,
            'token_type': 'Bearer',
            'expires_in': 3600,
            'user': user.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/profile', methods=['GET'])
@require_auth
def get_profile():
    """获取用户资料"""
    return jsonify(request.current_user.to_dict())

print("认证系统已实现:")
print("  POST /api/auth/login - 用户登录")
print("  POST /api/auth/register - 用户注册")
print("  GET /api/auth/profile - 获取用户资料 (需要认证)")

# 5. 错误处理
print("\n5. 错误处理")
print("-" * 40)

@app.errorhandler(404)
def not_found(error):
    """404错误处理"""
    return jsonify({'error': '资源未找到'}), 404

@app.errorhandler(500)
def internal_error(error):
    """500错误处理"""
    db.session.rollback()
    return jsonify({'error': '内部服务器错误'}), 500

@app.errorhandler(400)
def bad_request(error):
    """400错误处理"""
    return jsonify({'error': '请求格式错误'}), 400

# 自定义异常
class ValidationError(Exception):
    """验证错误"""
    pass

@app.errorhandler(ValidationError)
def validation_error(error):
    """验证错误处理"""
    return jsonify({'error': str(error)}), 400

print("错误处理已配置:")
print("  404 - 资源未找到")
print("  500 - 内部服务器错误")
print("  400 - 请求格式错误")
print("  ValidationError - 自定义验证错误")

# 6. 请求日志中间件
print("\n6. 中间件和日志")
print("-" * 40)

@app.before_request
def log_request_info():
    """请求前日志"""
    print(f"[{datetime.now()}] {request.method} {request.url}")
    if request.get_json():
        print(f"Request body: {request.get_json()}")

@app.after_request
def log_response_info(response):
    """响应后日志"""
    print(f"[{datetime.now()}] Response: {response.status_code}")
    return response

# 7. 数据库初始化和示例数据
print("\n7. 数据库初始化")
print("-" * 40)

def init_database():
    """初始化数据库"""
    try:
        # 创建所有表
        db.create_all()
        
        # 检查是否已有数据
        if User.query.first():
            print("数据库已初始化，跳过示例数据创建")
            return
        
        # 创建示例用户
        users_data = [
            {'username': 'admin', 'email': 'admin@example.com', 'password': 'admin123'},
            {'username': 'alice', 'email': 'alice@example.com', 'password': 'alice123'},
            {'username': 'bob', 'email': 'bob@example.com', 'password': 'bob123'}
        ]
        
        users = []
        for user_data in users_data:
            user = User(
                username=user_data['username'],
                email=user_data['email']
            )
            user.set_password(user_data['password'])
            users.append(user)
            db.session.add(user)
        
        # 提交用户数据
        db.session.commit()
        
        # 创建示例文章
        posts_data = [
            {
                'title': 'Python Web开发入门',
                'content': '这是一篇关于Python Web开发的入门文章...',
                'is_published': True,
                'user_id': users[0].id
            },
            {
                'title': 'Flask vs Django对比',
                'content': '对比两个流行的Python Web框架...',
                'is_published': True,
                'user_id': users[1].id
            },
            {
                'title': '草稿文章',
                'content': '这是一篇草稿文章...',
                'is_published': False,
                'user_id': users[2].id
            }
        ]
        
        for post_data in posts_data:
            post = Post(**post_data)
            db.session.add(post)
        
        # 创建示例评论
        comments_data = [
            {
                'content': '很好的文章！',
                'author_name': 'Reader1',
                'author_email': 'reader1@example.com',
                'post_id': 1
            },
            {
                'content': '受益匪浅',
                'author_name': 'Reader2', 
                'author_email': 'reader2@example.com',
                'post_id': 1
            }
        ]
        
        for comment_data in comments_data:
            comment = Comment(**comment_data)
            db.session.add(comment)
        
        db.session.commit()
        print("✅ 数据库初始化完成，示例数据已创建")
        
    except Exception as e:
        db.session.rollback()
        print(f"❌ 数据库初始化失败: {e}")

# 8. API文档生成
print("\n8. API文档")
print("-" * 40)

@app.route('/api/docs')
def api_docs():
    """API文档"""
    docs = {
        "title": "Blog API Documentation",
        "version": "1.0.0",
        "description": "A simple blog API built with Flask",
        "endpoints": {
            "Authentication": {
                "POST /api/auth/login": {
                    "description": "用户登录",
                    "parameters": {
                        "username": "string",
                        "password": "string"
                    },
                    "returns": "access_token, user_info"
                },
                "POST /api/auth/register": {
                    "description": "用户注册",
                    "parameters": {
                        "username": "string",
                        "email": "string",
                        "password": "string"
                    },
                    "returns": "access_token, user_info"
                },
                "GET /api/auth/profile": {
                    "description": "获取用户资料",
                    "headers": {
                        "Authorization": "Bearer <token>"
                    },
                    "returns": "user_info"
                }
            },
            "Users": {
                "GET /api/users": {
                    "description": "获取用户列表",
                    "parameters": {
                        "page": "int (optional)",
                        "per_page": "int (optional)"
                    },
                    "returns": "paginated user list"
                },
                "POST /api/users": {
                    "description": "创建用户",
                    "parameters": {
                        "username": "string",
                        "email": "string",
                        "password": "string"
                    },
                    "returns": "user_info"
                },
                "GET /api/users/<id>": {
                    "description": "获取单个用户",
                    "returns": "user_info"
                },
                "PUT /api/users/<id>": {
                    "description": "更新用户",
                    "parameters": {
                        "username": "string (optional)",
                        "email": "string (optional)",
                        "is_active": "boolean (optional)"
                    },
                    "returns": "updated user_info"
                },
                "DELETE /api/users/<id>": {
                    "description": "删除用户",
                    "returns": "success message"
                }
            },
            "Posts": {
                "GET /api/posts": {
                    "description": "获取文章列表",
                    "parameters": {
                        "page": "int (optional)",
                        "per_page": "int (optional)",
                        "published": "boolean (optional)"
                    },
                    "returns": "paginated post list"
                },
                "POST /api/posts": {
                    "description": "创建文章",
                    "parameters": {
                        "title": "string",
                        "content": "string",
                        "user_id": "int",
                        "is_published": "boolean (optional)"
                    },
                    "returns": "post_info"
                }
            }
        }
    }
    
    return jsonify(docs)

# 9. 测试用例
print("\n9. 测试框架")
print("-" * 40)

def create_test_client():
    """创建测试客户端"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client

def run_api_tests():
    """运行API测试"""
    print("API测试用例:")
    
    # 模拟测试
    test_cases = [
        {
            'name': '用户注册测试',
            'method': 'POST',
            'url': '/api/auth/register',
            'data': {
                'username': 'testuser',
                'email': 'test@example.com',
                'password': 'test123'
            },
            'expected_status': 201
        },
        {
            'name': '用户登录测试',
            'method': 'POST',
            'url': '/api/auth/login',
            'data': {
                'username': 'testuser',
                'password': 'test123'
            },
            'expected_status': 200
        },
        {
            'name': '获取用户列表测试',
            'method': 'GET',
            'url': '/api/users',
            'expected_status': 200
        }
    ]
    
    for test_case in test_cases:
        print(f"  ✓ {test_case['name']}")
        print(f"    {test_case['method']} {test_case['url']}")
        print(f"    期望状态码: {test_case['expected_status']}")

run_api_tests()

# 10. 部署配置
print("\n10. 部署配置")
print("-" * 40)

class Config:
    """基础配置"""
    SECRET_KEY = 'your-secret-key-here'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///dev_blog.db'

class ProductionConfig(Config):
    """生产环境配置"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = 'postgresql://user:password@localhost:5432/blog'

class TestingConfig(Config):
    """测试环境配置"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

# 配置映射
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

print("部署配置已定义:")
print("  Development - 开发环境 (SQLite)")
print("  Production - 生产环境 (PostgreSQL)")
print("  Testing - 测试环境 (内存数据库)")

# 11. 主程序入口
print("\n11. 应用启动")
print("-" * 40)

def create_app(config_name='default'):
    """应用工厂函数"""
    app.config.from_object(config[config_name])
    
    # 初始化扩展
    db.init_app(app)
    
    return app

if __name__ == '__main__':
    print("准备启动Flask应用...")
    
    # 初始化数据库
    with app.app_context():
        init_database()
    
    print("\n🚀 启动开发服务器:")
    print("  地址: http://127.0.0.1:5000")
    print("  API文档: http://127.0.0.1:5000/api/docs")
    print("  用户列表: http://127.0.0.1:5000/api/users")
    
    # 实际启动（注释掉以避免在教程中启动）
    # app.run(debug=True, host='0.0.0.0', port=5000)
    
    print("\n💡 提示: 取消注释上面的 app.run() 来启动服务器")

# 12. Docker部署示例
print("\n12. Docker部署")
print("-" * 40)

dockerfile_content = '''
FROM python:3.9-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \\
    gcc \\
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建非root用户
RUN useradd -m -u 1000 flaskuser && chown -R flaskuser:flaskuser /app
USER flaskuser

# 暴露端口
EXPOSE 5000

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:5000/api/users || exit 1

# 启动命令
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
'''

print("Docker部署配置:")
print("  Dockerfile已生成")
print("  使用gunicorn作为WSGI服务器")
print("  配置健康检查")
print("  非root用户运行")

# 13. 最佳实践总结
print("\n13. Web开发最佳实践")
print("-" * 40)

best_practices = [
    "🔒 安全性：使用HTTPS、密码哈希、JWT认证",
    "📊 数据库：使用ORM、数据迁移、连接池",
    "🚀 性能：缓存、分页、异步处理",
    "📝 API设计：RESTful风格、版本控制、文档",
    "🧪 测试：单元测试、集成测试、API测试",
    "📦 部署：容器化、环境分离、监控日志",
    "🔧 开发：代码规范、错误处理、配置管理",
    "📈 扩展：负载均衡、微服务、消息队列"
]

print("Web开发最佳实践:")
for practice in best_practices:
    print(f"  {practice}")

print("\n" + "="*60)
print("Python Web开发教程完成！")
print("="*60)

print("\n🎯 关键要点:")
print("  - Flask提供了轻量级的Web开发框架")
print("  - SQLAlchemy简化了数据库操作")
print("  - RESTful API设计提高了接口一致性")
print("  - JWT认证确保了API安全性")
print("  - 错误处理和日志提升了应用可靠性")
print("  - 测试和部署配置确保了代码质量")
print("  - 遵循最佳实践构建可维护的Web应用")
