#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 新特性

本文件介绍Python3中引入的新特性，包括各个版本的重要更新：
f-strings、类型注解、海象运算符、模式匹配、asyncio等
"""

print("="*50)
print("Python3 新特性教程")
print("="*50)

import sys
print(f"当前Python版本: {sys.version}")

# 1. Python 3.6+ 新特性
print("\n1. Python 3.6+ 新特性")
print("-" * 30)

# f-string 字符串格式化
name = "张三"
age = 25
score = 95.5

print("f-string 格式化:")
print(f"姓名: {name}")
print(f"年龄: {age}")
print(f"成绩: {score:.1f}")

# f-string 中的表达式
print(f"明年年龄: {age + 1}")
print(f"成绩等级: {'优秀' if score >= 90 else '良好'}")

# f-string 调试功能 (Python 3.8+)
x, y = 10, 20
print(f"调试输出: {x=}, {y=}, {x+y=}")

# 类型注解 (Type Hints)
print("\n类型注解示例:")

def greet(name: str, age: int) -> str:
    """带类型注解的函数"""
    return f"你好, {name}! 你今年{age}岁。"

# 变量类型注解
username: str = "李四"
user_age: int = 28
user_scores: list[int] = [85, 90, 88]  # Python 3.9+语法

print(greet(username, user_age))

# 复杂类型注解
from typing import List, Dict, Optional, Union, Tuple

def process_data(
    data: Dict[str, Union[int, float]], 
    multiplier: Optional[float] = None
) -> List[float]:
    """处理数据的函数"""
    if multiplier is None:
        multiplier = 1.0
    
    return [value * multiplier for value in data.values()]

sample_data = {"math": 95, "english": 88.5, "physics": 92}
result = process_data(sample_data, 1.1)
print(f"处理后的数据: {result}")

# 2. Python 3.7+ 新特性
print("\n2. Python 3.7+ 新特性")
print("-" * 30)

# 数据类 (dataclasses)
from dataclasses import dataclass, field
from typing import List

@dataclass
class Student:
    """学生数据类"""
    name: str
    age: int
    grades: List[float] = field(default_factory=list)
    is_active: bool = True
    
    def average_grade(self) -> float:
        """计算平均成绩"""
        return sum(self.grades) / len(self.grades) if self.grades else 0.0
    
    def __post_init__(self):
        """初始化后处理"""
        if self.age < 0:
            raise ValueError("年龄不能为负数")

# 使用数据类
student1 = Student("王五", 20, [85, 90, 88])
student2 = Student("赵六", 22)

print(f"学生1: {student1}")
print(f"学生1平均成绩: {student1.average_grade():.1f}")
print(f"学生2: {student2}")

# 字典保持插入顺序（Python 3.7+）
print("\n字典保持插入顺序:")
ordered_dict = {}
for i, fruit in enumerate(["苹果", "香蕉", "橙子"]):
    ordered_dict[i] = fruit

print(f"有序字典: {ordered_dict}")
for key, value in ordered_dict.items():
    print(f"  {key}: {value}")

# 3. Python 3.8+ 新特性
print("\n3. Python 3.8+ 新特性")
print("-" * 30)

# 海象运算符 (Walrus Operator) :=
print("海象运算符示例:")

# 在if语句中使用
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
if (n := len(numbers)) > 5:
    print(f"列表长度 {n} 大于5")

# 在while循环中使用
print("输入处理（模拟）:")
inputs = ["hello", "world", "stop", "more"]
i = 0
while (user_input := inputs[i] if i < len(inputs) else "stop") != "stop":
    print(f"处理输入: {user_input}")
    i += 1

# 在列表推导式中使用
data = [1, 2, 3, 4, 5]
processed = [y for x in data if (y := x * 2) > 5]
print(f"处理后的数据: {processed}")

# 位置专用参数 (Positional-only parameters)
def divide(dividend, divisor, /, *, precision=2):
    """
    除法函数
    dividend, divisor: 位置专用参数
    precision: 关键字专用参数
    """
    result = dividend / divisor
    return round(result, precision)

print(f"位置专用参数示例: {divide(10, 3, precision=3)}")
# divide(dividend=10, divisor=3)  # 这会报错

# 4. Python 3.9+ 新特性
print("\n4. Python 3.9+ 新特性")
print("-" * 30)

# 字典合并运算符
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict3 = {"b": 20, "e": 5}

# 使用 | 运算符合并字典
merged = dict1 | dict2
print(f"字典合并: {dict1} | {dict2} = {merged}")

# 使用 |= 运算符更新字典
dict1 |= dict3
print(f"字典更新: dict1 |= dict3 = {dict1}")

# 改进的类型注解 (内置类型作为泛型)
def process_list(items: list[str]) -> dict[str, int]:
    """使用内置类型的泛型注解"""
    return {item: len(item) for item in items}

words = ["Python", "编程", "很有趣"]
word_lengths = process_list(words)
print(f"单词长度: {word_lengths}")

# 字符串方法改进
text = "  Python 编程教程  "
print(f"removeprefix: '{text.removeprefix('  Python')}'")
print(f"removesuffix: '{text.removesuffix('教程  ')}'")

# 5. Python 3.10+ 新特性
print("\n5. Python 3.10+ 新特性")
print("-" * 30)

# 结构化模式匹配 (match-case)
def handle_data(data):
    """使用模式匹配处理数据"""
    match data:
        case int() if data > 0:
            return f"正整数: {data}"
        case int() if data < 0:
            return f"负整数: {data}"
        case 0:
            return "零"
        case str() if len(data) > 10:
            return f"长字符串: {data[:10]}..."
        case str():
            return f"短字符串: {data}"
        case list() if len(data) == 0:
            return "空列表"
        case [x] if isinstance(x, int):
            return f"单元素整数列表: {x}"
        case [x, y]:
            return f"双元素列表: {x}, {y}"
        case {"name": str(name), "age": int(age)}:
            return f"人员信息: {name}, {age}岁"
        case _:
            return f"未知类型: {type(data)}"

# 测试模式匹配
test_cases = [
    42, -5, 0, "hello", "this is a long string",
    [], [10], [1, 2], {"name": "张三", "age": 25},
    {"other": "data"}, 3.14
]

print("模式匹配测试:")
for case in test_cases:
    result = handle_data(case)
    print(f"  {case} -> {result}")

# 更好的错误信息
print("\n更好的错误信息示例:")
try:
    # Python 3.10+ 提供更准确的错误位置
    data = {"users": [{"name": "张三"}, {"name": "李四"}]}
    result = data["users"][0]["nonexistent_key"]
except KeyError as e:
    print(f"KeyError: {e}")

# 6. Python 3.11+ 新特性
print("\n6. Python 3.11+ 新特性（如果支持）")
print("-" * 30)

# 异常组 (Exception Groups) - 需要Python 3.11+
if sys.version_info >= (3, 11):
    print("Python 3.11+ 特性可用")
    
    # 任务组示例（简化版）
    def demonstrate_exception_groups():
        errors = []
        
        try:
            int("not a number")
        except ValueError as e:
            errors.append(e)
        
        try:
            1 / 0
        except ZeroDivisionError as e:
            errors.append(e)
        
        if errors:
            print(f"捕获到多个错误: {errors}")
    
    demonstrate_exception_groups()
else:
    print("当前Python版本不支持3.11+特性")

# 7. 异步编程特性 (asyncio)
print("\n7. 异步编程特性")
print("-" * 30)

import asyncio
import time

async def async_task(name: str, duration: float) -> str:
    """异步任务示例"""
    print(f"任务 {name} 开始")
    await asyncio.sleep(duration)
    print(f"任务 {name} 完成")
    return f"任务 {name} 的结果"

async def run_async_tasks():
    """运行多个异步任务"""
    start_time = time.time()
    
    # 并发运行多个任务
    tasks = [
        async_task("A", 1),
        async_task("B", 2),
        async_task("C", 1.5)
    ]
    
    results = await asyncio.gather(*tasks)
    end_time = time.time()
    
    print(f"所有任务完成，耗时: {end_time - start_time:.2f}秒")
    return results

# 运行异步任务
print("异步任务演示:")
try:
    # 检查是否在Jupyter环境中
    get_ipython()
    # 在Jupyter中使用await
    import nest_asyncio
    nest_asyncio.apply()
    asyncio.run(run_async_tasks())
except NameError:
    # 在普通Python环境中
    asyncio.run(run_async_tasks())
except Exception as e:
    print(f"异步演示跳过: {e}")

# 8. 上下文管理器改进
print("\n8. 上下文管理器改进")
print("-" * 30)

from contextlib import asynccontextmanager, contextmanager

@contextmanager
def timer_context(name: str):
    """计时上下文管理器"""
    start = time.time()
    print(f"开始 {name}")
    try:
        yield
    finally:
        end = time.time()
        print(f"结束 {name}, 耗时: {end - start:.4f}秒")

# 使用上下文管理器
with timer_context("数据处理"):
    # 模拟一些工作
    time.sleep(0.1)
    sum(range(1000000))

# 9. 新的内置函数和方法
print("\n9. 新的内置函数和方法")
print("-" * 30)

# math.prod (Python 3.8+)
import math
numbers = [2, 3, 4, 5]
print(f"列表乘积: math.prod({numbers}) = {math.prod(numbers)}")

# statistics 模块改进
import statistics
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"数据: {data}")
print(f"众数: {statistics.mode(data) if len(set(data)) < len(data) else '无众数'}")
print(f"中位数: {statistics.median(data)}")
print(f"几何平均数: {statistics.geometric_mean(data):.2f}")

# 10. 实践练习：现代Python特性综合应用
print("\n10. 实践练习：现代Python特性综合应用")
print("-" * 50)

@dataclass
class Product:
    """产品数据类"""
    name: str
    price: float
    category: str
    stock: int = 0
    
    def __post_init__(self):
        if self.price < 0:
            raise ValueError("价格不能为负数")

class ShoppingCart:
    """购物车类，展示现代Python特性"""
    
    def __init__(self):
        self.items: Dict[str, Tuple[Product, int]] = {}
    
    def add_item(self, product: Product, quantity: int = 1) -> None:
        """添加商品到购物车"""
        if product.name in self.items:
            current_product, current_qty = self.items[product.name]
            self.items[product.name] = (current_product, current_qty + quantity)
        else:
            self.items[product.name] = (product, quantity)
    
    def get_total_price(self) -> float:
        """计算总价格，使用海象运算符"""
        return sum(
            product.price * qty 
            for product, qty in self.items.values()
        )
    
    def get_summary(self) -> str:
        """获取购物车摘要，使用f-string"""
        if not self.items:
            return "购物车为空"
        
        lines = [f"购物车内容:"]
        for product, qty in self.items.values():
            total = product.price * qty
            lines.append(f"  {product.name}: {qty}个 × ¥{product.price} = ¥{total:.2f}")
        
        total_price = self.get_total_price()
        lines.append(f"总计: ¥{total_price:.2f}")
        return "\n".join(lines)

# 创建产品
products = [
    Product("iPhone", 6999.0, "电子产品", 10),
    Product("MacBook", 12999.0, "电子产品", 5),
    Product("AirPods", 1999.0, "电子产品", 20)
]

# 创建购物车并添加商品
cart = ShoppingCart()
cart.add_item(products[0], 1)  # iPhone
cart.add_item(products[2], 2)  # AirPods x2

print("购物车示例:")
print(cart.get_summary())

# 使用模式匹配处理不同的购物车状态
def analyze_cart(cart: ShoppingCart) -> str:
    """分析购物车状态"""
    total = cart.get_total_price()
    item_count = sum(qty for _, qty in cart.items.values())
    
    match (total, item_count):
        case (t, _) if t > 10000:
            return "🎉 高价值购物车！"
        case (_, c) if c > 5:
            return "📦 商品较多的购物车"
        case (t, c) if t > 5000 and c <= 3:
            return "💎 精选商品购物车"
        case (0, 0):
            return "🛒 空购物车"
        case _:
            return "🛍️ 普通购物车"

cart_analysis = analyze_cart(cart)
print(f"购物车分析: {cart_analysis}")

# 使用类型注解的数据处理函数
def process_products(
    products: List[Product], 
    filter_category: Optional[str] = None,
    min_price: float = 0.0
) -> Dict[str, List[Product]]:
    """处理产品数据"""
    
    # 过滤产品
    filtered = [
        p for p in products 
        if (filter_category is None or p.category == filter_category)
        and p.price >= min_price
    ]
    
    # 按类别分组
    result: Dict[str, List[Product]] = {}
    for product in filtered:
        if product.category not in result:
            result[product.category] = []
        result[product.category].append(product)
    
    return result

# 处理产品数据
grouped_products = process_products(products, min_price=2000.0)
print(f"\n价格≥2000的产品分组:")
for category, prods in grouped_products.items():
    print(f"  {category}: {[p.name for p in prods]}")

print("\n" + "="*50)
print("Python3 新特性教程完成！")
print("="*50)
print(f"提示: 某些特性需要特定的Python版本才能使用")
print(f"当前版本: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
