#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3包和模块管理 - 模块基础

本文件介绍Python模块的创建、导入和使用，包括：
模块定义、导入方式、模块搜索路径、命名空间等
"""

print("="*50)
print("Python3 模块基础教程")
print("="*50)

# 1. 创建和使用模块
print("\n1. 创建和使用模块")
print("-" * 30)

# 首先创建一些示例模块文件
import os

# 创建数学工具模块
math_utils_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数学工具模块
提供基本的数学计算功能
"""

# 模块级常量
PI = 3.14159265359
E = 2.71828182846

# 模块级变量
__version__ = "1.0.0"
__author__ = "Python学习者"

def add(a, b):
    """加法运算"""
    return a + b

def multiply(a, b):
    """乘法运算"""
    return a * b

def power(base, exponent):
    """幂运算"""
    return base ** exponent

def factorial(n):
    """计算阶乘"""
    if n < 0:
        raise ValueError("阶乘的参数必须是非负整数")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def is_prime(n):
    """判断是否为素数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

class Calculator:
    """计算器类"""
    
    def __init__(self):
        self.history = []
    
    def calculate(self, operation, a, b=None):
        """执行计算"""
        if operation == "add" and b is not None:
            result = add(a, b)
        elif operation == "multiply" and b is not None:
            result = multiply(a, b)
        elif operation == "factorial":
            result = factorial(a)
        else:
            raise ValueError("不支持的操作")
        
        self.history.append(f"{operation}({a}{f', {b}' if b is not None else ''}) = {result}")
        return result

def _private_function():
    """私有函数（约定以下划线开头）"""
    return "这是私有函数"

if __name__ == "__main__":
    # 模块被直接运行时执行的代码
    print("数学工具模块测试")
    print(f"5 + 3 = {add(5, 3)}")
    print(f"5! = {factorial(5)}")
    print(f"17是素数: {is_prime(17)}")
'''

# 写入文件
with open("math_utils.py", "w", encoding="utf-8") as f:
    f.write(math_utils_content)

print("✅ 已创建 math_utils.py 模块")

# 创建字符串工具模块
string_utils_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字符串工具模块
提供字符串处理功能
"""

def reverse_string(s):
    """反转字符串"""
    return s[::-1]

def count_words(text):
    """统计单词数量"""
    return len(text.split())

def is_palindrome(s):
    """检查是否为回文"""
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def capitalize_words(text):
    """首字母大写"""
    return " ".join(word.capitalize() for word in text.split())

class TextProcessor:
    """文本处理器"""
    
    def __init__(self):
        self.processed_count = 0
    
    def process(self, text, operation):
        """处理文本"""
        self.processed_count += 1
        
        if operation == "reverse":
            return reverse_string(text)
        elif operation == "capitalize":
            return capitalize_words(text)
        elif operation == "word_count":
            return count_words(text)
        else:
            return text

# 模块级数据
COMMON_WORDS = ["the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for"]
'''

with open("string_utils.py", "w", encoding="utf-8") as f:
    f.write(string_utils_content)

print("✅ 已创建 string_utils.py 模块")

# 2. 基本导入方式
print("\n2. 基本导入方式")
print("-" * 30)

# 方式1: import 模块名
import math_utils

print("方式1: import math_utils")
print(f"  使用模块: math_utils.add(5, 3) = {math_utils.add(5, 3)}")
print(f"  访问常量: math_utils.PI = {math_utils.PI}")
print(f"  模块信息: {math_utils.__version__}")

# 方式2: from 模块名 import 函数名
from math_utils import multiply, factorial

print(f"\n方式2: from math_utils import multiply, factorial")
print(f"  直接使用: multiply(4, 5) = {multiply(4, 5)}")
print(f"  直接使用: factorial(6) = {factorial(6)}")

# 方式3: import 模块名 as 别名
import string_utils as su

print(f"\n方式3: import string_utils as su")
print(f"  使用别名: su.reverse_string('hello') = {su.reverse_string('hello')}")

# 方式4: from 模块名 import *（不推荐）
# from math_utils import *  # 会导入所有公共名称

# 方式5: 相对导入（在包中使用）
# from . import math_utils  # 相对导入
# from ..parent_package import module  # 上级包导入

# 3. 模块搜索路径
print("\n3. 模块搜索路径")
print("-" * 30)

import sys

print("Python模块搜索路径:")
for i, path in enumerate(sys.path):
    print(f"  {i+1}. {path}")

# 动态添加搜索路径
print(f"\n当前工作目录: {os.getcwd()}")
if os.getcwd() not in sys.path:
    sys.path.append(os.getcwd())
    print("✅ 已添加当前目录到搜索路径")

# 4. 模块属性和元信息
print("\n4. 模块属性和元信息")
print("-" * 30)

print(f"math_utils模块属性:")
print(f"  __name__: {math_utils.__name__}")
print(f"  __file__: {getattr(math_utils, '__file__', '内置模块')}")
print(f"  __version__: {getattr(math_utils, '__version__', '未定义')}")
print(f"  __author__: {getattr(math_utils, '__author__', '未定义')}")

# 获取模块中的所有名称
print(f"\nmath_utils模块中的所有名称:")
module_names = [name for name in dir(math_utils) if not name.startswith('_')]
print(f"  公共名称: {module_names}")

# 5. 模块重新加载
print("\n5. 模块重新加载")
print("-" * 30)

import importlib

# 修改模块文件（模拟）
print("模拟修改模块文件...")

# 重新加载模块
importlib.reload(math_utils)
print("✅ 模块已重新加载")

# 注意：在生产环境中很少使用reload，主要用于开发和调试

# 6. 条件导入和异常处理
print("\n6. 条件导入和异常处理")
print("-" * 30)

# 尝试导入可选模块
try:
    import numpy as np
    print("✅ NumPy 可用")
    numpy_available = True
except ImportError:
    print("❌ NumPy 不可用")
    numpy_available = False

# 版本检查
try:
    import sys
    if sys.version_info >= (3, 8):
        # 使用Python 3.8+的特性
        from math_utils import Calculator
        print("✅ Python 3.8+ 特性可用")
    else:
        print("⚠️  Python版本较低，某些特性不可用")
except ImportError:
    print("❌ 导入失败")

# 7. 模块作为脚本运行
print("\n7. 模块作为脚本运行")
print("-" * 30)

# 创建一个可以作为脚本运行的模块
script_module_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
可运行的模块示例
"""

def main():
    """主函数"""
    print("这个模块被作为脚本运行")
    print("执行一些测试...")
    
    # 测试功能
    from math_utils import add, multiply
    print(f"测试: 2 + 3 = {add(2, 3)}")
    print(f"测试: 4 * 5 = {multiply(4, 5)}")

def utility_function():
    """工具函数"""
    return "这是一个工具函数"

if __name__ == "__main__":
    # 只有当模块被直接运行时才执行
    main()
else:
    # 当模块被导入时执行
    print("script_demo 模块已被导入")
'''

