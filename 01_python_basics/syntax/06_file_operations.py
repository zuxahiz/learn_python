#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 文件操作

本文件介绍Python中的文件读写操作、文件路径处理、
JSON处理、CSV操作等文件相关的功能
"""

import os
import json
import csv
from pathlib import Path

print("="*50)
print("Python3 文件操作教程")
print("="*50)

# 1. 基本文件读写
print("\n1. 基本文件读写")
print("-" * 30)

# 创建示例文件
sample_content = """这是一个示例文件
包含多行文本
用于演示文件操作
Python文件处理很简单"""

# 写入文件
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write(sample_content)

print("已创建示例文件 sample.txt")

# 读取整个文件
with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(f"文件内容:\n{content}")

# 按行读取
print("\n按行读取:")
with open("sample.txt", "r", encoding="utf-8") as file:
    for line_num, line in enumerate(file, 1):
        print(f"第{line_num}行: {line.strip()}")

# 读取所有行到列表
with open("sample.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    print(f"\n所有行列表: {[line.strip() for line in lines]}")

# 2. 文件模式详解
print("\n2. 文件模式详解")
print("-" * 30)

file_modes = {
    "r": "只读模式（默认）",
    "w": "写入模式（覆盖原文件）",
    "a": "追加模式",
    "x": "独占创建模式",
    "b": "二进制模式",
    "t": "文本模式（默认）",
    "+": "读写模式"
}

print("文件模式说明:")
for mode, description in file_modes.items():
    print(f"  {mode}: {description}")

# 追加模式示例
with open("sample.txt", "a", encoding="utf-8") as file:
    file.write("\n这是追加的内容")

print("\n追加内容后的文件:")
with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.read())

# 3. 异常处理和文件操作
print("\n3. 异常处理和文件操作")
print("-" * 30)

def safe_file_read(filename):
    """安全的文件读取函数"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"错误: 文件 '{filename}' 不存在")
        return None
    except PermissionError:
        print(f"错误: 没有权限访问文件 '{filename}'")
        return None
    except UnicodeDecodeError:
        print(f"错误: 文件 '{filename}' 编码格式不正确")
        return None
    except Exception as e:
        print(f"读取文件时发生未知错误: {e}")
        return None

# 测试安全读取
content = safe_file_read("sample.txt")
if content:
    print("文件读取成功")

content = safe_file_read("不存在的文件.txt")

# 4. 路径操作
print("\n4. 路径操作")
print("-" * 30)

# 使用os.path
current_dir = os.getcwd()
file_path = os.path.join(current_dir, "sample.txt")
print(f"当前目录: {current_dir}")
print(f"文件路径: {file_path}")
print(f"文件是否存在: {os.path.exists(file_path)}")
print(f"是否为文件: {os.path.isfile(file_path)}")
print(f"文件大小: {os.path.getsize(file_path)} 字节")

# 路径拆分
directory, filename = os.path.split(file_path)
name, extension = os.path.splitext(filename)
print(f"目录: {directory}")
print(f"文件名: {filename}")
print(f"名称: {name}, 扩展名: {extension}")

# 使用pathlib（推荐的现代方式）
print(f"\n使用pathlib:")
path = Path("sample.txt")
print(f"文件路径: {path}")
print(f"绝对路径: {path.absolute()}")
print(f"父目录: {path.parent}")
print(f"文件名: {path.name}")
print(f"文件后缀: {path.suffix}")
print(f"文件存在: {path.exists()}")

# 5. JSON文件操作
print("\n5. JSON文件操作")
print("-" * 30)

# 创建示例数据
student_data = {
    "students": [
        {
            "id": 1,
            "name": "张三",
            "age": 20,
            "grades": {
                "数学": 95,
                "英语": 88,
                "物理": 92
            },
            "is_active": True
        },
        {
            "id": 2,
            "name": "李四",
            "age": 21,
            "grades": {
                "数学": 87,
                "英语": 92,
                "物理": 89
            },
            "is_active": True
        }
    ],
    "school": "Python大学",
    "year": 2024
}

# 写入JSON文件
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(student_data, file, ensure_ascii=False, indent=2)

print("已创建 students.json 文件")

# 读取JSON文件
with open("students.json", "r", encoding="utf-8") as file:
    loaded_data = json.load(file)

