#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python性能优化实战教程

本文件通过具体的代码示例展示Python性能优化技巧，
包括：算法优化、内置函数使用、数据结构选择、
缓存机制、并行处理等
"""

import time
import sys
import functools
from collections import defaultdict, Counter, deque
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import multiprocessing

print("="*60)
print("Python性能优化实战教程")
print("="*60)

# 性能测试装饰器
def timing_decorator(func):
    """测量函数执行时间的装饰器"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"  {func.__name__}: {(end_time - start_time)*1000:.2f}ms")
        return result
    return wrapper

# 1. 算法复杂度优化
print("\n1. 算法复杂度优化")
print("-" * 40)

# 低效的O(n²)算法
@timing_decorator
def find_duplicates_slow(lst):
    """查找重复元素 - O(n²)算法"""
    duplicates = []
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j] and lst[i] not in duplicates:
                duplicates.append(lst[i])
    return duplicates

# 高效的O(n)算法
@timing_decorator
def find_duplicates_fast(lst):
    """查找重复元素 - O(n)算法"""
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return list(duplicates)

# 测试数据
test_data = list(range(1000)) + list(range(500))  # 包含重复元素
print(f"测试数据长度: {len(test_data)}")

print("性能对比:")
result1 = find_duplicates_slow(test_data)
result2 = find_duplicates_fast(test_data)
print(f"结果一致: {set(result1) == set(result2)}")

# 2. 内置函数 vs 自实现
print("\n2. 内置函数 vs 自实现")
print("-" * 40)

# 自实现求和
@timing_decorator
def manual_sum(numbers):
    """手动实现求和"""
    total = 0
    for num in numbers:
        total += num
    return total

# 内置函数求和
@timing_decorator
def builtin_sum(numbers):
    """使用内置sum函数"""
    return sum(numbers)

# 测试数据
large_numbers = list(range(100000))
print(f"测试数据长度: {len(large_numbers)}")

print("求和性能对比:")
manual_result = manual_sum(large_numbers)
builtin_result = builtin_sum(large_numbers)
print(f"结果一致: {manual_result == builtin_result}")

# 3. 数据结构选择优化
print("\n3. 数据结构选择优化")
print("-" * 40)

# 列表查找 vs 集合查找
@timing_decorator
def list_lookup(data_list, target):
    """在列表中查找元素"""
    return target in data_list

@timing_decorator
def set_lookup(data_set, target):
    """在集合中查找元素"""
    return target in data_set

# 测试数据
test_list = list(range(10000))
test_set = set(test_list)
target = 9999

print("查找性能对比:")
list_result = list_lookup(test_list, target)
set_result = set_lookup(test_set, target)
print(f"结果一致: {list_result == set_result}")

# 字典 vs 多重if判断
@timing_decorator
def multiple_if_lookup(key):
    """多重if判断"""
    if key == 'a':
        return 1
    elif key == 'b':
        return 2
    elif key == 'c':
        return 3
    elif key == 'd':
        return 4
    elif key == 'e':
        return 5
    else:
        return 0

@timing_decorator
def dict_lookup(mapping, key):
    """字典查找"""
    return mapping.get(key, 0)

# 测试字典查找
mapping = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
test_keys = ['a', 'b', 'c', 'd', 'e'] * 10000

print("\n条件判断 vs 字典查找:")
for _ in range(1000):
    for key in test_keys[:100]:
        multiple_if_lookup(key)

for _ in range(1000):
    for key in test_keys[:100]:
        dict_lookup(mapping, key)

# 4. 列表推导式 vs 循环
print("\n4. 列表推导式 vs 循环")
print("-" * 40)

@timing_decorator
def traditional_loop(n):
    """传统循环"""
    result = []
    for i in range(n):
        if i % 2 == 0:
            result.append(i**2)
    return result

@timing_decorator
def list_comprehension(n):
    """列表推导式"""
    return [i**2 for i in range(n) if i % 2 == 0]

@timing_decorator
def generator_expression(n):
    """生成器表达式"""
    return list(i**2 for i in range(n) if i % 2 == 0)

n = 50000
print(f"生成{n//2}个偶数的平方:")
result1 = traditional_loop(n)
result2 = list_comprehension(n)
result3 = generator_expression(n)
print(f"结果一致: {result1 == result2 == result3}")

# 5. 字符串操作优化
print("\n5. 字符串操作优化")
print("-" * 40)

@timing_decorator
def string_concatenation_slow(strings):
    """低效的字符串拼接"""
    result = ""
    for s in strings:
        result += s
    return result

@timing_decorator
def string_concatenation_fast(strings):
    """高效的字符串拼接"""
    return "".join(strings)

# 测试字符串拼接
test_strings = ["Hello"] * 10000
print(f"拼接{len(test_strings)}个字符串:")
slow_result = string_concatenation_slow(test_strings)
fast_result = string_concatenation_fast(test_strings)
print(f"结果一致: {slow_result == fast_result}")