with open("script_demo.py", "w", encoding="utf-8") as f:
    f.write(script_module_content)

print("✅ 已创建 script_demo.py 模块")

# 导入模块（会执行else分支）
import script_demo

# 8. 模块文档和帮助
print("\n8. 模块文档和帮助")
print("-" * 30)

# 查看模块文档
print("math_utils模块文档:")
print(f"  {math_utils.__doc__}")

# 查看函数文档
print(f"\nadd函数文档:")
print(f"  {math_utils.add.__doc__}")

# 使用help函数（在交互式环境中更有用）
# help(math_utils.add)

# 9. 模块级别的初始化
print("\n9. 模块级别的初始化")
print("-" * 30)

# 创建一个有初始化代码的模块
init_module_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
带初始化的模块示例
"""

print("正在初始化模块...")

# 模块级别的初始化代码
_initialized = False
_config = {}

def initialize(config=None):
    """初始化模块"""
    global _initialized, _config
    if not _initialized:
        _config = config or {"debug": False, "verbose": True}
        _initialized = True
        print(f"模块初始化完成，配置: {_config}")
    else:
        print("模块已经初始化")

def get_config():
    """获取配置"""
    return _config.copy()

def is_initialized():
    """检查是否已初始化"""
    return _initialized

# 自动初始化
initialize()
'''

with open("init_demo.py", "w", encoding="utf-8") as f:
    f.write(init_module_content)

print("✅ 已创建 init_demo.py 模块")

# 导入会自动执行初始化
import init_demo

# 10. 模块缓存机制
print("\n10. 模块缓存机制")
print("-" * 30)

print("Python模块缓存机制演示:")
print(f"  sys.modules中的模块数量: {len(sys.modules)}")

# 检查我们的模块是否在缓存中
our_modules = [name for name in sys.modules.keys() 
               if name in ['math_utils', 'string_utils', 'script_demo', 'init_demo']]
print(f"  我们创建的模块: {our_modules}")

# 再次导入不会重新执行模块代码
print("\n再次导入 math_utils（不会重新执行）:")
import math_utils  # 不会再次打印初始化信息

# 11. 实际应用示例
print("\n11. 实际应用示例")
print("-" * 40)

# 使用多个模块创建一个综合应用
def text_analyzer():
    """文本分析应用"""
    from string_utils import TextProcessor, count_words, is_palindrome
    from math_utils import Calculator
    
    print("=== 文本分析应用 ===")
    
    # 创建处理器
    processor = TextProcessor()
    calc = Calculator()
    
    # 测试文本
    test_texts = [
        "Hello World",
        "A man a plan a canal Panama",
        "Python是一门优秀的编程语言"
    ]
    
    for text in test_texts:
        print(f"\n分析文本: '{text}'")
        
        # 统计单词
        word_count = count_words(text)
        print(f"  单词数: {word_count}")
        
        # 检查回文
        print(f"  是否回文: {is_palindrome(text)}")
        
        # 反转文本
        reversed_text = processor.process(text, "reverse")
        print(f"  反转后: '{reversed_text}'")
        
        # 首字母大写
        capitalized = processor.process(text, "capitalize")
        print(f"  首字母大写: '{capitalized}'")
    
    print(f"\n处理器统计: 共处理了 {processor.processed_count} 次文本")

text_analyzer()

# 12. 模块最佳实践
print("\n12. 模块最佳实践")
print("-" * 40)

best_practices = [
    "📝 编写清晰的模块文档字符串",
    "🏷️ 使用有意义的模块和函数名称",
    "🔒 使用下划线标记私有函数和变量",
    "📦 将相关功能组织在同一个模块中",
    "🚫 避免使用 'from module import *'",
    "⚙️ 在模块中包含 if __name__ == '__main__' 检查",
    "📖 为公共函数提供详细的文档字符串",
    "🔄 保持模块的单一职责原则",
    "🧪 在模块中包含基本的测试代码",
    "📋 使用 __all__ 控制 import * 的行为"
]

print("模块开发最佳实践:")
for practice in best_practices:
    print(f"  {practice}")

# 创建一个遵循最佳实践的模块示例
best_practice_module = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最佳实践模块示例

这个模块演示了Python模块开发的最佳实践，包括：
- 清晰的文档字符串
- 合理的代码组织
- 适当的命名约定
- 测试代码

作者: Python学习者
版本: 1.0.0
"""

