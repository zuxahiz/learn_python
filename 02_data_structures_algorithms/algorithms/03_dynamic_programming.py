#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
动态规划算法详解与实现

本文件深入讲解动态规划思想和经典问题，包括：
基础概念、状态转移方程、优化技巧、经典题目解析等
"""

import time
import functools
from typing import List, Tuple, Dict
import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("动态规划算法详解与实现")
print("="*70)

# ============================================================================
# 1. 动态规划基础概念
# ============================================================================
print("\n📚 1. 动态规划基础概念")
print("-" * 50)

def dp_concepts():
    """动态规划基础概念介绍"""
    
    print("🎯 动态规划核心思想:")
    concepts = [
        "将复杂问题分解为子问题",
        "子问题之间存在重叠",
        "具有最优子结构性质", 
        "通过存储子问题答案避免重复计算"
    ]
    
    for concept in concepts:
        print(f"  • {concept}")
    
    print("\n🔧 动态规划解题步骤:")
    steps = [
        "1. 确定状态定义（dp数组的含义）",
        "2. 找出状态转移方程",
        "3. 确定初始条件和边界情况",
        "4. 确定计算顺序", 
        "5. 空间优化（可选）"
    ]
    
    for step in steps:
        print(f"  {step}")
    
    print("\n⚡ 动态规划 vs 其他算法:")
    comparisons = {
        "vs 递归": "DP避免重复计算，时间复杂度更低",
        "vs 贪心": "DP考虑全局最优，贪心只考虑局部最优",
        "vs 分治": "DP的子问题有重叠，分治的子问题相互独立"
    }
    
    for comp, desc in comparisons.items():
        print(f"  {comp}: {desc}")

# 运行基础概念介绍
dp_concepts()

# ============================================================================
# 2. 斐波那契数列 - 动态规划入门
# ============================================================================
print("\n\n🔢 2. 斐波那契数列 - 动态规划入门")
print("-" * 50)

def fibonacci_methods():
    """斐波那契数列的多种实现方法对比"""
    
    # 方法1：朴素递归（指数时间复杂度）
    def fib_recursive(n):
        if n <= 1:
            return n
        return fib_recursive(n-1) + fib_recursive(n-2)
    
    # 方法2：记忆化搜索（自顶向下DP）
    @functools.lru_cache(maxsize=None)
    def fib_memo(n):
        if n <= 1:
            return n
        return fib_memo(n-1) + fib_memo(n-2)
    
    # 方法3：动态规划（自底向上）
    def fib_dp(n):
        if n <= 1:
            return n
        
        dp = [0] * (n + 1)
        dp[1] = 1
        
        for i in range(2, n + 1):
            dp[i] = dp[i-1] + dp[i-2]
        
        return dp[n]
    
    # 方法4：空间优化的DP
    def fib_optimized(n):
        if n <= 1:
            return n
        
        prev2, prev1 = 0, 1
        for i in range(2, n + 1):
            current = prev1 + prev2
            prev2, prev1 = prev1, current
        
        return prev1
    
    # 方法5：矩阵快速幂（对数时间复杂度）
    def matrix_multiply(A, B):
        return [
            [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]
        ]
    
    def matrix_power(matrix, n):
        if n == 1:
            return matrix
        if n % 2 == 0:
            half = matrix_power(matrix, n // 2)
            return matrix_multiply(half, half)
        else:
            return matrix_multiply(matrix, matrix_power(matrix, n - 1))
    
    def fib_matrix(n):
        if n <= 1:
            return n
        
        base_matrix = [[1, 1], [1, 0]]
        result_matrix = matrix_power(base_matrix, n)
        return result_matrix[0][1]
    
    # 性能测试
    methods = [
        ("递归", fib_recursive, [20, 25]),
        ("记忆化", fib_memo, [20, 30, 100]),
        ("动态规划", fib_dp, [20, 30, 100]),
        ("空间优化", fib_optimized, [20, 30, 100]),
        ("矩阵快速幂", fib_matrix, [20, 30, 100, 1000])
    ]
    
    print("斐波那契数列算法性能对比:")
    print(f"{'方法':<12} {'n=20':<10} {'n=30':<10} {'n=100':<12} {'n=1000':<12}")
    print("-" * 60)
    
    for method_name, method_func, test_cases in methods:
        times = []
        for n in [20, 30, 100, 1000]:
            if n in test_cases:
                start_time = time.time()
                try:
                    result = method_func(n)
                    end_time = time.time()
                    duration = end_time - start_time
                    times.append(f"{duration:.6f}s")
                except RecursionError:
                    times.append("超时")
            else:
                times.append("跳过")
        
        print(f"{method_name:<12} {times[0]:<10} {times[1]:<10} {times[2]:<12} {times[3]:<12}")

# 运行斐波那契数列对比
fibonacci_methods()

# ============================================================================
# 3. 爬楼梯问题族
# ============================================================================
print("\n\n🪜 3. 爬楼梯问题族")
print("-" * 50)

def climbing_stairs_problems():
    """爬楼梯相关的动态规划问题"""
    
    print("问题1: 基础爬楼梯")
    def climb_stairs_basic(n):
        """每次可以爬1或2级台阶，求到达第n级的方法数"""
        if n <= 2:
            return n
        
        dp = [0] * (n + 1)
        dp[1], dp[2] = 1, 2
        
        for i in range(3, n + 1):
            dp[i] = dp[i-1] + dp[i-2]
        
        return dp[n]
    
    print("问题2: 可变步长爬楼梯")
    def climb_stairs_variable(n, steps):
        """每次可以爬steps中指定的台阶数"""
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            for step in steps:
                if i >= step:
                    dp[i] += dp[i - step]
        
        return dp[n]
    
    print("问题3: 最小花费爬楼梯")
    def min_cost_climbing_stairs(cost):
        """每级台阶有花费，求到达顶部的最小花费"""
        n = len(cost)
        if n <= 2:
            return min(cost)
        
        dp = [0] * (n + 1)
        
        for i in range(2, n + 1):
            dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])
        
        return dp[n]
    
    print("问题4: 带障碍的爬楼梯")
    def climb_stairs_with_obstacles(n, obstacles):
        """某些台阶有障碍物，不能踩踏"""
        if n in obstacles:
            return 0
        
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            if i not in obstacles:
                if i >= 1:
                    dp[i] += dp[i-1]
                if i >= 2:
                    dp[i] += dp[i-2]
        
        return dp[n]
    
    # 测试案例
    print("\n测试结果:")
    
    # 基础爬楼梯
    for n in [5, 10, 15]:
        result = climb_stairs_basic(n)
        print(f"  基础爬楼梯({n}级): {result}种方法")
    
    # 可变步长
    steps = [1, 2, 3]
    for n in [5, 10]:
        result = climb_stairs_variable(n, steps)
        print(f"  可变步长({n}级, {steps}): {result}种方法")
    
    # 最小花费
    cost_examples = [
        [10, 15, 20],
        [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]
    ]
    
    for i, cost in enumerate(cost_examples, 1):
        result = min_cost_climbing_stairs(cost)
        print(f"  最小花费爬楼梯{i}: 花费{result}")
    
    # 带障碍
    obstacles = {3, 6}
    result = climb_stairs_with_obstacles(10, obstacles)
    print(f"  带障碍爬楼梯(10级, 障碍{obstacles}): {result}种方法")

# 运行爬楼梯问题
climbing_stairs_problems()

# ============================================================================
# 4. 背包问题系列
# ============================================================================
print("\n\n🎒 4. 背包问题系列")
print("-" * 50)

def knapsack_problems():
    """背包问题的各种变形"""
    
    print("问题1: 0-1背包问题")
    def knapsack_01(weights, values, capacity):
        """每个物品只能选择一次"""
        n = len(weights)
        # dp[i][w]表示前i个物品在容量w下的最大价值
        dp = [[0] * (capacity + 1) for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            for w in range(capacity + 1):
                # 不选择第i个物品
                dp[i][w] = dp[i-1][w]
                
                # 选择第i个物品（如果容量允许）
                if w >= weights[i-1]:
                    dp[i][w] = max(dp[i][w], dp[i-1][w-weights[i-1]] + values[i-1])
        
        return dp[n][capacity]
    
    def knapsack_01_optimized(weights, values, capacity):
        """空间优化的0-1背包"""
        dp = [0] * (capacity + 1)
        
        for i in range(len(weights)):
            # 逆序遍历，避免重复使用
            for w in range(capacity, weights[i] - 1, -1):
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
        
        return dp[capacity]
    
    print("问题2: 完全背包问题")
    def knapsack_complete(weights, values, capacity):
        """每个物品可以选择无限次"""
        dp = [0] * (capacity + 1)
        
        for i in range(len(weights)):
            # 正序遍历，允许重复使用
            for w in range(weights[i], capacity + 1):
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
        
        return dp[capacity]
    
    print("问题3: 多重背包问题")
    def knapsack_multiple(weights, values, counts, capacity):
        """每个物品有指定的数量限制"""
        # 转换为0-1背包问题（二进制优化）
        new_weights, new_values = [], []
        
        for i in range(len(weights)):
            count = counts[i]
            k = 1
            while k < count:
                new_weights.append(weights[i] * k)
                new_values.append(values[i] * k)
                count -= k
                k *= 2
            
            if count > 0:
                new_weights.append(weights[i] * count)
                new_values.append(values[i] * count)
        
        return knapsack_01(new_weights, new_values, capacity)
    
    print("问题4: 分组背包问题")
    def knapsack_group(groups, capacity):
        """物品分为若干组，每组最多选择一个物品"""
        dp = [0] * (capacity + 1)
        
        for group in groups:
            # 逆序遍历每个容量
            new_dp = dp.copy()
            for weight, value in group:
                for w in range(capacity, weight - 1, -1):
                    new_dp[w] = max(new_dp[w], dp[w - weight] + value)
            dp = new_dp
        
        return dp[capacity]
    
    # 测试数据
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    capacity = 7
    
    print("\n测试结果:")
    
    # 0-1背包
    result1 = knapsack_01(weights, values, capacity)
    result1_opt = knapsack_01_optimized(weights, values, capacity)
    print(f"  0-1背包: {result1} (优化版: {result1_opt})")
    
    # 完全背包
    result2 = knapsack_complete(weights, values, capacity)
    print(f"  完全背包: {result2}")
    
    # 多重背包
    counts = [2, 1, 1, 1]
    result3 = knapsack_multiple(weights, values, counts, capacity)
    print(f"  多重背包: {result3}")
    
    # 分组背包
    groups = [
        [(1, 1), (3, 4)],  # 第一组
        [(4, 5), (5, 7)]   # 第二组
    ]
    result4 = knapsack_group(groups, capacity)
    print(f"  分组背包: {result4}")

# 运行背包问题
knapsack_problems()

# ============================================================================
# 5. 最长子序列问题
# ============================================================================
print("\n\n📏 5. 最长子序列问题")
print("-" * 50)

def longest_subsequence_problems():
    """最长子序列相关问题"""
    
    print("问题1: 最长公共子序列 (LCS)")
    def longest_common_subsequence(text1, text2):
        """求两个字符串的最长公共子序列"""
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        
        return dp[m][n]
    
    def lcs_with_string(text1, text2):
        """返回最长公共子序列的字符串"""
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
    
    print("问题2: 最长递增子序列 (LIS)")
    def longest_increasing_subsequence(nums):
        """求最长递增子序列的长度"""
        if not nums:
            return 0
        
        n = len(nums)
        dp = [1] * n
        
        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        return max(dp)
    
    def lis_binary_search(nums):
        """O(nlogn)的最长递增子序列"""
        if not nums:
            return 0
        
        # tails[i]表示长度为i+1的递增子序列的最小结尾元素
        tails = []
        
        for num in nums:
            # 二分查找插入位置
            left, right = 0, len(tails)
            while left < right:
                mid = (left + right) // 2
                if tails[mid] < num:
                    left = mid + 1
                else:
                    right = mid
            
            # 如果num比所有结尾都大，添加到末尾
            if left == len(tails):
                tails.append(num)
            else:
                tails[left] = num
        
        return len(tails)
    
    print("问题3: 最长回文子序列")
    def longest_palindromic_subsequence(s):
        """求字符串的最长回文子序列"""
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        
        # 单个字符都是长度为1的回文
        for i in range(n):
            dp[i][i] = 1
        
        # 长度从2到n
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j]:
                    dp[i][j] = dp[i+1][j-1] + 2
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j-1])
        
        return dp[0][n-1]
    
    print("问题4: 最长公共子串")
    def longest_common_substring(text1, text2):
        """求两个字符串的最长公共子串"""
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        max_length = 0
        ending_pos = 0
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                    if dp[i][j] > max_length:
                        max_length = dp[i][j]
                        ending_pos = i
                else:
                    dp[i][j] = 0
        
        # 返回最长公共子串
        start_pos = ending_pos - max_length
        return text1[start_pos:ending_pos], max_length
    
    # 测试用例
    print("\n测试结果:")
    
    # LCS测试
    text1, text2 = "ABCDGH", "AEDFHR"
    lcs_len = longest_common_subsequence(text1, text2)
    lcs_str = lcs_with_string(text1, text2)
    print(f"  LCS('{text1}', '{text2}'): 长度={lcs_len}, 字符串='{lcs_str}'")
    
    # LIS测试
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    lis_len1 = longest_increasing_subsequence(nums)
    lis_len2 = lis_binary_search(nums)
    print(f"  LIS({nums}): 长度={lis_len1} (优化版: {lis_len2})")
    
    # 最长回文子序列
    s = "bbbab"
    lps_len = longest_palindromic_subsequence(s)
    print(f"  最长回文子序列('{s}'): {lps_len}")
    
    # 最长公共子串
    text1, text2 = "GeeksforGeeks", "GeeksQuiz"
    lcs_str, lcs_len = longest_common_substring(text1, text2)
    print(f"  最长公共子串('{text1}', '{text2}'): '{lcs_str}' (长度={lcs_len})")

# 运行最长子序列问题
longest_subsequence_problems()

# ============================================================================
# 6. 路径问题
# ============================================================================
print("\n\n🛣️ 6. 路径问题")
print("-" * 50)

def path_problems():
    """路径相关的动态规划问题"""
    
    print("问题1: 不同路径")
    def unique_paths(m, n):
        """从左上角到右下角的不同路径数"""
        dp = [[1] * n for _ in range(m)]
        
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
        
        return dp[m-1][n-1]
    
    def unique_paths_optimized(m, n):
        """空间优化版本"""
        dp = [1] * n
        
        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j-1]
        
        return dp[n-1]
    
    print("问题2: 有障碍物的路径")
    def unique_paths_with_obstacles(obstacle_grid):
        """网格中有障碍物的路径数"""
        if not obstacle_grid or obstacle_grid[0][0] == 1:
            return 0
        
        m, n = len(obstacle_grid), len(obstacle_grid[0])
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        
        # 初始化第一行
        for j in range(1, n):
            dp[0][j] = dp[0][j-1] if obstacle_grid[0][j] == 0 else 0
        
        # 初始化第一列
        for i in range(1, m):
            dp[i][0] = dp[i-1][0] if obstacle_grid[i][0] == 0 else 0
        
        # 填充DP表
        for i in range(1, m):
            for j in range(1, n):
                if obstacle_grid[i][j] == 0:
                    dp[i][j] = dp[i-1][j] + dp[i][j-1]
        
        return dp[m-1][n-1]
    
    print("问题3: 最小路径和")
    def min_path_sum(grid):
        """从左上角到右下角的最小路径和"""
        if not grid:
            return 0
        
        m, n = len(grid), len(grid[0])
        dp = [[0] * n for _ in range(m)]
        
        # 初始化
        dp[0][0] = grid[0][0]
        
        # 第一行
        for j in range(1, n):
            dp[0][j] = dp[0][j-1] + grid[0][j]
        
        # 第一列
        for i in range(1, m):
            dp[i][0] = dp[i-1][0] + grid[i][0]
        
        # 填充DP表
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]
        
        return dp[m-1][n-1]
    
    print("问题4: 下降路径最小和")
    def min_falling_path_sum(matrix):
        """从第一行任意位置开始的下降路径最小和"""
        if not matrix:
            return 0
        
        m, n = len(matrix), len(matrix[0])
        dp = [[float('inf')] * n for _ in range(m)]
        
        # 初始化第一行
        for j in range(n):
            dp[0][j] = matrix[0][j]
        
        # 填充DP表
        for i in range(1, m):
            for j in range(n):
                # 从正上方来
                dp[i][j] = min(dp[i][j], dp[i-1][j] + matrix[i][j])
                
                # 从左上方来
                if j > 0:
                    dp[i][j] = min(dp[i][j], dp[i-1][j-1] + matrix[i][j])
                
                # 从右上方来
                if j < n - 1:
                    dp[i][j] = min(dp[i][j], dp[i-1][j+1] + matrix[i][j])
        
        return min(dp[m-1])
    
    print("问题5: 三角形最小路径和")
    def minimum_total(triangle):
        """三角形从顶部到底部的最小路径和"""
        if not triangle:
            return 0
        
        n = len(triangle)
        dp = triangle[-1].copy()  # 从底部开始
        
        # 从倒数第二行开始往上
        for i in range(n - 2, -1, -1):
            for j in range(len(triangle[i])):
                dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])
        
        return dp[0]
    
    # 测试用例
    print("\n测试结果:")
    
    # 不同路径
    m, n = 3, 7
    paths1 = unique_paths(m, n)
    paths2 = unique_paths_optimized(m, n)
    print(f"  不同路径({m}×{n}): {paths1} (优化版: {paths2})")
    
    # 有障碍物的路径
    obstacle_grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]
    paths_obstacles = unique_paths_with_obstacles(obstacle_grid)
    print(f"  有障碍物的路径: {paths_obstacles}")
    
    # 最小路径和
    grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]
    min_sum = min_path_sum(grid)
    print(f"  最小路径和: {min_sum}")
    
    # 下降路径最小和
    matrix = [
        [2, 1, 3],
        [6, 5, 4],
        [7, 8, 9]
    ]
    falling_sum = min_falling_path_sum(matrix)
    print(f"  下降路径最小和: {falling_sum}")
    
    # 三角形最小路径和
    triangle = [
        [2],
        [3, 4],
        [6, 5, 7],
        [4, 1, 8, 3]
    ]
    triangle_sum = minimum_total(triangle)
    print(f"  三角形最小路径和: {triangle_sum}")

# 运行路径问题
path_problems()

# ============================================================================
# 7. 动态规划优化技巧
# ============================================================================
print("\n\n⚡ 7. 动态规划优化技巧")
print("-" * 50)

def dp_optimization_techniques():
    """动态规划的优化技巧"""
    
    print("🚀 优化技巧总结:")
    
    techniques = {
        "空间优化": [
            "滚动数组：只保留必要的状态",
            "降维：将二维DP压缩为一维",
            "就地修改：直接在输入数组上修改"
        ],
        "时间优化": [
            "状态压缩：用位运算表示状态",
            "单调队列/栈：优化转移过程",
            "矩阵快速幂：处理线性递推关系"
        ],
        "实现技巧": [
            "记忆化搜索：避免重复子问题",
            "边界处理：合理设置初始状态",
            "状态定义：选择合适的状态表示"
        ]
    }
    
    for category, tips in techniques.items():
        print(f"\n{category}:")
        for tip in tips:
            print(f"  • {tip}")
    
    # 示例：空间优化的背包问题
    print("\n空间优化示例 - 0-1背包:")
    
    def knapsack_2d(weights, values, capacity):
        """二维DP版本"""
        n = len(weights)
        dp = [[0] * (capacity + 1) for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            for w in range(capacity + 1):
                dp[i][w] = dp[i-1][w]
                if w >= weights[i-1]:
                    dp[i][w] = max(dp[i][w], dp[i-1][w-weights[i-1]] + values[i-1])
        
        return dp[n][capacity]
    
    def knapsack_1d(weights, values, capacity):
        """一维DP版本（空间优化）"""
        dp = [0] * (capacity + 1)
        
        for i in range(len(weights)):
            for w in range(capacity, weights[i] - 1, -1):
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
        
        return dp[capacity]
    
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    capacity = 7
    
    result_2d = knapsack_2d(weights, values, capacity)
    result_1d = knapsack_1d(weights, values, capacity)
    print(f"  二维DP结果: {result_2d}")
    print(f"  一维DP结果: {result_1d}")
    print(f"  空间复杂度: O(n×w) -> O(w)")

# 运行优化技巧
dp_optimization_techniques()

# ============================================================================
# 8. 状态机动态规划
# ============================================================================
print("\n\n🎰 8. 状态机动态规划")
print("-" * 50)

def state_machine_dp():
    """状态机动态规划问题"""
    
    print("问题1: 买卖股票的最佳时机")
    def max_profit_with_cooldown(prices):
        """带冷冻期的股票交易"""
        if not prices:
            return 0
        
        n = len(prices)
        # hold: 持有股票, sold: 卖出股票, rest: 休息状态
        hold = [-prices[0]] + [0] * (n - 1)
        sold = [0] * n
        rest = [0] * n
        
        for i in range(1, n):
            hold[i] = max(hold[i-1], rest[i-1] - prices[i])
            sold[i] = hold[i-1] + prices[i]
            rest[i] = max(rest[i-1], sold[i-1])
        
        return max(sold[n-1], rest[n-1])
    
    def max_profit_k_transactions(k, prices):
        """最多k次交易的股票问题"""
        if not prices or k == 0:
            return 0
        
        n = len(prices)
        
        # 如果k很大，相当于无限次交易
        if k >= n // 2:
            profit = 0
            for i in range(1, n):
                if prices[i] > prices[i-1]:
                    profit += prices[i] - prices[i-1]
            return profit
        
        # buy[i][j]: 第i天完成第j次买入的最大利润
        # sell[i][j]: 第i天完成第j次卖出的最大利润
        buy = [[-prices[0]] + [-float('inf')] * k for _ in range(n)]
        sell = [[0] * (k + 1) for _ in range(n)]
        
        for i in range(1, n):
            for j in range(1, k + 1):
                buy[i][j] = max(buy[i-1][j], sell[i-1][j-1] - prices[i])
                sell[i][j] = max(sell[i-1][j], buy[i-1][j] + prices[i])
        
        return sell[n-1][k]
    
    print("问题2: 打家劫舍系列")
    def rob_linear(nums):
        """线性排列的房屋"""
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        
        prev2, prev1 = 0, nums[0]
        
        for i in range(1, len(nums)):
            current = max(prev1, prev2 + nums[i])
            prev2, prev1 = prev1, current
        
        return prev1
    
    def rob_circular(nums):
        """环形排列的房屋"""
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        
        # 情况1：不抢第一家，可以抢最后一家
        def rob_range(start, end):
            prev2, prev1 = 0, 0
            for i in range(start, end + 1):
                current = max(prev1, prev2 + nums[i])
                prev2, prev1 = prev1, current
            return prev1
        
        # 比较两种情况
        return max(rob_range(0, len(nums) - 2), rob_range(1, len(nums) - 1))
    
    # 测试用例
    print("\n测试结果:")
    
    # 股票交易
    prices = [1, 2, 3, 0, 2]
    profit_cooldown = max_profit_with_cooldown(prices)
    print(f"  股票交易(冷冻期): 价格{prices}, 最大利润={profit_cooldown}")
    
    prices = [2, 4, 1]
    k = 2
    profit_k = max_profit_k_transactions(k, prices)
    print(f"  股票交易(k={k}次): 价格{prices}, 最大利润={profit_k}")
    
    # 打家劫舍
    nums = [2, 7, 9, 3, 1]
    rob_result1 = rob_linear(nums)
    print(f"  打家劫舍(线性): {nums}, 最大金额={rob_result1}")
    
    nums = [2, 3, 2]
    rob_result2 = rob_circular(nums)
    print(f"  打家劫舍(环形): {nums}, 最大金额={rob_result2}")

# 运行状态机DP
state_machine_dp()

# ============================================================================
# 9. 区间动态规划
# ============================================================================
print("\n\n📐 9. 区间动态规划")
print("-" * 50)

def interval_dp():
    """区间动态规划问题"""
    
    print("问题1: 矩阵链乘法")
    def matrix_chain_multiplication(dims):
        """求矩阵链乘法的最少标量乘法次数"""
        n = len(dims) - 1
        dp = [[0] * n for _ in range(n)]
        
        # 区间长度从2到n
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i][j] = float('inf')
                
                for k in range(i, j):
                    cost = (dp[i][k] + dp[k+1][j] + 
                           dims[i] * dims[k+1] * dims[j+1])
                    dp[i][j] = min(dp[i][j], cost)
        
        return dp[0][n-1]
    
    print("问题2: 回文子串")
    def count_palindromic_substrings(s):
        """计算回文子串的数量"""
        if not s:
            return 0
        
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        count = 0
        
        # 单个字符都是回文
        for i in range(n):
            dp[i][i] = True
            count += 1
        
        # 长度为2的子串
        for i in range(n - 1):
            if s[i] == s[i + 1]:
                dp[i][i + 1] = True
                count += 1
        
        # 长度大于2的子串
        for length in range(3, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j] and dp[i + 1][j - 1]:
                    dp[i][j] = True
                    count += 1
        
        return count
    
    print("问题3: 戳气球")
    def max_coins_burst_balloons(nums):
        """戳气球获得最多硬币"""
        # 添加边界气球
        balloons = [1] + nums + [1]
        n = len(balloons)
        dp = [[0] * n for _ in range(n)]
        
        # 区间长度从3开始（至少需要3个气球）
        for length in range(3, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                
                # 尝试最后戳k号气球
                for k in range(i + 1, j):
                    coins = (dp[i][k] + dp[k][j] + 
                            balloons[i] * balloons[k] * balloons[j])
                    dp[i][j] = max(dp[i][j], coins)
        
        return dp[0][n - 1]
    
    print("问题4: 移除盒子")
    def remove_boxes(boxes):
        """移除连续相同颜色盒子的最大得分"""
        n = len(boxes)
        memo = {}
        
        def dp(i, j, k):
            """区间[i,j]，其中boxes[j]右边有k个相同颜色的盒子"""
            if i > j:
                return 0
            
            if (i, j, k) in memo:
                return memo[(i, j, k)]
            
            # 找到与boxes[j]相同颜色的连续段
            while j > i and boxes[j] == boxes[j - 1]:
                j -= 1
                k += 1
            
            # 情况1：直接移除boxes[j]及其右边的k个相同盒子
            result = dp(i, j - 1, 0) + (k + 1) ** 2
            
            # 情况2：先移除中间部分，让更多相同颜色连在一起
            for mid in range(i, j):
                if boxes[mid] == boxes[j]:
                    result = max(result, 
                               dp(i, mid, k + 1) + dp(mid + 1, j - 1, 0))
            
            memo[(i, j, k)] = result
            return result
        
        return dp(0, n - 1, 0)
    
    # 测试用例
    print("\n测试结果:")
    
    # 矩阵链乘法
    dims = [1, 2, 3, 4]  # 表示3个矩阵: 1×2, 2×3, 3×4
    min_ops = matrix_chain_multiplication(dims)
    print(f"  矩阵链乘法: 维度{dims}, 最少操作数={min_ops}")
    
    # 回文子串
    s = "abc"
    palindrome_count = count_palindromic_substrings(s)
    print(f"  回文子串数量('{s}'): {palindrome_count}")
    
    s = "aaa"
    palindrome_count = count_palindromic_substrings(s)
    print(f"  回文子串数量('{s}'): {palindrome_count}")
    
    # 戳气球
    nums = [3, 1, 5, 8]
    max_coins = max_coins_burst_balloons(nums)
    print(f"  戳气球最大硬币数: {nums} -> {max_coins}")
    
    # 移除盒子
    boxes = [1, 3, 2, 2, 2, 3, 4, 3, 1]
    max_score = remove_boxes(boxes)
    print(f"  移除盒子最大得分: {boxes} -> {max_score}")

# 运行区间DP
interval_dp()

# ============================================================================
# 10. 动态规划总结
# ============================================================================
print("\n\n🎓 10. 动态规划总结")
print("-" * 50)

def dp_summary():
    """动态规划知识总结"""
    
    print("🏆 动态规划知识体系:")
    
    categories = {
        "基础问题": [
            "斐波那契数列",
            "爬楼梯问题",
            "最大子数组和",
            "零钱兑换"
        ],
        "序列问题": [
            "最长递增子序列(LIS)",
            "最长公共子序列(LCS)", 
            "最长回文子序列",
            "编辑距离"
        ],
        "背包问题": [
            "0-1背包",
            "完全背包",
            "多重背包",
            "分组背包"
        ],
        "路径问题": [
            "不同路径",
            "最小路径和",
            "三角形最小路径和",
            "下降路径最小和"
        ],
        "状态机DP": [
            "股票买卖",
            "打家劫舍",
            "状态转换",
            "游戏策略"
        ],
        "区间DP": [
            "矩阵链乘法",
            "戳气球",
            "回文串分割",
            "移除盒子"
        ]
    }
    
    for category, problems in categories.items():
        print(f"\n{category}:")
        for problem in problems:
            print(f"  • {problem}")
    
    print("\n💡 解题策略:")
    strategies = [
        "🎯 明确状态定义：dp[i]或dp[i][j]代表什么",
        "🔄 找出状态转移：当前状态如何由之前状态推导",
        "🏁 确定边界条件：初始状态的值",
        "📏 选择计算顺序：保证计算时所需状态已知",
        "⚡ 考虑空间优化：是否可以降低空间复杂度"
    ]
    
    for strategy in strategies:
        print(f"  {strategy}")
    
    print("\n🚀 进阶技巧:")
    advanced_tips = [
        "状态压缩：用位运算表示集合状态",
        "滚动数组：只保留必要的历史状态",
        "单调性优化：利用单调队列/栈优化转移",
        "数据结构优化：用线段树等辅助计算",
        "数学优化：利用数学性质简化计算"
    ]
    
    for tip in advanced_tips:
        print(f"  • {tip}")
    
    print("\n⚠️ 常见错误:")
    common_errors = [
        "状态定义不清晰，导致转移方程错误",
        "边界条件处理不当，数组越界",
        "计算顺序错误，使用了未计算的状态",
        "空间优化时破坏了依赖关系",
        "忘记考虑负数或空输入的特殊情况"
    ]
    
    for error in common_errors:
        print(f"  ⚠️ {error}")

# 运行总结
dp_summary()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 动态规划算法教程完成！")
    print("="*70)
    
    print("\n📊 知识点覆盖:")
    coverage = [
        "✅ 动态规划基本概念和思想",
        "✅ 经典问题：斐波那契、爬楼梯、背包",
        "✅ 序列问题：LCS、LIS、回文序列",
        "✅ 路径问题：网格路径、最小和路径",
        "✅ 状态机DP：股票交易、打家劫舍",
        "✅ 区间DP：矩阵链乘法、戳气球",
        "✅ 优化技巧：空间优化、时间优化",
        "✅ 实战应用和解题策略"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print(f"\n🎯 学习建议:")
    learning_tips = [
        "从简单问题开始，逐步增加难度",
        "重点理解状态定义和转移方程",
        "多练习，形成解题思维模式",
        "学会画状态转移图辅助理解",
        "掌握常见优化技巧和套路",
        "结合实际应用场景加深理解"
    ]
    
    for tip in learning_tips:
        print(f"  📚 {tip}")
    
    print("\n💪 动态规划让算法更高效！")
