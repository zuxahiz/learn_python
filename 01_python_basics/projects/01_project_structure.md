# Python项目结构最佳实践

本文档介绍如何构建一个标准的Python项目，包括目录结构、配置文件、依赖管理等最佳实践。

## 📁 标准项目结构

### 基础项目结构
```
my_project/
├── README.md                 # 项目说明文档
├── requirements.txt          # 项目依赖
├── setup.py                 # 安装配置
├── pyproject.toml           # 现代Python项目配置
├── .gitignore               # Git忽略文件
├── .env                     # 环境变量（不提交到版本控制）
├── .env.example             # 环境变量模板
├── LICENSE                  # 开源许可证
├── CHANGELOG.md             # 版本更新日志
├── CONTRIBUTING.md          # 贡献指南
├── docs/                    # 文档目录
│   ├── conf.py
│   ├── index.rst
│   └── ...
├── src/                     # 源代码目录
│   └── my_project/
│       ├── __init__.py
│       ├── main.py
│       ├── config.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── user.py
│       ├── services/
│       │   ├── __init__.py
│       │   └── user_service.py
│       ├── utils/
│       │   ├── __init__.py
│       │   └── helpers.py
│       └── cli/
│           ├── __init__.py
│           └── commands.py
├── tests/                   # 测试目录
│   ├── __init__.py
│   ├── conftest.py         # pytest配置
│   ├── unit/
│   │   ├── __init__.py
│   │   └── test_models.py
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_services.py
│   └── fixtures/
│       └── sample_data.json
├── scripts/                 # 脚本目录
│   ├── setup.sh
│   ├── deploy.sh
│   └── migrate.py
├── data/                    # 数据目录
│   ├── raw/
│   ├── processed/
│   └── external/
├── notebooks/               # Jupyter笔记本
│   └── exploration.ipynb
├── docker/                  # Docker相关文件
│   ├── Dockerfile
│   └── docker-compose.yml
└── .github/                 # GitHub工作流
    └── workflows/
        ├── ci.yml
        └── cd.yml
```

## 📋 核心配置文件

### 1. requirements.txt
```txt
# 生产依赖
numpy>=1.21.0
pandas>=1.3.0
requests>=2.25.0
click>=8.0.0

# 开发依赖
pytest>=6.0.0
black>=21.0.0
flake8>=3.9.0
mypy>=0.910
pre-commit>=2.15.0
```

### 2. setup.py
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

