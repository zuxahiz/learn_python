#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python算法教程 - 搜索算法大全

本文件包含各种经典搜索算法的Python实现，包括：
线性搜索、二分搜索、插值搜索、指数搜索、跳跃搜索等
并分析时间复杂度和适用场景
"""

import time
import random
import math
from typing import List, Optional, Tuple, Any, Callable

print("="*60)
print("Python搜索算法大全")
print("="*60)

# 装饰器：测量算法执行时间
def time_it(func: Callable) -> Callable:
    """测量函数执行时间的装饰器"""
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} 执行时间: {(end_time - start_time)*1000:.4f}ms")
        return result
    return wrapper

# 1. 线性搜索 - O(n)
@time_it
def linear_search(arr: List[int], target: int) -> Optional[int]:
    """
    线性搜索：逐个检查每个元素
    时间复杂度: O(n)
    空间复杂度: O(1)
    适用场景: 无序数组，小数据集
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return None

def linear_search_all(arr: List[int], target: int) -> List[int]:
    """线性搜索：找到所有匹配的索引"""
    indices = []
    for i in range(len(arr)):
        if arr[i] == target:
            indices.append(i)
    return indices

def linear_search_with_sentinel(arr: List[int], target: int) -> Optional[int]:
    """线性搜索：使用哨兵优化"""
    n = len(arr)
    if n == 0:
        return None
    
    # 保存最后一个元素
    last = arr[n-1]
    
    # 将目标值作为哨兵放在末尾
    arr[n-1] = target
    
    i = 0
    while arr[i] != target:
        i += 1
    
    # 恢复最后一个元素
    arr[n-1] = last
    
    # 如果在最后一个位置找到，且原值确实是目标值
    if i < n-1 or arr[n-1] == target:
        return i
    return None

# 2. 二分搜索 - O(log n)
@time_it
def binary_search(arr: List[int], target: int) -> Optional[int]:
    """
    二分搜索：在有序数组中搜索
    时间复杂度: O(log n)
    空间复杂度: O(1)
    前提条件: 数组必须有序
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2  # 避免溢出
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return None

def binary_search_recursive(arr: List[int], target: int, left: int = 0, right: int = None) -> Optional[int]:
    """二分搜索：递归版本"""
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return None
    
    mid = left + (right - left) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

def binary_search_leftmost(arr: List[int], target: int) -> Optional[int]:
    """二分搜索：找到最左边的匹配位置"""
    left, right = 0, len(arr)
    
    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    
    return left if left < len(arr) and arr[left] == target else None

def binary_search_rightmost(arr: List[int], target: int) -> Optional[int]:
    """二分搜索：找到最右边的匹配位置"""
    left, right = 0, len(arr)
    
    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid
    
    return left - 1 if left > 0 and arr[left - 1] == target else None

# 3. 插值搜索 - 平均O(log log n)
@time_it
def interpolation_search(arr: List[int], target: int) -> Optional[int]:
    """
    插值搜索：基于数据分布的搜索
    时间复杂度: 平均O(log log n)，最坏O(n)
    空间复杂度: O(1)
    适用场景: 均匀分布的有序数据
    """
    left, right = 0, len(arr) - 1
    
    while left <= right and target >= arr[left] and target <= arr[right]:
        # 如果只有一个元素
        if left == right:
            return left if arr[left] == target else None
        
        # 计算插值位置
        pos = left + ((target - arr[left]) * (right - left)) // (arr[right] - arr[left])
        
        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            left = pos + 1
        else:
            right = pos - 1
    
    return None

# 4. 指数搜索 - O(log n)
@time_it
def exponential_search(arr: List[int], target: int) -> Optional[int]:
    """
    指数搜索：先指数增长找范围，再二分搜索
    时间复杂度: O(log n)
    空间复杂度: O(1)
    适用场景: 无界或大数组
    """
    if not arr:
        return None
    
    # 如果第一个元素就是目标
    if arr[0] == target:
        return 0
    
    # 找到范围
    i = 1
    while i < len(arr) and arr[i] <= target:
        i *= 2
    
    # 在找到的范围内进行二分搜索
    left = i // 2
    right = min(i, len(arr) - 1)
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return None

# 5. 跳跃搜索 - O(√n)
@time_it
def jump_search(arr: List[int], target: int) -> Optional[int]:
    """
    跳跃搜索：固定步长跳跃，然后线性搜索
    时间复杂度: O(√n)
    空间复杂度: O(1)
    适用场景: 有序数组，介于线性和二分之间
    """
    n = len(arr)
    if n == 0:
        return None
    
    # 计算最优步长
    step = int(math.sqrt(n))
    prev = 0
    
    # 跳跃查找
    while arr[min(step, n) - 1] < target:
        prev = step
        step += int(math.sqrt(n))
        if prev >= n:
            return None
    
    # 线性搜索
    while arr[prev] < target:
        prev += 1
        if prev == min(step, n):
            return None
    
    if arr[prev] == target:
        return prev
    
    return None

# 6. 斐波那契搜索 - O(log n)
@time_it
def fibonacci_search(arr: List[int], target: int) -> Optional[int]:
    """
    斐波那契搜索：使用斐波那契数列分割数组
    时间复杂度: O(log n)
    空间复杂度: O(1)
    适用场景: 有序数组，不需要除法运算
    """
    n = len(arr)
    if n == 0:
        return None
    
    # 生成斐波那契数列
    fib_m2 = 0  # (m-2)th Fibonacci number
    fib_m1 = 1  # (m-1)th Fibonacci number
    fib_m = fib_m2 + fib_m1  # mth Fibonacci number
    
    # 找到最小的斐波那契数 >= n
    while fib_m < n:
        fib_m2 = fib_m1
        fib_m1 = fib_m
        fib_m = fib_m2 + fib_m1
    
    # 初始化偏移量
    offset = -1
    
    # 当还有要检查的元素时
    while fib_m > 1:
        # 检查fib_m2是否为有效位置
        i = min(offset + fib_m2, n - 1)
        
        if arr[i] < target:
            fib_m = fib_m1
            fib_m1 = fib_m2
            fib_m2 = fib_m - fib_m1
            offset = i
        elif arr[i] > target:
            fib_m = fib_m2
            fib_m1 = fib_m1 - fib_m2
            fib_m2 = fib_m - fib_m1
        else:
            return i
    
    # 检查最后一个元素
    if fib_m1 and offset + 1 < n and arr[offset + 1] == target:
        return offset + 1
    
    return None

# 7. 三元搜索 - O(log₃ n)
@time_it
def ternary_search(arr: List[int], target: int) -> Optional[int]:
    """
    三元搜索：将数组分成三部分进行搜索
    时间复杂度: O(log₃ n)
    空间复杂度: O(1)
    适用场景: 有序数组
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        # 计算两个分割点
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3
        
        if arr[mid1] == target:
            return mid1
        if arr[mid2] == target:
            return mid2
        
        # 确定搜索范围
        if target < arr[mid1]:
            right = mid1 - 1
        elif target > arr[mid2]:
            left = mid2 + 1
        else:
            left = mid1 + 1
            right = mid2 - 1
    
    return None