print("JSON数据读取成功:")
print(f"学校: {loaded_data['school']}")
print(f"学生数量: {len(loaded_data['students'])}")

for student in loaded_data['students']:
    name = student['name']
    avg_grade = sum(student['grades'].values()) / len(student['grades'])
    print(f"  {name}: 平均分 {avg_grade:.1f}")

# JSON字符串处理
json_string = json.dumps({"message": "你好，世界！", "number": 42}, ensure_ascii=False)
print(f"\nJSON字符串: {json_string}")

parsed_data = json.loads(json_string)
print(f"解析结果: {parsed_data}")

# 6. CSV文件操作
print("\n6. CSV文件操作")
print("-" * 30)

# 创建CSV数据
csv_data = [
    ["姓名", "年龄", "城市", "职业"],
    ["张三", "25", "北京", "程序员"],
    ["李四", "30", "上海", "设计师"],
    ["王五", "28", "广州", "分析师"],
    ["赵六", "32", "深圳", "产品经理"]
]

# 写入CSV文件
with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(csv_data)

print("已创建 employees.csv 文件")

# 读取CSV文件
print("CSV文件内容:")
with open("employees.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row_num, row in enumerate(reader):
        if row_num == 0:
            print(f"表头: {row}")
        else:
            print(f"第{row_num}行: {row}")

# 使用DictReader读取CSV
print("\n使用字典方式读取CSV:")
with open("employees.csv", "r", encoding="utf-8") as file:
    dict_reader = csv.DictReader(file)
    for row in dict_reader:
        print(f"{row['姓名']} - {row['年龄']}岁 - {row['职业']}")

# 写入字典数据到CSV
dict_data = [
    {"product": "手机", "price": 3999, "stock": 50},
    {"product": "笔记本", "price": 8999, "stock": 30},
    {"product": "平板", "price": 2999, "stock": 80}
]

with open("products.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["product", "price", "stock"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(dict_data)

print("已创建产品CSV文件")

# 7. 二进制文件操作
print("\n7. 二进制文件操作")
print("-" * 30)

# 创建二进制数据
binary_data = b"\\x48\\x65\\x6c\\x6c\\x6f\\x20\\x57\\x6f\\x72\\x6c\\x64"  # "Hello World"的十六进制

# 写入二进制文件
with open("binary_file.bin", "wb") as file:
    file.write(binary_data)

print("已创建二进制文件")

# 读取二进制文件
with open("binary_file.bin", "rb") as file:
    read_data = file.read()
    print(f"二进制数据: {read_data}")
    print(f"转换为字符串: {read_data.decode('utf-8', errors='ignore')}")

# 8. 临时文件操作
print("\n8. 临时文件操作")
print("-" * 30)

import tempfile

# 创建临时文件
with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as temp_file:
    temp_file.write("这是临时文件内容")
    temp_filename = temp_file.name

print(f"临时文件路径: {temp_filename}")

# 读取临时文件
with open(temp_filename, 'r') as file:
    temp_content = file.read()
    print(f"临时文件内容: {temp_content}")

# 删除临时文件
os.unlink(temp_filename)
print("临时文件已删除")

# 9. 目录操作
print("\n9. 目录操作")
print("-" * 30)

# 创建目录
test_dir = "test_directory"
if not os.path.exists(test_dir):
    os.makedirs(test_dir)
    print(f"已创建目录: {test_dir}")

# 列出目录内容
print(f"当前目录文件:")
for item in os.listdir("."):
    item_path = os.path.join(".", item)
    item_type = "目录" if os.path.isdir(item_path) else "文件"
    print(f"  {item} ({item_type})")

# 使用pathlib遍历目录
print(f"\n使用pathlib遍历:")
current_path = Path(".")
for item in current_path.iterdir():
    print(f"  {item.name} ({'目录' if item.is_dir() else '文件'})")

# 10. 文件压缩和解压
print("\n10. 文件压缩和解压")
print("-" * 30)

import zipfile

# 创建压缩文件
with zipfile.ZipFile("example.zip", "w") as zip_file:
    zip_file.write("sample.txt")
    zip_file.write("students.json")
    zip_file.write("employees.csv")

print("已创建压缩文件 example.zip")

# 查看压缩文件内容
with zipfile.ZipFile("example.zip", "r") as zip_file:
    print("压缩文件内容:")
    for file_info in zip_file.filelist:
        print(f"  {file_info.filename} - {file_info.file_size} bytes")

# 解压文件
extract_dir = "extracted_files"
with zipfile.ZipFile("example.zip", "r") as zip_file:
    zip_file.extractall(extract_dir)

print(f"文件已解压到 {extract_dir} 目录")

# 11. 文件操作实用函数
print("\n11. 文件操作实用函数")
print("-" * 30)

def file_statistics(file_path):
    """获取文件统计信息"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            lines = content.split('\n')
            words = content.split()
            
            return {
                "文件大小": os.path.getsize(file_path),
                "行数": len(lines),
                "字数": len(words),
                "字符数": len(content),
                "最长行": max(len(line) for line in lines) if lines else 0
            }
    except Exception as e:
        return {"错误": str(e)}

# 分析示例文件
stats = file_statistics("sample.txt")
print("文件统计信息:")
for key, value in stats.items():
    print(f"  {key}: {value}")

def backup_file(file_path, backup_suffix=".bak"):
    """备份文件"""
    backup_path = file_path + backup_suffix
    try:
        with open(file_path, 'rb') as src, open(backup_path, 'wb') as dst:
            dst.write(src.read())
        print(f"文件已备份为: {backup_path}")
        return True
    except Exception as e:
        print(f"备份失败: {e}")
        return False

# 备份示例文件
backup_file("sample.txt")

def find_files_by_extension(directory, extension):
    """查找指定扩展名的文件"""
    files = []
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            if filename.endswith(extension):
                files.append(os.path.join(root, filename))
    return files

# 查找当前目录下的所有.txt文件
txt_files = find_files_by_extension(".", ".txt")
print(f"\n找到的.txt文件: {txt_files}")

# 12. 实践练习
print("\n12. 实践练习")
print("-" * 30)

# 练习1: 日志文件分析器
def analyze_log_file():
    """分析日志文件"""
    # 创建示例日志文件
    log_content = """2024-01-01 10:00:00 INFO 用户登录成功
2024-01-01 10:05:00 WARNING 密码即将过期
2024-01-01 10:10:00 ERROR 数据库连接失败
2024-01-01 10:15:00 INFO 用户退出登录
2024-01-01 10:20:00 ERROR 文件读取失败"""
    
    with open("app.log", "w", encoding="utf-8") as file:
        file.write(log_content)
    
    # 分析日志
    log_stats = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    
    with open("app.log", "r", encoding="utf-8") as file:
        for line in file:
            for level in log_stats.keys():
                if level in line:
                    log_stats[level] += 1
                    break
    
    return log_stats

log_analysis = analyze_log_file()
print("日志分析结果:")
for level, count in log_analysis.items():
    print(f"  {level}: {count}条")

# 练习2: 配置文件管理器
class ConfigManager:
    """简单的配置文件管理器"""
    
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        try:
            with open(self.config_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return {}
    
    def save_config(self):
        """保存配置文件"""
        with open(self.config_file, "w", encoding="utf-8") as file:
            json.dump(self.config, file, ensure_ascii=False, indent=2)
    
    def get(self, key, default=None):
        """获取配置值"""
        return self.config.get(key, default)
    
    def set(self, key, value):
        """设置配置值"""
        self.config[key] = value
        self.save_config()

# 使用配置管理器
config = ConfigManager()
config.set("database_url", "localhost:5432")
config.set("debug_mode", True)
config.set("max_connections", 100)

print(f"\n配置管理器测试:")
print(f"数据库URL: {config.get('database_url')}")
print(f"调试模式: {config.get('debug_mode')}")
print(f"最大连接数: {config.get('max_connections')}")

# 清理创建的文件
cleanup_files = [
    "sample.txt", "sample.txt.bak", "students.json", "employees.csv", 
    "products.csv", "binary_file.bin", "example.zip", "app.log", "config.json"
]

print(f"\n清理临时文件...")
for file in cleanup_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

# 清理目录
cleanup_dirs = ["test_directory", "extracted_files"]
for directory in cleanup_dirs:
    try:
        if os.path.exists(directory):
            import shutil
            shutil.rmtree(directory)
            print(f"  删除目录: {directory}")
    except Exception as e:
        print(f"  删除目录失败 {directory}: {e}")

print("\n" + "="*50)
print("文件操作教程完成！")
print("="*50)
