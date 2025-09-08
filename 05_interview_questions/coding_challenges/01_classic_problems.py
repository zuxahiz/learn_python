#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
经典编程问题面试题

本文件包含面试中常见的经典编程问题，涵盖：
字符串操作、数组算法、递归问题、动态规划、数学题等
"""

import time
import random
from collections import defaultdict, deque, Counter
from functools import lru_cache
import heapq

print("="*70)
print("经典编程问题面试题")
print("="*70)

# ============================================================================
# 1. 字符串操作问题
# ============================================================================
print("\n📝 1. 字符串操作问题")
print("-" * 50)

def string_problems():
    """字符串相关编程题"""
    
    print("Q1: 判断字符串是否为回文")
    
    def is_palindrome_v1(s):
        """方法1: 简单反转比较"""
        s = s.lower().replace(' ', '')
        return s == s[::-1]
    
    def is_palindrome_v2(s):
        """方法2: 双指针法"""
        s = ''.join(c.lower() for c in s if c.isalnum())
        left, right = 0, len(s) - 1
        
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
    
    def is_palindrome_v3(s):
        """方法3: 递归法"""
        s = ''.join(c.lower() for c in s if c.isalnum())
        
        def helper(left, right):
            if left >= right:
                return True
            if s[left] != s[right]:
                return False
            return helper(left + 1, right - 1)
        
        return helper(0, len(s) - 1)
    
    # 测试回文判断
    test_strings = ["A man a plan a canal Panama", "race a car", "Was it a car or a cat I saw?"]
    
    print("回文判断测试:")
    for s in test_strings:
        result1 = is_palindrome_v1(s)
        result2 = is_palindrome_v2(s)
        result3 = is_palindrome_v3(s)
        print(f"  '{s}' -> 方法1: {result1}, 方法2: {result2}, 方法3: {result3}")
    
    print("\nQ2: 找出字符串中最长的不重复子串")
    
    def longest_unique_substring(s):
        """滑动窗口法"""
        char_map = {}
        max_length = 0
        start = 0
        result_start = 0
        
        for end, char in enumerate(s):
            if char in char_map and char_map[char] >= start:
                start = char_map[char] + 1
            
            char_map[char] = end
            current_length = end - start + 1
            
            if current_length > max_length:
                max_length = current_length
                result_start = start
        
        return s[result_start:result_start + max_length], max_length
    
    def longest_unique_substring_set(s):
        """使用集合的滑动窗口"""
        char_set = set()
        max_length = 0
        left = 0
        result_start = 0
        
        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            
            char_set.add(s[right])
            current_length = right - left + 1
            
            if current_length > max_length:
                max_length = current_length
                result_start = left
        
        return s[result_start:result_start + max_length], max_length
    
    # 测试最长不重复子串
    test_strings = ["abcabcbb", "bbbbb", "pwwkew", ""]
    
    print("\n最长不重复子串测试:")
    for s in test_strings:
        substring1, length1 = longest_unique_substring(s)
        substring2, length2 = longest_unique_substring_set(s)
        print(f"  '{s}' -> 方法1: '{substring1}'({length1}), 方法2: '{substring2}'({length2})")
    
    print("\nQ3: 字符串匹配算法(KMP)")
    
    def kmp_search(text, pattern):
        """KMP算法字符串匹配"""
        
        def build_lps(pattern):
            """构建最长前缀后缀数组"""
            m = len(pattern)
            lps = [0] * m
            length = 0
            i = 1
            
            while i < m:
                if pattern[i] == pattern[length]:
                    length += 1
                    lps[i] = length
                    i += 1
                else:
                    if length != 0:
                        length = lps[length - 1]
                    else:
                        lps[i] = 0
                        i += 1
            return lps
        
        n, m = len(text), len(pattern)
        if m == 0:
            return []
        
        lps = build_lps(pattern)
        matches = []
        
        i = j = 0
        while i < n:
            if text[i] == pattern[j]:
                i += 1
                j += 1
            
            if j == m:
                matches.append(i - j)
                j = lps[j - 1]
            elif i < n and text[i] != pattern[j]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        
        return matches
    
    # 测试KMP算法
    text = "ABABDABACDABABCABCABCABCABC"
    pattern = "ABABCABCABCABC"
    
    matches = kmp_search(text, pattern)
    print(f"\nKMP搜索测试:")
    print(f"  文本: {text}")
    print(f"  模式: {pattern}")
    print(f"  匹配位置: {matches}")

# 运行字符串问题
string_problems()

# ============================================================================
# 2. 数组和列表问题
# ============================================================================
print("\n\n📊 2. 数组和列表问题")
print("-" * 50)

def array_problems():
    """数组相关编程题"""
    
    print("Q4: 两数之和问题")
    
    def two_sum_brute_force(nums, target):
        """暴力法 - O(n²)"""
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []
    
    def two_sum_hash(nums, target):
        """哈希表法 - O(n)"""
        num_map = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]
            num_map[num] = i
        return []
    
    # 测试两数之和
    test_cases = [
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6)
    ]
    
    print("两数之和测试:")
    for nums, target in test_cases:
        result1 = two_sum_brute_force(nums, target)
        result2 = two_sum_hash(nums, target)
        print(f"  {nums}, target={target} -> 暴力法: {result1}, 哈希法: {result2}")
    
    print("\nQ5: 合并两个有序数组")
    
    def merge_sorted_arrays(nums1, m, nums2, n):
        """双指针从后往前合并"""
        nums1_copy = nums1[:m]
        
        p1 = m - 1  # nums1_copy的指针
        p2 = n - 1  # nums2的指针
        p = m + n - 1  # nums1的指针
        
        while p1 >= 0 and p2 >= 0:
            if nums1_copy[p1] > nums2[p2]:
                nums1[p] = nums1_copy[p1]
                p1 -= 1
            else:
                nums1[p] = nums2[p2]
                p2 -= 1
            p -= 1
        
        # 将nums2剩余元素复制到nums1
        while p2 >= 0:
            nums1[p] = nums2[p2]
            p2 -= 1
            p -= 1
        
        return nums1
    
    def merge_sorted_lists(list1, list2):
        """合并两个有序列表，返回新列表"""
        result = []
        i = j = 0
        
        while i < len(list1) and j < len(list2):
            if list1[i] <= list2[j]:
                result.append(list1[i])
                i += 1
            else:
                result.append(list2[j])
                j += 1
        
        # 添加剩余元素
        result.extend(list1[i:])
        result.extend(list2[j:])
        
        return result
    
    # 测试合并有序数组
    print("\n合并有序数组测试:")
    list1 = [1, 3, 5, 7]
    list2 = [2, 4, 6, 8]
    merged = merge_sorted_lists(list1, list2)
    print(f"  {list1} + {list2} = {merged}")
    
    # 测试原地合并
    nums1 = [1, 2, 3, 0, 0, 0]
    nums2 = [2, 5, 6]
    result = merge_sorted_arrays(nums1, 3, nums2, 3)
    print(f"  原地合并: {result}")
    
    print("\nQ6: 寻找数组中的重复元素")
    
    def find_duplicates_hash(nums):
        """使用哈希表 - O(n)时间，O(n)空间"""
        seen = set()
        duplicates = set()
        
        for num in nums:
            if num in seen:
                duplicates.add(num)
            else:
                seen.add(num)
        
        return list(duplicates)
    
    def find_duplicates_sort(nums):
        """排序后查找 - O(nlogn)时间，O(1)空间"""
        nums_sorted = sorted(nums)
        duplicates = []
        
        for i in range(1, len(nums_sorted)):
            if nums_sorted[i] == nums_sorted[i-1] and nums_sorted[i] not in duplicates:
                duplicates.append(nums_sorted[i])
        
        return duplicates
    
    def find_duplicates_cycle(nums):
        """Floyd环检测算法 - 特殊情况：数组元素在[1,n]范围内"""
        # 数组索引和值建立映射关系
        duplicates = []
        
        for i in range(len(nums)):
            index = abs(nums[i]) - 1
            if nums[index] < 0:
                duplicates.append(abs(nums[i]))
            else:
                nums[index] = -nums[index]
        
        # 恢复数组
        for i in range(len(nums)):
            nums[i] = abs(nums[i])
        
        return duplicates
    
    # 测试查找重复元素
    test_arrays = [
        [4, 3, 2, 7, 8, 2, 3, 1],
        [1, 2, 3, 4, 5],
        [1, 1, 2, 2, 3, 3]
    ]
    
    print("\n查找重复元素测试:")
    for nums in test_arrays:
        nums_copy = nums.copy()
        result1 = find_duplicates_hash(nums_copy)
        result2 = find_duplicates_sort(nums_copy)
        result3 = find_duplicates_cycle(nums_copy) if all(1 <= x <= len(nums) for x in nums) else "不适用"
        print(f"  {nums} -> 哈希法: {result1}, 排序法: {result2}, 环检测: {result3}")

# 运行数组问题
array_problems()

# ============================================================================
# 3. 递归和动态规划问题
# ============================================================================
print("\n\n🔄 3. 递归和动态规划问题")
print("-" * 50)

def recursive_dp_problems():
    """递归和动态规划相关编程题"""
    
    print("Q7: 斐波那契数列的多种实现")
    
    def fibonacci_naive(n):
        """朴素递归 - 指数时间复杂度"""
        if n <= 1:
            return n
        return fibonacci_naive(n-1) + fibonacci_naive(n-2)
    
    @lru_cache(maxsize=None)
    def fibonacci_memo(n):
        """记忆化递归"""
        if n <= 1:
            return n
        return fibonacci_memo(n-1) + fibonacci_memo(n-2)
    
    def fibonacci_dp(n):
        """动态规划 - 自底向上"""
        if n <= 1:
            return n
        
        dp = [0] * (n + 1)
        dp[1] = 1
        
        for i in range(2, n + 1):
            dp[i] = dp[i-1] + dp[i-2]
        
        return dp[n]
    
    def fibonacci_optimized(n):
        """空间优化的动态规划"""
        if n <= 1:
            return n
        
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        
        return b
    
    def fibonacci_matrix(n):
        """矩阵快速幂 - O(logn)"""
        if n <= 1:
            return n
        
        def matrix_multiply(A, B):
            return [
                [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
                [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]
            ]
        
        def matrix_power(matrix, power):
            if power == 1:
                return matrix
            if power % 2 == 0:
                half = matrix_power(matrix, power // 2)
                return matrix_multiply(half, half)
            else:
                return matrix_multiply(matrix, matrix_power(matrix, power - 1))
        
        base_matrix = [[1, 1], [1, 0]]
        result_matrix = matrix_power(base_matrix, n)
        return result_matrix[0][1]
    
    # 性能测试
    print("斐波那契数列性能对比:")
    n = 30
    
    methods = [
        ("朴素递归", fibonacci_naive),
        ("记忆化", fibonacci_memo),
        ("动态规划", fibonacci_dp),
        ("空间优化", fibonacci_optimized),
        ("矩阵快速幂", fibonacci_matrix)
    ]
    
    for name, func in methods:
        start_time = time.time()
        result = func(n)
        end_time = time.time()
        print(f"  {name:12}: F({n}) = {result:>10}, 时间: {end_time - start_time:.6f}秒")
    
    print("\nQ8: 爬楼梯问题")
    
    def climb_stairs(n):
        """每次可以爬1或2个台阶，求到达第n阶的方法数"""
        if n <= 2:
            return n
        
        first, second = 1, 2
        for i in range(3, n + 1):
            current = first + second
            first, second = second, current
        
        return second
    
    def climb_stairs_with_steps(n, steps):
        """每次可以爬steps中指定的台阶数"""
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            for step in steps:
                if i >= step:
                    dp[i] += dp[i - step]
        
        return dp[n]
    
    # 测试爬楼梯
    print("\n爬楼梯问题测试:")
    for n in [5, 10, 15]:
        result1 = climb_stairs(n)
        result2 = climb_stairs_with_steps(n, [1, 2])
        result3 = climb_stairs_with_steps(n, [1, 2, 3])
        print(f"  {n}阶楼梯: 1-2步法={result1}, 通用1-2步法={result2}, 1-2-3步法={result3}")
    
    print("\nQ9: 最长公共子序列(LCS)")
    
    def lcs_length(text1, text2):
        """计算最长公共子序列的长度"""
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        
        return dp[m][n]
    
    def lcs_string(text1, text2):
        """返回最长公共子序列字符串"""
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # 构建DP表
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        
        # 回溯构建LCS字符串
        lcs = []
        i, j = m, n
        while i > 0 and j > 0:
            if text1[i-1] == text2[j-1]:
                lcs.append(text1[i-1])
                i -= 1
                j -= 1
            elif dp[i-1][j] > dp[i][j-1]:
                i -= 1
            else:
                j -= 1
        
        return ''.join(reversed(lcs))
    
    # 测试LCS
    test_cases = [
        ("abcde", "ace"),
        ("abc", "abc"),
        ("abc", "def"),
        ("ABCDGH", "AEDFHR")
    ]
    
    print("\n最长公共子序列测试:")
    for text1, text2 in test_cases:
        length = lcs_length(text1, text2)
        lcs_str = lcs_string(text1, text2)
        print(f"  '{text1}' vs '{text2}' -> 长度: {length}, LCS: '{lcs_str}'")

# 运行递归和动态规划问题
recursive_dp_problems()

# ============================================================================
# 4. 排序和搜索算法
# ============================================================================
print("\n\n🔍 4. 排序和搜索算法")
print("-" * 50)

def sorting_searching_problems():
    """排序和搜索相关编程题"""
    
    print("Q10: 快速排序的实现和优化")
    
    def quicksort_basic(arr):
        """基础快速排序"""
        if len(arr) <= 1:
            return arr
        
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        
        return quicksort_basic(left) + middle + quicksort_basic(right)
    
    def quicksort_inplace(arr, low=0, high=None):
        """原地快速排序"""
        if high is None:
            high = len(arr) - 1
        
        if low < high:
            pivot_index = partition(arr, low, high)
            quicksort_inplace(arr, low, pivot_index - 1)
            quicksort_inplace(arr, pivot_index + 1, high)
    
    def partition(arr, low, high):
        """分区函数"""
        pivot = arr[high]
        i = low - 1
        
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1
    
    def quicksort_random(arr, low=0, high=None):
        """随机化快速排序"""
        if high is None:
            high = len(arr) - 1
        
        if low < high:
            # 随机选择枢轴
            random_index = random.randint(low, high)
            arr[random_index], arr[high] = arr[high], arr[random_index]
            
            pivot_index = partition(arr, low, high)
            quicksort_random(arr, low, pivot_index - 1)
            quicksort_random(arr, pivot_index + 1, high)
    
    # 测试快速排序
    test_array = [64, 34, 25, 12, 22, 11, 90, 5, 77, 30]
    
    print("快速排序测试:")
    
    arr1 = test_array.copy()
    sorted_arr1 = quicksort_basic(arr1)
    print(f"  基础快排: {test_array} -> {sorted_arr1}")
    
    arr2 = test_array.copy()
    quicksort_inplace(arr2)
    print(f"  原地快排: {test_array} -> {arr2}")
    
    arr3 = test_array.copy()
    quicksort_random(arr3)
    print(f"  随机快排: {test_array} -> {arr3}")
    
    print("\nQ11: 归并排序和其应用")
    
    def merge_sort(arr):
        """归并排序"""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = merge_sort(arr[:mid])
        right = merge_sort(arr[mid:])
        
        return merge(left, right)
    
    def merge(left, right):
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
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    def count_inversions(arr):
        """统计逆序对 - 归并排序的应用"""
        def merge_and_count(left, right):
            result = []
            i = j = inv_count = 0
            
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    inv_count += len(left) - i  # 关键：计算逆序对
                    j += 1
            
            result.extend(left[i:])
            result.extend(right[j:])
            return result, inv_count
        
        def merge_sort_and_count(arr):
            if len(arr) <= 1:
                return arr, 0
            
            mid = len(arr) // 2
            left, left_inv = merge_sort_and_count(arr[:mid])
            right, right_inv = merge_sort_and_count(arr[mid:])
            merged, split_inv = merge_and_count(left, right)
            
            return merged, left_inv + right_inv + split_inv
        
        _, inversions = merge_sort_and_count(arr)
        return inversions
    
    # 测试归并排序
    print("\n归并排序测试:")
    test_array = [38, 27, 43, 3, 9, 82, 10]
    sorted_arr = merge_sort(test_array)
    inversions = count_inversions(test_array)
    print(f"  原数组: {test_array}")
    print(f"  排序后: {sorted_arr}")
    print(f"  逆序对数: {inversions}")
    
    print("\nQ12: 二分查找的变种")
    
    def binary_search_basic(arr, target):
        """基础二分查找"""
        left, right = 0, len(arr) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return -1
    
    def binary_search_leftmost(arr, target):
        """查找最左边的目标值"""
        left, right = 0, len(arr)
        
        while left < right:
            mid = (left + right) // 2
            if arr[mid] < target:
                left = mid + 1
            else:
                right = mid
        
        return left if left < len(arr) and arr[left] == target else -1
    
    def binary_search_rightmost(arr, target):
        """查找最右边的目标值"""
        left, right = 0, len(arr)
        
        while left < right:
            mid = (left + right) // 2
            if arr[mid] <= target:
                left = mid + 1
            else:
                right = mid
        
        return left - 1 if left > 0 and arr[left - 1] == target else -1
    
    def search_range(arr, target):
        """查找目标值的范围"""
        left = binary_search_leftmost(arr, target)
        if left == -1:
            return [-1, -1]
        right = binary_search_rightmost(arr, target)
        return [left, right]
    
    # 测试二分查找
    print("\n二分查找测试:")
    test_array = [1, 2, 3, 3, 3, 4, 5, 6]
    target = 3
    
    basic_result = binary_search_basic(test_array, target)
    leftmost = binary_search_leftmost(test_array, target)
    rightmost = binary_search_rightmost(test_array, target)
    range_result = search_range(test_array, target)
    
    print(f"  数组: {test_array}, 目标: {target}")
    print(f"  基础查找: {basic_result}")
    print(f"  最左位置: {leftmost}")
    print(f"  最右位置: {rightmost}")
    print(f"  范围查找: {range_result}")

# 运行排序和搜索问题
sorting_searching_problems()

# ============================================================================
# 5. 数据结构实现问题
# ============================================================================
print("\n\n🏗️ 5. 数据结构实现问题")
print("-" * 50)

def data_structure_problems():
    """数据结构实现相关编程题"""
    
    print("Q13: 实现一个栈，支持获取最小值")
    
    class MinStack:
        """支持O(1)获取最小值的栈"""
        
        def __init__(self):
            self.stack = []
            self.min_stack = []
        
        def push(self, val):
            self.stack.append(val)
            if not self.min_stack or val <= self.min_stack[-1]:
                self.min_stack.append(val)
        
        def pop(self):
            if not self.stack:
                return None
            val = self.stack.pop()
            if val == self.min_stack[-1]:
                self.min_stack.pop()
            return val
        
        def top(self):
            return self.stack[-1] if self.stack else None
        
        def get_min(self):
            return self.min_stack[-1] if self.min_stack else None
        
        def __str__(self):
            return f"Stack: {self.stack}, Min: {self.get_min()}"
    
    # 测试MinStack
    print("\nMinStack测试:")
    min_stack = MinStack()
    operations = [
        ("push", -2),
        ("push", 0),
        ("push", -3),
        ("get_min", None),
        ("pop", None),
        ("top", None),
        ("get_min", None)
    ]
    
    for op, val in operations:
        if op == "push":
            min_stack.push(val)
            print(f"  push({val}) -> {min_stack}")
        elif op == "pop":
            result = min_stack.pop()
            print(f"  pop() -> {result}, {min_stack}")
        elif op == "top":
            result = min_stack.top()
            print(f"  top() -> {result}")
        elif op == "get_min":
            result = min_stack.get_min()
            print(f"  get_min() -> {result}")
    
    print("\nQ14: 实现LRU缓存")
    
    class ListNode:
        """双向链表节点"""
        def __init__(self, key=0, val=0):
            self.key = key
            self.val = val
            self.prev = None
            self.next = None
    
    class LRUCache:
        """LRU缓存实现"""
        
        def __init__(self, capacity):
            self.capacity = capacity
            self.cache = {}  # key -> node
            
            # 创建伪头节点和伪尾节点
            self.head = ListNode()
            self.tail = ListNode()
            self.head.next = self.tail
            self.tail.prev = self.head
        
        def _add_node(self, node):
            """在头部添加节点"""
            node.prev = self.head
            node.next = self.head.next
            
            self.head.next.prev = node
            self.head.next = node
        
        def _remove_node(self, node):
            """移除节点"""
            prev_node = node.prev
            next_node = node.next
            
            prev_node.next = next_node
            next_node.prev = prev_node
        
        def _move_to_head(self, node):
            """移动节点到头部"""
            self._remove_node(node)
            self._add_node(node)
        
        def _pop_tail(self):
            """移除尾部节点"""
            last_node = self.tail.prev
            self._remove_node(last_node)
            return last_node
        
        def get(self, key):
            node = self.cache.get(key)
            
            if node:
                # 移动到头部
                self._move_to_head(node)
                return node.val
            
            return -1
        
        def put(self, key, value):
            node = self.cache.get(key)
            
            if node:
                # 更新值并移动到头部
                node.val = value
                self._move_to_head(node)
            else:
                new_node = ListNode(key, value)
                
                if len(self.cache) >= self.capacity:
                    # 移除尾部节点
                    tail = self._pop_tail()
                    del self.cache[tail.key]
                
                self.cache[key] = new_node
                self._add_node(new_node)
        
        def __str__(self):
            items = []
            current = self.head.next
            while current != self.tail:
                items.append(f"{current.key}:{current.val}")
                current = current.next
            return f"LRU[{' -> '.join(items)}]"
    
    # 测试LRU缓存
    print("\nLRU缓存测试:")
    lru = LRUCache(2)
    
    operations = [
        ("put", 1, 1),
        ("put", 2, 2),
        ("get", 1, None),
        ("put", 3, 3),  # 移除key 2
        ("get", 2, None),
        ("put", 4, 4),  # 移除key 1
        ("get", 1, None),
        ("get", 3, None),
        ("get", 4, None)
    ]
    
    for op in operations:
        if op[0] == "put":
            lru.put(op[1], op[2])
            print(f"  put({op[1]}, {op[2]}) -> {lru}")
        else:
            result = lru.get(op[1])
            print(f"  get({op[1]}) -> {result}, {lru}")
    
    print("\nQ15: 实现Trie(前缀树)")
    
    class TrieNode:
        """Trie节点"""
        def __init__(self):
            self.children = {}
            self.is_end_of_word = False
    
    class Trie:
        """前缀树实现"""
        
        def __init__(self):
            self.root = TrieNode()
        
        def insert(self, word):
            """插入单词"""
            current = self.root
            for char in word:
                if char not in current.children:
                    current.children[char] = TrieNode()
                current = current.children[char]
            current.is_end_of_word = True
        
        def search(self, word):
            """搜索单词"""
            current = self.root
            for char in word:
                if char not in current.children:
                    return False
                current = current.children[char]
            return current.is_end_of_word
        
        def starts_with(self, prefix):
            """检查前缀"""
            current = self.root
            for char in prefix:
                if char not in current.children:
                    return False
                current = current.children[char]
            return True
        
        def get_words_with_prefix(self, prefix):
            """获取所有以prefix开头的单词"""
            def dfs(node, current_word, results):
                if node.is_end_of_word:
                    results.append(current_word)
                
                for char, child_node in node.children.items():
                    dfs(child_node, current_word + char, results)
            
            current = self.root
            for char in prefix:
                if char not in current.children:
                    return []
                current = current.children[char]
            
            results = []
            dfs(current, prefix, results)
            return results
    
    # 测试Trie
    print("\nTrie(前缀树)测试:")
    trie = Trie()
    
    words = ["apple", "app", "apricot", "banana", "band", "bandana"]
    print(f"插入单词: {words}")
    
    for word in words:
        trie.insert(word)
    
    test_cases = [
        ("search", "app"),
        ("search", "appl"),
        ("starts_with", "app"),
        ("starts_with", "ban"),
        ("get_words_with_prefix", "app"),
        ("get_words_with_prefix", "ban")
    ]
    
    for operation, arg in test_cases:
        if operation == "search":
            result = trie.search(arg)
            print(f"  search('{arg}') -> {result}")
        elif operation == "starts_with":
            result = trie.starts_with(arg)
            print(f"  starts_with('{arg}') -> {result}")
        elif operation == "get_words_with_prefix":
            result = trie.get_words_with_prefix(arg)
            print(f"  get_words_with_prefix('{arg}') -> {result}")

# 运行数据结构问题
data_structure_problems()

# ============================================================================
# 6. 面试技巧和总结
# ============================================================================
print("\n\n🎯 6. 编程面试技巧总结")
print("-" * 50)

def interview_coding_tips():
    """编程面试技巧"""
    
    print("🏆 经典编程问题解题策略:")
    
    problem_strategies = [
        "🔍 理解问题: 仔细阅读题目，确认输入输出格式",
        "📝 思考解法: 从暴力法开始，逐步优化",
        "⏰ 分析复杂度: 时间复杂度和空间复杂度",
        "🧪 测试用例: 考虑边界情况和特殊情况",
        "💬 沟通交流: 向面试官解释思路和权衡",
        "🔧 代码实现: 编写clean、readable的代码",
        "🐛 调试验证: 走查代码，检查逻辑错误"
    ]
    
    for strategy in problem_strategies:
        print(f"  {strategy}")
    
    print("\n💡 常用解题模式:")
    
    patterns = {
        "双指针": ["两数之和", "回文判断", "合并数组", "删除重复元素"],
        "滑动窗口": ["最长无重复子串", "最小覆盖子串", "固定大小窗口"],
        "哈希表": ["两数之和", "字符统计", "查找重复", "缓存实现"],
        "栈和队列": ["括号匹配", "计算器", "单调栈", "BFS遍历"],
        "递归": ["树遍历", "分治算法", "回溯搜索", "动态规划"],
        "动态规划": ["斐波那契", "爬楼梯", "背包问题", "最长子序列"],
        "二分查找": ["有序查找", "查找范围", "旋转数组", "峰值查找"],
        "图算法": ["BFS/DFS", "最短路径", "拓扑排序", "连通分量"]
    }
    
    for pattern, examples in patterns.items():
        print(f"  {pattern}: {', '.join(examples)}")
    
    print("\n🔥 高频面试题型:")
    
    hot_topics = [
        "字符串处理 (回文、子串、匹配)",
        "数组操作 (排序、查找、双指针)",
        "链表操作 (反转、合并、环检测)",
        "树的遍历 (前中后序、层序、路径)",
        "动态规划 (斐波那契、背包、路径)",
        "图的算法 (DFS/BFS、最短路径)",
        "设计题 (LRU、栈、队列、Trie)",
        "数学题 (位运算、数论、几何)"
    ]
    
    for topic in hot_topics:
        print(f"  🔥 {topic}")
    
    print("\n⚠️ 常见陷阱和注意事项:")
    
    pitfalls = [
        "整数溢出 - 使用长整型或检查边界",
        "数组越界 - 仔细检查索引范围",
        "空指针 - 处理None值和空集合",
        "递归深度 - 考虑栈溢出和迭代替代",
        "时间超限 - 选择合适的算法复杂度",
        "边界条件 - 空输入、单元素、极值",
        "精度问题 - 浮点数比较和舍入误差",
        "并发安全 - 多线程环境下的数据竞争"
    ]
    
    for pitfall in pitfalls:
        print(f"  ⚠️ {pitfall}")

# 运行面试技巧总结
interview_coding_tips()

print("\n" + "="*70)
print("🎉 经典编程问题面试题完成！")
print("="*70)

print("\n🎯 刷题建议:")
practice_tips = [
    "从易到难，循序渐进",
    "每类题型至少练习10题",
    "重点掌握基础算法和数据结构",
    "多种解法对比，理解权衡",
    "定期复习，保持手感",
    "模拟面试环境，限时练习",
    "总结模式，举一反三"
]

for tip in practice_tips:
    print(f"  📚 {tip}")

print("\n💪 坚持练习，成为算法大师！")