# 8. 搜索算法测试和比较
print("\n搜索算法性能测试:")
print("-" * 40)

def generate_test_data(size: int) -> Tuple[List[int], int]:
    """生成测试数据"""
    # 生成有序数组
    arr = sorted(random.sample(range(size * 2), size))
    # 随机选择一个目标值
    target = arr[random.randint(0, len(arr) - 1)]
    return arr, target

def test_search_algorithms():
    """测试搜索算法"""
    sizes = [1000, 5000, 10000]
    algorithms = [
        ("线性搜索", linear_search),
        ("二分搜索", binary_search),
        ("插值搜索", interpolation_search),
        ("指数搜索", exponential_search),
        ("跳跃搜索", jump_search),
        ("斐波那契搜索", fibonacci_search),
        ("三元搜索", ternary_search)
    ]
    
    for size in sizes:
        print(f"\n数据规模: {size}")
        print("-" * 30)
        
        # 生成测试数据
        arr, target = generate_test_data(size)
        
        for name, algorithm in algorithms:
            try:
                # 对于线性搜索，在大数据量时跳过
                if size > 5000 and name == "线性搜索":
                    print(f"{name}: 跳过（数据量过大）")
                    continue
                
                result = algorithm(arr, target)
                
                # 验证结果
                if result is not None and arr[result] == target:
                    print(f"✓ {name}: 找到目标值")
                elif result is None:
                    # 二次验证
                    if target in arr:
                        print(f"✗ {name}: 搜索失败")
                    else:
                        print(f"✓ {name}: 正确返回None")
                else:
                    print(f"✗ {name}: 结果错误")
                    
            except Exception as e:
                print(f"✗ {name}: 发生错误 - {e}")

test_search_algorithms()

# 9. 特殊搜索算法
print("\n9. 特殊搜索算法")
print("-" * 40)

