#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python算法教程 - 排序算法大全

本文件包含各种经典排序算法的Python实现，包括：
冒泡排序、选择排序、插入排序、快速排序、归并排序、堆排序等
并分析时间复杂度和适用场景
"""

import time
import random
from typing import List, Callable
import matplotlib.pyplot as plt

print("="*60)
print("Python排序算法大全")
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

# 1. 冒泡排序 - O(n²)
@time_it
def bubble_sort(arr: List[int]) -> List[int]:
    """
    冒泡排序：重复地走访数列，比较相邻元素并交换
    时间复杂度: O(n²)
    空间复杂度: O(1)
    稳定性: 稳定
    """
    n = len(arr)
    arr = arr.copy()  # 不修改原数组
    
    for i in range(n):
        # 设置提前结束标志
        swapped = False
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # 如果没有交换，数组已经有序
        if not swapped:
            break
    
    return arr

# 2. 选择排序 - O(n²)
@time_it
def selection_sort(arr: List[int]) -> List[int]:
    """
    选择排序：每次选择最小元素放到已排序部分的末尾
    时间复杂度: O(n²)
    空间复杂度: O(1)
    稳定性: 不稳定
    """
    n = len(arr)
    arr = arr.copy()
    
    for i in range(n):
        # 找到剩余元素中的最小值
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # 交换元素
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr

# 3. 插入排序 - O(n²)
@time_it
def insertion_sort(arr: List[int]) -> List[int]:
    """
    插入排序：将每个元素插入到已排序部分的正确位置
    时间复杂度: O(n²) 最好情况O(n)
    空间复杂度: O(1)
    稳定性: 稳定
    """
    arr = arr.copy()
    
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # 将key插入到正确位置
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    
    return arr

# 4. 快速排序 - 平均O(n log n)
@time_it
def quick_sort(arr: List[int]) -> List[int]:
    """
    快速排序：选择基准元素，分割数组后递归排序
    时间复杂度: 平均O(n log n) 最坏O(n²)
    空间复杂度: O(log n)
    稳定性: 不稳定
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

# 5. 归并排序 - O(n log n)
@time_it
def merge_sort(arr: List[int]) -> List[int]:
    """
    归并排序：分治法，将数组分成两半分别排序后合并
    时间复杂度: O(n log n)
    空间复杂度: O(n)
    稳定性: 稳定
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left: List[int], right: List[int]) -> List[int]:
    """合并两个有序数组"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # 添加剩余元素
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

# 6. 堆排序 - O(n log n)
@time_it
def heap_sort(arr: List[int]) -> List[int]:
    """
    堆排序：使用堆数据结构进行排序
    时间复杂度: O(n log n)
    空间复杂度: O(1)
    稳定性: 不稳定
    """
    arr = arr.copy()
    n = len(arr)
    
    # 构建最大堆
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # 逐个提取元素
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    
    return arr

def heapify(arr: List[int], n: int, i: int):
    """调整堆结构"""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

# 7. 计数排序 - O(n + k)
@time_it
def counting_sort(arr: List[int]) -> List[int]:
    """
    计数排序：适用于范围较小的整数排序
    时间复杂度: O(n + k) k为数值范围
    空间复杂度: O(k)
    稳定性: 稳定
    """
    if not arr:
        return arr
    
    max_val = max(arr)
    min_val = min(arr)
    range_val = max_val - min_val + 1
    
    # 计数数组
    count = [0] * range_val
    
    # 统计每个元素的出现次数
    for num in arr:
        count[num - min_val] += 1
    
    # 重构数组
    result = []
    for i, cnt in enumerate(count):
        result.extend([i + min_val] * cnt)
    
    return result

# 8. 基数排序 - O(d(n + k))
@time_it
def radix_sort(arr: List[int]) -> List[int]:
    """
    基数排序：按位数排序，适用于整数
    时间复杂度: O(d(n + k)) d为位数
    空间复杂度: O(n + k)
    稳定性: 稳定
    """
    if not arr:
        return arr
    
    max_val = max(arr)
    exp = 1
    
    while max_val // exp > 0:
        arr = counting_sort_for_radix(arr, exp)
        exp *= 10
    
    return arr

