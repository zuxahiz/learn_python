#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3包和模块管理 - 包的结构和使用

本文件介绍Python包(Package)的概念、创建、组织和使用，
包括：包的层次结构、__init__.py文件、相对导入等
"""

import os
import sys

print("="*50)
print("Python3 包的结构和使用教程")
print("="*50)

# 1. 包的基本概念
print("\n1. 包的基本概念")
print("-" * 30)

package_concepts = {
    "包(Package)": "包含多个模块的目录，必须有__init__.py文件",
    "子包(Subpackage)": "包内部的包，形成层次结构",
    "__init__.py": "包的初始化文件，标识目录为包",
    "命名空间": "包提供了模块的命名空间，避免名称冲突",
    "相对导入": "在包内部使用相对路径导入模块",
    "绝对导入": "使用完整路径导入模块"
}

print("包的核心概念:")
for concept, description in package_concepts.items():
    print(f"  {concept}: {description}")

# 2. 创建包结构示例
print("\n2. 创建包结构示例")
print("-" * 30)

# 创建一个完整的包结构示例
def create_sample_package():
    """创建示例包结构"""
    
    # 主包目录
    package_structure = {
        "mypackage": {
            "__init__.py": '''"""
MyPackage - 示例Python包

这是一个演示包结构的示例包
"""

__version__ = "1.0.0"
__author__ = "Python学习者"

# 包级别的导入
from .core import Calculator
from .utils import helper_function
from .constants import DEFAULT_VALUE

# 定义__all__来控制from mypackage import *
__all__ = ['Calculator', 'helper_function', 'DEFAULT_VALUE']

def package_info():
    """包信息函数"""
    return f"MyPackage v{__version__} by {__author__}"
''',
            "core.py": '''"""
核心功能模块
"""

class Calculator:
    """计算器类"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """加法"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """减法"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """乘法"""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a, b):
        """除法"""
        if b == 0:
            raise ValueError("除数不能为零")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def get_history(self):
        """获取计算历史"""
        return self.history.copy()
    
    def clear_history(self):
        """清除历史记录"""
        self.history.clear()

def create_calculator():
    """工厂函数"""
    return Calculator()
''',
            "utils.py": '''"""
工具函数模块
"""

import math
from .constants import PI

def helper_function():
    """辅助函数"""
    return "这是一个辅助函数"

def format_number(number, decimal_places=2):
    """格式化数字"""
    return round(number, decimal_places)

def calculate_circle_area(radius):
    """计算圆面积"""
    return PI * radius ** 2

def calculate_circle_circumference(radius):
    """计算圆周长"""
    return 2 * PI * radius

def is_prime(n):
    """判断是否为素数"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def fibonacci_sequence(n):
    """生成斐波那契数列"""
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence
''',
            "constants.py": '''"""
常量定义模块
"""

# 数学常量
PI = 3.14159265359
E = 2.71828182846

# 默认值
DEFAULT_VALUE = 42
MAX_SIZE = 1000
MIN_SIZE = 1

# 字符串常量
WELCOME_MESSAGE = "欢迎使用MyPackage"
ERROR_MESSAGE = "发生错误"

# 配置常量
CONFIG = {
    "debug": True,
    "version": "1.0.0",
    "author": "Python学习者"
}

# 状态码
STATUS_OK = 200
STATUS_ERROR = 500
STATUS_NOT_FOUND = 404
''',
            "data": {
                "__init__.py": '''"""
数据处理子包
"""

from .processor import DataProcessor
from .validator import DataValidator

__all__ = ['DataProcessor', 'DataValidator']
''',
                "processor.py": '''"""
数据处理器模块
"""

from ..utils import format_number
from ..constants import MAX_SIZE

class DataProcessor:
    """数据处理器"""
    
    def __init__(self):
        self.data = []
    
    def add_data(self, item):
        """添加数据"""
        if len(self.data) >= MAX_SIZE:
            raise ValueError(f"数据量超过最大限制: {MAX_SIZE}")
        self.data.append(item)
    
    def process_numbers(self):
        """处理数字数据"""
        numbers = [x for x in self.data if isinstance(x, (int, float))]
        if not numbers:
            return {}
        
        return {
            "count": len(numbers),
            "sum": sum(numbers),
            "average": format_number(sum(numbers) / len(numbers)),
            "min": min(numbers),
            "max": max(numbers)
        }
    
    def filter_data(self, condition):
        """根据条件过滤数据"""
        return [item for item in self.data if condition(item)]
    
    def clear(self):
        """清空数据"""
        self.data.clear()
''',
                "validator.py": '''"""
数据验证器模块
"""

import re
from typing import Any, List