# 6. 缓存和记忆化
print("\n6. 缓存和记忆化")
print("-" * 40)

# 不使用缓存的斐波那契
@timing_decorator
def fibonacci_no_cache(n):
    """不使用缓存的斐波那契"""
    if n <= 1:
        return n
    return fibonacci_no_cache(n-1) + fibonacci_no_cache(n-2)

# 使用lru_cache的斐波那契
@functools.lru_cache(maxsize=None)
def fibonacci_cached(n):
    """使用缓存的斐波那契"""
    if n <= 1:
        return n
    return fibonacci_cached(n-1) + fibonacci_cached(n-2)

@timing_decorator
def test_fibonacci_cached(n):
    """测试缓存版本"""
    return fibonacci_cached(n)

# 手动缓存实现
_fib_cache = {}
def fibonacci_manual_cache(n):
    """手动缓存实现"""
    if n in _fib_cache:
        return _fib_cache[n]
    
    if n <= 1:
        result = n
    else:
        result = fibonacci_manual_cache(n-1) + fibonacci_manual_cache(n-2)
    
    _fib_cache[n] = result
    return result

@timing_decorator
def test_fibonacci_manual_cache(n):
    """测试手动缓存版本"""
    return fibonacci_manual_cache(n)

print("斐波那契数列性能对比 (n=30):")
try:
    result1 = fibonacci_no_cache(30)
    print(f"  无缓存结果: {result1}")
except:
    print("  无缓存版本太慢，跳过")

result2 = test_fibonacci_cached(30)
print(f"  lru_cache结果: {result2}")

result3 = test_fibonacci_manual_cache(30)
print(f"  手动缓存结果: {result3}")

# 7. 生成器优化内存使用
print("\n7. 生成器优化内存使用")
print("-" * 40)

def memory_usage_demo():
    """内存使用演示"""
    
    # 列表方式 - 占用大量内存
    def create_large_list(n):
        return [i**2 for i in range(n)]
    
    # 生成器方式 - 节省内存
    def create_large_generator(n):
        return (i**2 for i in range(n))
    
    n = 1000000
    
    # 测试内存使用
    import psutil
    import os
    
    process = psutil.Process(os.getpid())
    
    # 基准内存
    baseline_memory = process.memory_info().rss / 1024 / 1024
    
    # 列表方式
    large_list = create_large_list(n)
    list_memory = process.memory_info().rss / 1024 / 1024
    
    del large_list  # 释放内存
    
    # 生成器方式
    large_gen = create_large_generator(n)
    gen_memory = process.memory_info().rss / 1024 / 1024
    
    print(f"内存使用对比 (n={n}):")
    print(f"  基准内存: {baseline_memory:.1f}MB")
    print(f"  列表内存: {list_memory:.1f}MB (增加 {list_memory-baseline_memory:.1f}MB)")
    print(f"  生成器内存: {gen_memory:.1f}MB (增加 {gen_memory-baseline_memory:.1f}MB)")
    
    # 使用生成器
    total = sum(x for x in large_gen if x % 2 == 0)
    print(f"  生成器计算结果: {total}")

try:
    memory_usage_demo()
except ImportError:
    print("psutil未安装，跳过内存使用演示")
    print("生成器 vs 列表:")
    print("  - 生成器: 懒加载，节省内存")
    print("  - 列表: 立即创建，占用内存")

# 8. 并行处理
print("\n8. 并行处理")
print("-" * 40)

def cpu_intensive_task(n):
    """CPU密集型任务"""
    total = 0
    for i in range(n):
        total += i ** 2
    return total

@timing_decorator
def sequential_processing():
    """顺序处理"""
    tasks = [1000000] * 4
    results = [cpu_intensive_task(task) for task in tasks]
    return results

@timing_decorator
def parallel_processing():
    """并行处理"""
    tasks = [1000000] * 4
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(cpu_intensive_task, tasks))
    return results

print(f"CPU核心数: {multiprocessing.cpu_count()}")
print("CPU密集型任务性能对比:")

try:
    seq_result = sequential_processing()
    par_result = parallel_processing()
    print(f"结果一致: {seq_result == par_result}")
except:
    print("并行处理可能在某些环境中不可用")

# 9. 常用优化技巧
print("\n9. 常用优化技巧")
print("-" * 40)

# 技巧1: 使用locals()减少属性查找
class OptimizationDemo:
    def __init__(self):
        self.data = list(range(1000))
    
    @timing_decorator
    def slow_method(self):
        """频繁的属性查找"""
        total = 0
        for i in range(len(self.data)):
            total += self.data[i]
        return total
    
    @timing_decorator
    def fast_method(self):
        """减少属性查找"""
        data = self.data  # 本地变量
        total = 0
        for item in data:
            total += item
        return total

demo = OptimizationDemo()
print("属性查找优化:")
slow_result = demo.slow_method()
fast_result = demo.fast_method()
print(f"结果一致: {slow_result == fast_result}")