def search_in_rotated_array(arr: List[int], target: int) -> Optional[int]:
    """
    在旋转有序数组中搜索
    例如：[4,5,6,7,0,1,2] 是 [0,1,2,4,5,6,7] 的旋转
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            return mid
        
        # 判断左半部分是否有序
        if arr[left] <= arr[mid]:
            # 左半部分有序
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            # 右半部分有序
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return None

def search_2d_matrix(matrix: List[List[int]], target: int) -> bool:
    """
    在二维有序矩阵中搜索
    每行从左到右递增，每列从上到下递增
    """
    if not matrix or not matrix[0]:
        return False
    
    rows, cols = len(matrix), len(matrix[0])
    row, col = 0, cols - 1
    
    while row < rows and col >= 0:
        if matrix[row][col] == target:
            return True
        elif matrix[row][col] > target:
            col -= 1
        else:
            row += 1
    
    return False

def find_peak_element(arr: List[int]) -> int:
    """
    找到峰值元素（比相邻元素都大的元素）
    """
    left, right = 0, len(arr) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        
        if arr[mid] > arr[mid + 1]:
            right = mid
        else:
            left = mid + 1
    
    return left

# 测试特殊搜索算法
print("特殊搜索算法测试:")

# 旋转数组搜索
rotated_array = [4, 5, 6, 7, 0, 1, 2]
target = 0
result = search_in_rotated_array(rotated_array, target)
print(f"旋转数组 {rotated_array} 中搜索 {target}: 索引 {result}")

# 二维矩阵搜索
matrix = [
    [1,  4,  7,  11],
    [2,  5,  8,  12],
    [3,  6,  9,  16],
    [10, 13, 14, 17]
]
target = 5
result = search_2d_matrix(matrix, target)
print(f"二维矩阵中搜索 {target}: {'找到' if result else '未找到'}")

# 峰值搜索
peak_array = [1, 2, 3, 1]
peak_index = find_peak_element(peak_array)
print(f"数组 {peak_array} 的峰值索引: {peak_index}，峰值: {peak_array[peak_index]}")

# 10. 搜索算法应用实例
print("\n10. 搜索算法应用实例")
print("-" * 40)

class PhoneBook:
    """电话簿应用：展示搜索算法的实际应用"""
    
    def __init__(self):
        self.contacts = []
    
    def add_contact(self, name: str, phone: str):
        """添加联系人（保持名字有序）"""
        contact = (name, phone)
        
        # 使用二分搜索找到插入位置
        left, right = 0, len(self.contacts)
        while left < right:
            mid = (left + right) // 2
            if self.contacts[mid][0] < name:
                left = mid + 1
            else:
                right = mid
        
        self.contacts.insert(left, contact)
    
    def search_by_name(self, name: str) -> Optional[str]:
        """按姓名搜索电话号码"""
        left, right = 0, len(self.contacts) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if self.contacts[mid][0] == name:
                return self.contacts[mid][1]
            elif self.contacts[mid][0] < name:
                left = mid + 1
            else:
                right = mid - 1
        
        return None
    
    def search_by_prefix(self, prefix: str) -> List[Tuple[str, str]]:
        """按姓名前缀搜索"""
        results = []
        for name, phone in self.contacts:
            if name.startswith(prefix):
                results.append((name, phone))
        return results
    
    def fuzzy_search(self, query: str) -> List[Tuple[str, str]]:
        """模糊搜索"""
        results = []
        query_lower = query.lower()
        for name, phone in self.contacts:
            if query_lower in name.lower():
                results.append((name, phone))
        return results

# 测试电话簿应用
print("电话簿搜索示例:")
phonebook = PhoneBook()

# 添加联系人
contacts = [
    ("Alice", "123-456-7890"),
    ("Bob", "234-567-8901"),
    ("Charlie", "345-678-9012"),
    ("David", "456-789-0123"),
    ("Eve", "567-890-1234")
]

for name, phone in contacts:
    phonebook.add_contact(name, phone)

# 精确搜索
name = "Charlie"
phone = phonebook.search_by_name(name)
print(f"搜索 '{name}': {phone if phone else '未找到'}")

# 前缀搜索
prefix = "D"
results = phonebook.search_by_prefix(prefix)
print(f"前缀 '{prefix}' 搜索结果: {results}")

# 模糊搜索
query = "li"
results = phonebook.fuzzy_search(query)
print(f"模糊搜索 '{query}': {results}")

# 11. 搜索算法选择指南
print("\n11. 搜索算法选择指南")
print("-" * 40)

algorithm_guide = {
    "无序小数组 (n < 100)": {
        "推荐": "线性搜索",
        "理由": "实现简单，性能差异不大"
    },
    "有序数组": {
        "推荐": "二分搜索",
        "理由": "O(log n)时间复杂度，最常用"
    },
    "均匀分布数据": {
        "推荐": "插值搜索",
        "理由": "平均性能优于二分搜索"
    },
    "无界或超大数组": {
        "推荐": "指数搜索",
        "理由": "不需要知道数组大小"
    },
    "固定步长访问": {
        "推荐": "跳跃搜索",
        "理由": "介于线性和二分之间"
    },
    "避免除法运算": {
        "推荐": "斐波那契搜索",
        "理由": "只使用加法和减法"
    }
}

print("搜索算法选择指南:")
for scenario, info in algorithm_guide.items():
    print(f"\n📊 {scenario}:")
    print(f"   推荐算法: {info['推荐']}")
    print(f"   选择理由: {info['理由']}")

print("\n" + "="*60)
print("搜索算法教程完成！")
print("="*60)

print("\n🎯 关键要点:")
print("  - 二分搜索是最常用的搜索算法")
print("  - 数据预处理（排序）能大幅提升搜索效率")
print("  - 插值搜索适用于均匀分布的数据")
print("  - 线性搜索简单但效率低，适合小数据集")
print("  - 选择算法要考虑数据特征和使用场景")
print("  - 实际应用中要平衡时间、空间和实现复杂度")