class DataValidator:
    """数据验证器"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """验证邮箱格式"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """验证电话号码"""
        pattern = r'^\\d{3}-\\d{3}-\\d{4}$'
        return bool(re.match(pattern, phone))
    
    @staticmethod
    def validate_range(value: float, min_val: float, max_val: float) -> bool:
        """验证数值范围"""
        return min_val <= value <= max_val
    
    @staticmethod
    def validate_list_type(data: List[Any], expected_type: type) -> bool:
        """验证列表中所有元素的类型"""
        return all(isinstance(item, expected_type) for item in data)
    
    def validate_batch(self, data: List[Any], rules: dict) -> dict:
        """批量验证数据"""
        results = {"valid": [], "invalid": []}
        
        for item in data:
            is_valid = True
            for field, rule in rules.items():
                if not rule(item.get(field)):
                    is_valid = False
                    break
            
            if is_valid:
                results["valid"].append(item)
            else:
                results["invalid"].append(item)
        
        return results
'''
            },
            "algorithms": {
                "__init__.py": '''"""
算法子包
"""

from .sorting import bubble_sort, quick_sort
from .searching import linear_search, binary_search

__all__ = ['bubble_sort', 'quick_sort', 'linear_search', 'binary_search']
''',
                "sorting.py": '''"""
排序算法模块
"""

from typing import List

def bubble_sort(arr: List[int]) -> List[int]:
    """冒泡排序"""
    arr = arr.copy()
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr

def quick_sort(arr: List[int]) -> List[int]:
    """快速排序"""
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

def insertion_sort(arr: List[int]) -> List[int]:
    """插入排序"""
    arr = arr.copy()
    
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    
    return arr
''',
                "searching.py": '''"""