def counting_sort_for_radix(arr: List[int], exp: int) -> List[int]:
    """基数排序的计数排序版本"""
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    
    # 统计每个数字出现的次数
    for num in arr:
        count[(num // exp) % 10] += 1
    
    # 计算累积计数
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    # 构建输出数组
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1
    
    return output

# 9. Python内置排序（Timsort）
@time_it
def python_sort(arr: List[int]) -> List[int]:
    """
    Python内置排序（Timsort）：混合稳定排序算法
    时间复杂度: O(n log n)
    空间复杂度: O(n)
    稳定性: 稳定
    """
    return sorted(arr)

# 10. 排序算法比较和测试
def test_sorting_algorithms():
    """测试所有排序算法"""
    print("\n" + "="*60)
    print("排序算法性能测试")
    print("="*60)
    
    # 测试数据
    test_sizes = [100, 500, 1000]
    
    algorithms = [
        ("冒泡排序", bubble_sort),
        ("选择排序", selection_sort),
        ("插入排序", insertion_sort),
        ("快速排序", quick_sort),
        ("归并排序", merge_sort),
        ("堆排序", heap_sort),
        ("计数排序", counting_sort),
        ("基数排序", radix_sort),
        ("Python内置", python_sort)
    ]
    
    for size in test_sizes:
        print(f"\n测试数据大小: {size}")
        print("-" * 40)
        
        # 生成随机测试数据
        test_data = [random.randint(1, 1000) for _ in range(size)]
        
        for name, algorithm in algorithms:
            try:
                # 对于大数据量，跳过O(n²)算法
                if size > 500 and name in ["冒泡排序", "选择排序"]:
                    print(f"{name}: 跳过（数据量过大）")
                    continue
                
                result = algorithm(test_data)
                
                # 验证排序正确性
                if result == sorted(test_data):
                    print(f"✓ {name}: 排序正确")
                else:
                    print(f"✗ {name}: 排序错误")
                    
            except Exception as e:
                print(f"✗ {name}: 发生错误 - {e}")

# 11. 特殊情况测试
def test_edge_cases():
    """测试边界情况"""
    print("\n" + "="*40)
    print("边界情况测试")
    print("="*40)
    
    test_cases = [
        ("空数组", []),
        ("单元素", [42]),
        ("已排序", [1, 2, 3, 4, 5]),
        ("逆序", [5, 4, 3, 2, 1]),
        ("重复元素", [3, 1, 4, 1, 5, 9, 2, 6, 3]),
        ("大量重复", [1] * 10 + [2] * 10 + [3] * 10)
    ]
    
    algorithms = [quick_sort, merge_sort, heap_sort]
    
    for case_name, test_data in test_cases:
        print(f"\n测试用例: {case_name}")
        for algorithm in algorithms:
            result = algorithm(test_data)
            expected = sorted(test_data)
            status = "✓" if result == expected else "✗"
            print(f"  {status} {algorithm.__name__}: {result[:5]}{'...' if len(result) > 5 else ''}")

# 12. 排序算法选择指南
def sorting_guide():
    """排序算法选择指南"""
    print("\n" + "="*60)
    print("排序算法选择指南")
    print("="*60)
    
    guide = {
        "小数据量 (n < 50)": {
            "推荐": "插入排序",
            "原因": "简单实现，对于小数据量效率高"
        },
        "中等数据量 (50 < n < 10000)": {
            "推荐": "快速排序或归并排序",
            "原因": "O(n log n)复杂度，性能稳定"
        },
        "大数据量 (n > 10000)": {
            "推荐": "Python内置sorted()或堆排序",
            "原因": "高度优化的实现，内存效率高"
        },
        "需要稳定排序": {
            "推荐": "归并排序或Python内置sorted()",
            "原因": "保持相等元素的相对顺序"
        },
        "内存受限": {
            "推荐": "堆排序或快速排序",
            "原因": "O(1)或O(log n)空间复杂度"
        },
        "整数且范围小": {
            "推荐": "计数排序或基数排序",
            "原因": "可以达到O(n)时间复杂度"
        },
        "部分有序数据": {
            "推荐": "插入排序或Timsort",
            "原因": "能够利用已有的有序性"
        }
    }
    
    for scenario, info in guide.items():
        print(f"\n📊 {scenario}:")
        print(f"   推荐算法: {info['推荐']}")
        print(f"   选择理由: {info['原因']}")

# 13. 实际应用示例
def practical_examples():
    """实际应用示例"""
    print("\n" + "="*60)
    print("实际应用示例")
    print("="*60)
    
    # 示例1: 学生成绩排序
    print("\n1. 学生成绩排序")
    print("-" * 30)
    
    students = [
        {"name": "张三", "score": 85},
        {"name": "李四", "score": 92},
        {"name": "王五", "score": 78},
        {"name": "赵六", "score": 96}
    ]
    
    # 按成绩排序
    sorted_students = sorted(students, key=lambda x: x["score"], reverse=True)
    print("按成绩排序（从高到低）:")
    for student in sorted_students:
        print(f"  {student['name']}: {student['score']}")
    
    # 示例2: 多字段排序
    print("\n2. 多字段排序")
    print("-" * 30)
    
    employees = [
        {"name": "张三", "dept": "技术部", "salary": 8000},
        {"name": "李四", "dept": "销售部", "salary": 9000},
        {"name": "王五", "dept": "技术部", "salary": 9500},
        {"name": "赵六", "dept": "销售部", "salary": 8500}
    ]
    
    # 先按部门，再按薪资排序
    sorted_employees = sorted(employees, key=lambda x: (x["dept"], -x["salary"]))
    print("按部门和薪资排序:")
    for emp in sorted_employees:
        print(f"  {emp['name']} - {emp['dept']} - ¥{emp['salary']}")
    
    # 示例3: 自定义比较函数
    print("\n3. 自定义比较函数")
    print("-" * 30)
    
    from functools import cmp_to_key
    
    def custom_compare(x, y):
        """自定义比较：偶数优先，然后按大小"""
        if x % 2 != y % 2:
            return -1 if x % 2 == 0 else 1
        return x - y
    
    numbers = [1, 4, 3, 8, 5, 2, 7, 6]
    sorted_numbers = sorted(numbers, key=cmp_to_key(custom_compare))
    print(f"原数组: {numbers}")
    print(f"偶数优先排序: {sorted_numbers}")

# 主程序
if __name__ == "__main__":
    print("Python排序算法教程")
    print("本程序演示各种排序算法的实现和性能比较\n")
    
    # 运行测试
    test_sorting_algorithms()
    test_edge_cases()
    sorting_guide()
    practical_examples()
    
    print("\n" + "="*60)
    print("排序算法教程完成！")
    print("="*60)
    print("💡 提示:")
    print("- 对于实际项目，推荐使用Python内置的sorted()函数")
    print("- 理解不同算法的特点有助于选择最适合的方案")
    print("- 时间复杂度分析是算法选择的重要依据")
    print("- 稳定性在某些场景下很重要（如多字段排序）")