# 技巧2: 使用集合操作
@timing_decorator
def set_operations_slow(list1, list2):
    """低效的集合操作"""
    intersection = []
    for item in list1:
        if item in list2 and item not in intersection:
            intersection.append(item)
    return intersection

@timing_decorator
def set_operations_fast(list1, list2):
    """高效的集合操作"""
    return list(set(list1) & set(list2))

list1 = list(range(1000))
list2 = list(range(500, 1500))

print("\n集合操作优化:")
slow_set_result = set_operations_slow(list1, list2)
fast_set_result = set_operations_fast(list1, list2)
print(f"结果元素数量一致: {len(slow_set_result) == len(fast_set_result)}")

# 10. 性能分析工具
print("\n10. 性能分析工具")
print("-" * 40)

import cProfile
import pstats
from io import StringIO

def profile_function():
    """被分析的函数"""
    # 模拟一些计算
    data = [i**2 for i in range(10000)]
    result = sum(x for x in data if x % 2 == 0)
    return result

# 使用cProfile进行性能分析
print("使用cProfile进行性能分析:")
pr = cProfile.Profile()
pr.enable()
result = profile_function()
pr.disable()

# 输出分析结果
s = StringIO()
ps = pstats.Stats(pr, stream=s).sort_stats('cumulative')
ps.print_stats(5)  # 只显示前5个函数
print(s.getvalue())

# 11. 内存优化技巧
print("\n11. 内存优化技巧")
print("-" * 40)

# 使用__slots__减少内存使用
class RegularClass:
    """普通类"""
    def __init__(self, x, y):
        self.x = x
        self.y = y

class SlottedClass:
    """使用__slots__的类"""
    __slots__ = ['x', 'y']
    
    def __init__(self, x, y):
        self.x = x
        self.y = y

# 比较内存使用
import sys

regular_obj = RegularClass(1, 2)
slotted_obj = SlottedClass(1, 2)

print("内存使用对比:")
print(f"  普通类对象: {sys.getsizeof(regular_obj)} bytes")
print(f"  __slots__类对象: {sys.getsizeof(slotted_obj)} bytes")

# 使用array模块进行数值计算
import array

python_list = [1, 2, 3, 4, 5] * 1000
array_obj = array.array('i', python_list)

print(f"\n数值存储对比:")
print(f"  Python列表: {sys.getsizeof(python_list)} bytes")
print(f"  array对象: {sys.getsizeof(array_obj)} bytes")
print(f"  节省内存: {((sys.getsizeof(python_list) - sys.getsizeof(array_obj)) / sys.getsizeof(python_list) * 100):.1f}%")

# 12. 实际优化案例
print("\n12. 实际优化案例")
print("-" * 40)

# 案例：优化数据处理管道
def process_data_slow(data):
    """低效的数据处理"""
    result = []
    for item in data:
        if item > 0:
            transformed = item ** 2
            if transformed % 2 == 0:
                result.append(transformed)
    return result

def process_data_fast(data):
    """优化的数据处理"""
    return [x**2 for x in data if x > 0 and (x**2) % 2 == 0]

# 更进一步的优化
def process_data_fastest(data):
    """最优化的数据处理"""
    # 预先计算条件，减少重复计算
    return [x*x for x in data if x > 0 and x % 2 == 0]

# 测试数据处理优化
test_data = list(range(-1000, 1001))

print("数据处理管道优化:")
with timing_decorator(lambda: process_data_slow(test_data))() as slow_result:
    pass

with timing_decorator(lambda: process_data_fast(test_data))() as fast_result:
    pass

with timing_decorator(lambda: process_data_fastest(test_data))() as fastest_result:
    pass

print(f"结果一致: {len(set([len(slow_result), len(fast_result), len(fastest_result)])) == 1}")

# 13. 性能优化总结
print("\n13. 性能优化总结")
print("-" * 40)

optimization_tips = [
    "🔍 首先分析瓶颈，避免过早优化",
    "📊 选择合适的算法和数据结构",
    "🏗️ 使用内置函数和库函数",
    "🔄 利用列表推导式和生成器",
    "💾 实现缓存机制减少重复计算",
    "⚡ 使用集合和字典优化查找",
    "🧵 考虑并行处理CPU密集型任务",
    "💡 减少函数调用和属性查找",
    "🎯 针对具体场景进行优化",
    "📈 持续监控和分析性能"
]

print("Python性能优化最佳实践:")
for tip in optimization_tips:
    print(f"  {tip}")

print("\n" + "="*60)
print("Python性能优化教程完成！")
print("="*60)

print("\n🚀 关键要点:")
print("  - 算法优化比代码优化更重要")
print("  - 内置函数通常比自实现更快")
print("  - 合适的数据结构能显著提升性能")
print("  - 缓存机制对重复计算很有效")
print("  - 生成器能有效节省内存")
print("  - 并行处理适合CPU密集型任务")
print("  - 性能分析工具帮助找到瓶颈")
print("  - 实际测量比理论分析更可靠")