搜索算法模块
"""

from typing import List, Optional

def linear_search(arr: List[int], target: int) -> Optional[int]:
    """线性搜索"""
    for i, value in enumerate(arr):
        if value == target:
            return i
    return None

def binary_search(arr: List[int], target: int) -> Optional[int]:
    """二分搜索（要求数组已排序）"""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return None

def find_all_occurrences(arr: List[int], target: int) -> List[int]:
    """查找所有出现位置"""
    positions = []
    for i, value in enumerate(arr):
        if value == target:
            positions.append(i)
    return positions
'''
            }
        }
    }
    
    def create_files(structure, base_path=""):
        """递归创建文件结构"""
        for name, content in structure.items():
            current_path = os.path.join(base_path, name)
            
            if isinstance(content, dict):
                # 创建目录
                os.makedirs(current_path, exist_ok=True)
                create_files(content, current_path)
            else:
                # 创建文件
                with open(current_path, 'w', encoding='utf-8') as f:
                    f.write(content)
    
    try:
        create_files(package_structure)
        print("✅ 示例包结构创建成功")
        return True
    except Exception as e:
        print(f"❌ 创建包结构失败: {e}")
        return False

# 创建示例包
if create_sample_package():
    # 将当前目录添加到Python路径，以便导入自定义包
    if os.getcwd() not in sys.path:
        sys.path.insert(0, os.getcwd())

# 3. 包的导入和使用
print("\n3. 包的导入和使用")
print("-" * 30)

try:
    # 导入整个包
    import mypackage
    print(f"包信息: {mypackage.package_info()}")
    print(f"包版本: {mypackage.__version__}")
    
    # 从包中导入特定类
    from mypackage import Calculator
    calc = Calculator()
    result = calc.add(10, 5)
    print(f"计算器使用: 10 + 5 = {result}")
    
    # 从包中导入函数
    from mypackage import helper_function
    print(f"辅助函数: {helper_function()}")
    
    # 从子包导入
    from mypackage.data import DataProcessor
    processor = DataProcessor()
    processor.add_data(10)
    processor.add_data(20)
    processor.add_data(30)
    stats = processor.process_numbers()
    print(f"数据处理结果: {stats}")
    
    # 从深层子包导入
    from mypackage.algorithms import bubble_sort, binary_search
    test_data = [64, 34, 25, 12, 22, 11, 90]
    sorted_data = bubble_sort(test_data)
    print(f"排序结果: {sorted_data}")
    
    index = binary_search(sorted_data, 25)
    print(f"查找结果: 25 在索引 {index}")

except ImportError as e:
    print(f"导入失败: {e}")

# 4. 相对导入示例
print("\n4. 相对导入概念")
print("-" * 30)

relative_import_examples = {
    "同级模块": "from . import module_name",
    "同级包": "from .package import function",
    "上级包": "from .. import parent_module", 
    "上级包的模块": "from ..parent import module",
    "指定上级": "from ...grandparent import something"
}

print("相对导入语法:")
for description, syntax in relative_import_examples.items():
    print(f"  {description}: {syntax}")

# 5. __init__.py文件的作用
print("\n5. __init__.py文件的作用")
print("-" * 30)

init_file_purposes = [
    "🏷️ 标识目录为Python包",
    "🔧 包的初始化代码",
    "📦 控制包的公共接口",
    "📥 定义__all__列表",
    "🔗 简化导入路径",
    "📋 包级别的文档和元信息",
    "⚙️ 包级别的配置和设置"
]

print("__init__.py文件的主要作用:")
for purpose in init_file_purposes:
    print(f"  {purpose}")

# 6. 包的版本管理
print("\n6. 包的版本管理")
print("-" * 30)

# 创建版本管理示例
version_management_code = '''
# __init__.py 中的版本管理示例

import os
import json

# 版本信息
__version__ = "1.2.3"
__version_info__ = (1, 2, 3)

# 从文件读取版本信息
def _get_version_from_file():
    """从version.json读取版本信息"""
    version_file = os.path.join(os.path.dirname(__file__), 'version.json')
    try:
        with open(version_file, 'r') as f:
            version_data = json.load(f)
            return version_data.get('version', '1.0.0')
    except FileNotFoundError:
        return '1.0.0'

# 版本比较函数
def compare_version(version1, version2):
    """比较两个版本号"""
    v1_parts = [int(x) for x in version1.split('.')]
    v2_parts = [int(x) for x in version2.split('.')]
    
    # 补齐长度
    max_len = max(len(v1_parts), len(v2_parts))
    v1_parts.extend([0] * (max_len - len(v1_parts)))
    v2_parts.extend([0] * (max_len - len(v2_parts)))
    
    if v1_parts < v2_parts:
        return -1
    elif v1_parts > v2_parts:
        return 1
    else:
        return 0
'''

print("版本管理代码示例:")
print(version_management_code)

# 7. 包的分发和安装
print("\n7. 包的分发和安装")
print("-" * 30)

distribution_steps = [
    "1️⃣ 创建setup.py文件",
    "2️⃣ 编写包的元信息",
    "3️⃣ 创建MANIFEST.in（如需要）",
    "4️⃣ 使用python setup.py sdist构建",
    "5️⃣ 使用twine上传到PyPI",
    "6️⃣ 用户通过pip install安装"
]

print("包分发流程:")
for step in distribution_steps:
    print(f"  {step}")

# 8. 命名空间包
print("\n8. 命名空间包（Namespace Packages）")
print("-" * 30)

namespace_concepts = {
    "PEP 420": "隐式命名空间包，无需__init__.py",
    "分布式包": "同一个包可以分布在多个目录中",
    "插件架构": "支持插件式的包扩展",
    "避免冲突": "解决大型项目的包命名冲突"
}

print("命名空间包概念:")
for concept, description in namespace_concepts.items():
    print(f"  {concept}: {description}")

# 9. 包的测试和调试
print("\n9. 包的测试和调试")
print("-" * 30)

def test_package_functionality():
    """测试包的功能"""
    print("测试包的各个功能模块:")
    
    try:
        # 测试核心功能
        from mypackage.core import Calculator
        calc = Calculator()
        assert calc.add(2, 3) == 5
        assert calc.multiply(4, 5) == 20
        print("  ✅ 核心计算功能测试通过")
        
        # 测试工具函数
        from mypackage.utils import is_prime, fibonacci_sequence
        assert is_prime(17) == True
        assert is_prime(18) == False
        fib = fibonacci_sequence(5)
        assert fib == [0, 1, 1, 2, 3]
        print("  ✅ 工具函数测试通过")
        
        # 测试数据处理
        from mypackage.data import DataValidator
        validator = DataValidator()
        assert validator.validate_email("test@example.com") == True
        assert validator.validate_email("invalid-email") == False
        print("  ✅ 数据验证功能测试通过")
        
        # 测试算法
        from mypackage.algorithms import bubble_sort, linear_search
        test_array = [3, 1, 4, 1, 5, 9, 2]
        sorted_array = bubble_sort(test_array)
        assert sorted_array == [1, 1, 2, 3, 4, 5, 9]
        assert linear_search(test_array, 4) == 2
        print("  ✅ 算法功能测试通过")
        
        print("\n🎉 所有测试通过！包功能正常")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")

# 运行测试
test_package_functionality()

# 10. 最佳实践总结
print("\n10. 包开发最佳实践")
print("-" * 30)

best_practices = [
    "📁 合理的目录结构和命名",
    "📝 完善的__init__.py文件",
    "🔗 清晰的导入层次关系",
    "📖 详细的模块和函数文档",
    "🧪 充分的单元测试覆盖",
    "📋 明确的依赖关系管理",
    "🏷️ 语义化版本号管理",
    "🔒 适当的访问控制设计",
    "⚡ 考虑性能和资源使用",
    "🌐 国际化和本地化支持"
]

print("包开发最佳实践:")
for practice in best_practices:
    print(f"  {practice}")

# 清理创建的示例包
def cleanup_example_package():
    """清理示例包"""
    import shutil
    try:
        if os.path.exists("mypackage"):
            shutil.rmtree("mypackage")
            print("\n🧹 示例包已清理")
    except Exception as e:
        print(f"清理失败: {e}")

cleanup_example_package()

print("\n" + "="*50)
print("包的结构和使用教程完成！")
print("="*50)