# 控制 import * 的行为
__all__ = ['add_numbers', 'multiply_numbers', 'NumberProcessor']

# 模块级常量
DEFAULT_PRECISION = 2

def add_numbers(a, b, precision=DEFAULT_PRECISION):
    """
    两数相加
    
    Args:
        a (float): 第一个数字
        b (float): 第二个数字  
        precision (int): 结果精度，默认2位小数
        
    Returns:
        float: 相加结果
        
    Raises:
        TypeError: 当输入不是数字时
        
    Examples:
        >>> add_numbers(1.5, 2.3)
        3.8
        >>> add_numbers(1, 2, precision=0)
        3.0
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("参数必须是数字")
    
    result = a + b
    return round(result, precision)

def multiply_numbers(a, b, precision=DEFAULT_PRECISION):
    """
    两数相乘
    
    Args:
        a (float): 第一个数字
        b (float): 第二个数字
        precision (int): 结果精度
        
    Returns:
        float: 相乘结果
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("参数必须是数字")
    
    result = a * b
    return round(result, precision)

def _validate_number(value):
    """
    私有函数：验证数字
    
    Args:
        value: 待验证的值
        
    Returns:
        bool: 是否为有效数字
    """
    return isinstance(value, (int, float)) and not isinstance(value, bool)

class NumberProcessor:
    """
    数字处理器类
    
    提供数字处理的各种方法
    """
    
    def __init__(self, precision=DEFAULT_PRECISION):
        """
        初始化处理器
        
        Args:
            precision (int): 默认精度
        """
        self.precision = precision
        self._operation_count = 0
    
    def process(self, operation, *args):
        """
        处理数字操作
        
        Args:
            operation (str): 操作类型 ('add', 'multiply')
            *args: 操作数
            
        Returns:
            float: 操作结果
        """
        self._operation_count += 1
        
        if operation == 'add':
            return add_numbers(*args, precision=self.precision)
        elif operation == 'multiply':
            return multiply_numbers(*args, precision=self.precision)
        else:
            raise ValueError(f"不支持的操作: {operation}")
    
    @property
    def operation_count(self):
        """获取操作次数"""
        return self._operation_count

def _test_module():
    """模块测试函数"""
    print("测试模块功能...")
    
    # 测试基本函数
    assert add_numbers(1, 2) == 3.0
    assert multiply_numbers(2, 3) == 6.0
    
    # 测试类
    processor = NumberProcessor()
    assert processor.process('add', 1, 2) == 3.0
    assert processor.operation_count == 1
    
    print("✅ 所有测试通过")

if __name__ == "__main__":
    # 当模块被直接运行时执行测试
    _test_module()
    
    # 演示用法
    print("\\n=== 模块功能演示 ===")
    print(f"加法: {add_numbers(3.14, 2.86)}")
    print(f"乘法: {multiply_numbers(2.5, 4)}")
    
    processor = NumberProcessor(precision=3)
    print(f"处理器加法: {processor.process('add', 1.234, 5.678)}")
    print(f"操作次数: {processor.operation_count}")
'''

with open("best_practice_demo.py", "w", encoding="utf-8") as f:
    f.write(best_practice_module)

print("\n✅ 已创建 best_practice_demo.py 模块（遵循最佳实践）")

# 清理创建的文件
cleanup_files = [
    "math_utils.py", "string_utils.py", "script_demo.py", 
    "init_demo.py", "best_practice_demo.py"
]

print(f"\n🧹 清理临时文件...")
for file in cleanup_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  已删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

print("\n" + "="*50)
print("模块基础教程完成！")
print("="*50)