# 读取README文件
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# 读取requirements.txt
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="my-project",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="项目简短描述",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/my-project",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.0.0",
            "black>=21.0.0",
            "flake8>=3.9.0",
            "mypy>=0.910",
        ],
        "docs": [
            "sphinx>=4.0.0",
            "sphinx-rtd-theme>=0.5.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "my-project=my_project.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
```

### 3. pyproject.toml (现代配置)
```toml
[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "my-project"
version = "0.1.0"
description = "项目简短描述"
readme = "README.md"
requires-python = ">=3.8"
license = {text = "MIT"}
authors = [
    {name = "Your Name", email = "your.email@example.com"},
]
keywords = ["python", "project", "template"]
classifiers = [
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
]
dependencies = [
    "numpy>=1.21.0",
    "pandas>=1.3.0",
    "requests>=2.25.0",
    "click>=8.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=6.0.0",
    "black>=21.0.0",
    "flake8>=3.9.0",
    "mypy>=0.910",
    "pre-commit>=2.15.0",
]
docs = [
    "sphinx>=4.0.0",
    "sphinx-rtd-theme>=0.5.0",
]

[project.scripts]
my-project = "my_project.cli:main"

[project.urls]
Homepage = "https://github.com/yourusername/my-project"
Documentation = "https://my-project.readthedocs.io/"
Repository = "https://github.com/yourusername/my-project.git"
"Bug Tracker" = "https://github.com/yourusername/my-project/issues"

[tool.black]
line-length = 88
target-version = ['py38']
include = '\.pyi?$'

[tool.mypy]
python_version = "3.8"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-v --tb=short --strict-markers"
markers = [
    "slow: marks tests as slow",
    "integration: marks tests as integration tests",
]

[tool.coverage.run]
source = ["src"]
omit = ["*/tests/*"]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
]
```

### 4. .gitignore
```gitignore
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py,cover
.hypothesis/
.pytest_cache/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3
db.sqlite3-journal

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
target/

# Jupyter Notebook
.ipynb_checkpoints

# IPython
profile_default/
ipython_config.py

# pyenv
.python-version

# pipenv
Pipfile.lock

# PEP 582
__pypackages__/

# Celery stuff
celerybeat-schedule
celerybeat.pid

# SageMath parsed files
*.sage.py

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyproject

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# Pyre type checker
.pyre/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Project specific
data/raw/*
data/processed/*
logs/
*.log
```

## 🔧 开发工具配置

### 1. pre-commit配置 (.pre-commit-config.yaml)
```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-json
      - id: check-merge-conflict
      - id: debug-statements

  - repo: https://github.com/psf/black
    rev: 22.3.0
    hooks:
      - id: black
        language_version: python3

  - repo: https://github.com/pycqa/flake8
    rev: 4.0.1
    hooks:
      - id: flake8
        args: [--max-line-length=88, --extend-ignore=E203]

  - repo: https://github.com/pycqa/isort
    rev: 5.10.1
    hooks:
      - id: isort
        args: [--profile=black]

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v0.961
    hooks:
      - id: mypy
        additional_dependencies: [types-requests]
```

### 2. GitHub Actions CI/CD (.github/workflows/ci.yml)
```yaml
name: CI/CD

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, "3.10"]

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}

    - name: Cache pip packages
      uses: actions/cache@v3
      with:
        path: ~/.cache/pip
        key: ${{ runner.os }}-pip-${{ hashFiles('requirements.txt') }}

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install -e ".[dev]"

    - name: Lint with flake8
      run: |
        flake8 src/ tests/

    - name: Check code formatting with black
      run: |
        black --check src/ tests/

    - name: Type check with mypy
      run: |
        mypy src/

    - name: Test with pytest
      run: |
        pytest tests/ --cov=src/ --cov-report=xml

    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
        flags: unittests
        name: codecov-umbrella
```

### 3. Docker配置
```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 复制requirements文件并安装Python依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制源代码
COPY src/ src/
COPY setup.py .
COPY README.md .

# 安装项目
RUN pip install -e .

# 设置环境变量
ENV PYTHONPATH=/app/src

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["python", "-m", "my_project.main"]
```

## 📚 文档结构

### README.md 模板
```markdown
# My Project

[![CI/CD](https://github.com/yourusername/my-project/workflows/CI/CD/badge.svg)](https://github.com/yourusername/my-project/actions)
[![Coverage](https://codecov.io/gh/yourusername/my-project/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/my-project)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

项目的简短描述。

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/my-project.git
cd my-project

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
pip install -e .
```

### 使用

```python
from my_project import SomeClass

# 使用示例
obj = SomeClass()
result = obj.do_something()
```

## 📖 文档

详细文档请访问：[文档链接](https://my-project.readthedocs.io/)

## 🧪 测试

```bash
# 运行测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=src/

# 运行特定测试
pytest tests/unit/test_models.py
```

## 🛠️ 开发

### 设置开发环境

```bash
# 安装开发依赖
pip install -e ".[dev]"

# 安装pre-commit钩子
pre-commit install

# 运行代码格式化
black src/ tests/

# 运行代码检查
flake8 src/ tests/
mypy src/
```

### 项目结构

```
src/my_project/    # 主要源代码
tests/             # 测试代码
docs/              # 文档
scripts/           # 脚本
```

## 🤝 贡献

欢迎贡献！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- 感谢所有贡献者
- 特别感谢...
```

## 🗂️ 项目类型模板

### 1. Web应用项目
```
web_app/
├── app/
│   ├── __init__.py
│   ├── models/
│   ├── views/
│   ├── templates/
│   ├── static/
│   └── utils/
├── migrations/
├── tests/
├── requirements.txt
└── run.py
```

### 2. CLI工具项目
```
cli_tool/
├── src/
│   └── tool_name/
│       ├── __init__.py
│       ├── cli.py
│       ├── commands/
│       └── utils/
├── tests/
├── setup.py
└── requirements.txt
```

### 3. 数据科学项目
```
data_project/
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
├── notebooks/
├── src/
│   └── data/
│       ├── __init__.py
│       ├── features/
│       ├── models/
│       └── visualization/
├── models/
├── reports/
│   └── figures/
├── requirements.txt
└── Makefile
```

### 4. 库/包项目
```
my_library/
├── src/
│   └── my_library/
│       ├── __init__.py
│       ├── core/
│       ├── utils/
│       └── exceptions.py
├── tests/
├── docs/
├── examples/
├── setup.py
└── README.md
```

## ⚙️ 最佳实践

### 1. 代码质量
- 使用类型注解
- 编写文档字符串
- 遵循PEP 8风格指南
- 使用linter和formatter
- 编写单元测试

### 2. 版本控制
- 使用语义化版本
- 编写清晰的commit消息
- 使用分支策略
- 编写详细的PR描述

### 3. 依赖管理
- 固定依赖版本
- 区分生产和开发依赖
- 定期更新依赖
- 使用虚拟环境

### 4. 安全性
- 不提交敏感信息
- 使用环境变量
- 定期扫描安全漏洞
- 验证输入数据

### 5. 性能优化
- 进行性能分析
- 优化关键路径
- 使用缓存机制
- 监控应用性能

## 🎯 项目检查清单

在发布项目前，请确保：

- [ ] 项目结构清晰合理
- [ ] 所有测试通过
- [ ] 代码覆盖率达标
- [ ] 文档完整准确
- [ ] 依赖版本固定
- [ ] 安全检查通过
- [ ] 性能测试完成
- [ ] CI/CD配置正确
- [ ] 许可证声明清楚
- [ ] README文档完善

遵循这些最佳实践，将帮助你构建高质量、可维护的Python项目！
