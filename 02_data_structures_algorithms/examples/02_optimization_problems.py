#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
算法优化问题案例

本文件通过实际案例展示算法优化技巧，包括：
时间复杂度优化、空间复杂度优化、算法策略选择、数据结构优化等
"""

import time
import random
import bisect
from collections import defaultdict, Counter, deque
from typing import List, Dict, Set, Tuple, Optional
import heapq

print("="*70)
print("算法优化问题案例")
print("="*70)

# ============================================================================
# 1. 数组和列表优化问题
# ============================================================================
print("\n📊 1. 数组和列表优化问题")
print("-" * 50)

def array_optimization_problems():
    """数组相关优化问题"""
    
    print("问题1: 三数之和优化")
    
    def three_sum_brute_force(nums, target=0):
        """暴力法 - O(n³)"""
        result = []
        n = len(nums)
        
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == target:
                        triplet = sorted([nums[i], nums[j], nums[k]])
                        if triplet not in result:
                            result.append(triplet)
        
        return result
    
    def three_sum_optimized(nums, target=0):
        """双指针优化 - O(n²)"""
        nums.sort()
        result = []
        n = len(nums)
        
        for i in range(n - 2):
            # 跳过重复元素
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            left, right = i + 1, n - 1
            
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]
                
                if current_sum == target:
                    result.append([nums[i], nums[left], nums[right]])
                    
                    # 跳过重复元素
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    
                    left += 1
                    right -= 1
                elif current_sum < target:
                    left += 1
                else:
                    right -= 1
        
        return result
    
    # 性能测试
    test_array = [random.randint(-10, 10) for _ in range(50)]
    
    print(f"  测试数组大小: {len(test_array)}")
    
    start_time = time.time()
    result_brute = three_sum_brute_force(test_array.copy())
    time_brute = time.time() - start_time
    
    start_time = time.time()
    result_optimized = three_sum_optimized(test_array.copy())
    time_optimized = time.time() - start_time
    
    print(f"  暴力法: {len(result_brute)}个结果, {time_brute:.6f}s")
    print(f"  优化法: {len(result_optimized)}个结果, {time_optimized:.6f}s")
    print(f"  性能提升: {time_brute/time_optimized if time_optimized > 0 else '无限'}倍")
    
    print("\n问题2: 最大子数组和优化")
    
    def max_subarray_brute_force(nums):
        """暴力法 - O(n³)"""
        max_sum = float('-inf')
        n = len(nums)
        
        for i in range(n):
            for j in range(i, n):
                current_sum = sum(nums[i:j+1])
                max_sum = max(max_sum, current_sum)
        
        return max_sum
    
    def max_subarray_kadane(nums):
        """Kadane算法 - O(n)"""
        max_sum = current_sum = nums[0]
        
        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)
        
        return max_sum
    
    def max_subarray_divide_conquer(nums):
        """分治算法 - O(nlogn)"""
        def max_crossing_sum(nums, left, mid, right):
            left_sum = float('-inf')
            current_sum = 0
            for i in range(mid, left - 1, -1):
                current_sum += nums[i]
                left_sum = max(left_sum, current_sum)
            
            right_sum = float('-inf')
            current_sum = 0
            for i in range(mid + 1, right + 1):
                current_sum += nums[i]
                right_sum = max(right_sum, current_sum)
            
            return left_sum + right_sum
        
        def max_subarray_rec(nums, left, right):
            if left == right:
                return nums[left]
            
            mid = (left + right) // 2
            
            left_max = max_subarray_rec(nums, left, mid)
            right_max = max_subarray_rec(nums, mid + 1, right)
            cross_max = max_crossing_sum(nums, left, mid, right)
            
            return max(left_max, right_max, cross_max)
        
        return max_subarray_rec(nums, 0, len(nums) - 1)
    
    # 测试最大子数组和
    test_nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    
    algorithms = [
        ("Kadane算法", max_subarray_kadane),
        ("分治算法", max_subarray_divide_conquer),
        ("暴力法", max_subarray_brute_force)
    ]
    
    print(f"  测试数组: {test_nums}")
    
    for name, func in algorithms:
        start_time = time.time()
        result = func(test_nums.copy())
        duration = time.time() - start_time
        print(f"  {name}: 结果={result}, 时间={duration:.6f}s")

# 运行数组优化问题
array_optimization_problems()

# ============================================================================
# 2. 查找和搜索优化
# ============================================================================
print("\n\n🔍 2. 查找和搜索优化")
print("-" * 50)

def search_optimization_problems():
    """查找相关优化问题"""
    
    print("问题1: 旋转数组中的最小值")
    
    def find_min_linear(nums):
        """线性搜索 - O(n)"""
        return min(nums)
    
    def find_min_binary_search(nums):
        """二分搜索 - O(logn)"""
        left, right = 0, len(nums) - 1
        
        while left < right:
            mid = (left + right) // 2
            
            if nums[mid] > nums[right]:
                # 最小值在右半部分
                left = mid + 1
            elif nums[mid] < nums[right]:
                # 最小值在左半部分（包括mid）
                right = mid
            else:
                # nums[mid] == nums[right]，无法确定，缩小搜索范围
                right -= 1
        
        return nums[left]
    
    # 测试旋转数组
    rotated_arrays = [
        [4, 5, 6, 7, 0, 1, 2],
        [2, 2, 2, 0, 1],
        [1, 3, 5],
        [3, 1, 3, 3, 3]
    ]
    
    for arr in rotated_arrays:
        linear_result = find_min_linear(arr.copy())
        binary_result = find_min_binary_search(arr.copy())
        print(f"  数组{arr}: 线性={linear_result}, 二分={binary_result}")
    
    print("\n问题2: 在排序数组中查找元素的第一个和最后一个位置")
    
    def search_range_linear(nums, target):
        """线性搜索 - O(n)"""
        first = last = -1
        
        for i, num in enumerate(nums):
            if num == target:
                if first == -1:
                    first = i
                last = i
        
        return [first, last]
    
    def search_range_binary(nums, target):
        """二分搜索 - O(logn)"""
        def find_first():
            left, right = 0, len(nums) - 1
            result = -1
            
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    result = mid
                    right = mid - 1  # 继续向左搜索
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            
            return result
        
        def find_last():
            left, right = 0, len(nums) - 1
            result = -1
            
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    result = mid
                    left = mid + 1  # 继续向右搜索
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            
            return result
        
        return [find_first(), find_last()]
    
    # 测试查找范围
    test_cases = [
        ([5, 7, 7, 8, 8, 10], 8),
        ([5, 7, 7, 8, 8, 10], 6),
        ([], 0)
    ]
    
    for nums, target in test_cases:
        linear_result = search_range_linear(nums, target)
        binary_result = search_range_binary(nums, target)
        print(f"  数组{nums}, 目标{target}: 线性={linear_result}, 二分={binary_result}")
    
    print("\n问题3: 寻找两个正序数组的中位数")
    
    def find_median_merge(nums1, nums2):
        """合并数组方法 - O(m+n)"""
        merged = []
        i = j = 0
        
        while i < len(nums1) and j < len(nums2):
            if nums1[i] <= nums2[j]:
                merged.append(nums1[i])
                i += 1
            else:
                merged.append(nums2[j])
                j += 1
        
        merged.extend(nums1[i:])
        merged.extend(nums2[j:])
        
        n = len(merged)
        if n % 2 == 1:
            return float(merged[n // 2])
        else:
            return (merged[n // 2 - 1] + merged[n // 2]) / 2.0
    
    def find_median_binary_search(nums1, nums2):
        """二分搜索方法 - O(log(min(m,n)))"""
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        m, n = len(nums1), len(nums2)
        low, high = 0, m
        
        while low <= high:
            partition_x = (low + high) // 2
            partition_y = (m + n + 1) // 2 - partition_x
            
            max_left_x = float('-inf') if partition_x == 0 else nums1[partition_x - 1]
            min_right_x = float('inf') if partition_x == m else nums1[partition_x]
            
            max_left_y = float('-inf') if partition_y == 0 else nums2[partition_y - 1]
            min_right_y = float('inf') if partition_y == n else nums2[partition_y]
            
            if max_left_x <= min_right_y and max_left_y <= min_right_x:
                if (m + n) % 2 == 0:
                    return (max(max_left_x, max_left_y) + min(min_right_x, min_right_y)) / 2.0
                else:
                    return max(max_left_x, max_left_y)
            elif max_left_x > min_right_y:
                high = partition_x - 1
            else:
                low = partition_x + 1
        
        raise ValueError("输入数组不是有序的")
    
    # 测试中位数查找
    test_pairs = [
        ([1, 3], [2]),
        ([1, 2], [3, 4]),
        ([0, 0], [0, 0]),
        ([], [1]),
        ([2], [])
    ]
    
    for nums1, nums2 in test_pairs:
        try:
            merge_result = find_median_merge(nums1.copy(), nums2.copy())
            binary_result = find_median_binary_search(nums1.copy(), nums2.copy())
            print(f"  数组{nums1}, {nums2}: 合并法={merge_result}, 二分法={binary_result}")
        except:
            print(f"  数组{nums1}, {nums2}: 计算出错")

# 运行搜索优化问题
search_optimization_problems()

# ============================================================================
# 3. 字符串处理优化
# ============================================================================
print("\n\n📝 3. 字符串处理优化")
print("-" * 50)

def string_optimization_problems():
    """字符串处理优化问题"""
    
    print("问题1: 最长公共前缀优化")
    
    def longest_common_prefix_vertical(strs):
        """垂直扫描 - O(S) S为所有字符串的字符总数"""
        if not strs:
            return ""
        
        for i in range(len(strs[0])):
            char = strs[0][i]
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or strs[j][i] != char:
                    return strs[0][:i]
        
        return strs[0]
    
    def longest_common_prefix_horizontal(strs):
        """水平扫描 - O(S)"""
        if not strs:
            return ""
        
        prefix = strs[0]
        for i in range(1, len(strs)):
            while not strs[i].startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        
        return prefix
    
    def longest_common_prefix_divide_conquer(strs):
        """分治算法 - O(S)"""
        def common_prefix(left, right):
            min_len = min(len(left), len(right))
            for i in range(min_len):
                if left[i] != right[i]:
                    return left[:i]
            return left[:min_len]
        
        def longest_common_prefix_rec(strs, left, right):
            if left == right:
                return strs[left]
            
            mid = (left + right) // 2
            lcp_left = longest_common_prefix_rec(strs, left, mid)
            lcp_right = longest_common_prefix_rec(strs, mid + 1, right)
            
            return common_prefix(lcp_left, lcp_right)
        
        if not strs:
            return ""
        
        return longest_common_prefix_rec(strs, 0, len(strs) - 1)
    
    # 测试最长公共前缀
    test_strings_list = [
        ["flower", "flow", "flight"],
        ["dog", "racecar", "car"],
        ["interspecies", "interstellar", "interstate"],
        [""]
    ]
    
    for strs in test_strings_list:
        vertical_result = longest_common_prefix_vertical(strs)
        horizontal_result = longest_common_prefix_horizontal(strs)
        divide_result = longest_common_prefix_divide_conquer(strs)
        
        print(f"  字符串{strs}:")
        print(f"    垂直扫描: '{vertical_result}'")
        print(f"    水平扫描: '{horizontal_result}'")
        print(f"    分治算法: '{divide_result}'")
    
    print("\n问题2: 字符串匹配优化")
    
    def naive_string_match(text, pattern):
        """朴素算法 - O(mn)"""
        matches = []
        n, m = len(text), len(pattern)
        
        for i in range(n - m + 1):
            if text[i:i+m] == pattern:
                matches.append(i)
        
        return matches
    
    def kmp_string_match(text, pattern):
        """KMP算法 - O(m+n)"""
        def build_lps_array(pattern):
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
        
        matches = []
        n, m = len(text), len(pattern)
        
        if m == 0:
            return matches
        
        lps = build_lps_array(pattern)
        
        i = j = 0
        while i < n:
            if pattern[j] == text[i]:
                i += 1
                j += 1
            
            if j == m:
                matches.append(i - j)
                j = lps[j - 1]
            elif i < n and pattern[j] != text[i]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        
        return matches
    
    def boyer_moore_simple(text, pattern):
        """简化版Boyer-Moore算法 - 平均O(n/m)"""
        def bad_character_heuristic(pattern):
            bad_char = {}
            for i in range(len(pattern)):
                bad_char[pattern[i]] = i
            return bad_char
        
        matches = []
        n, m = len(text), len(pattern)
        bad_char = bad_character_heuristic(pattern)
        
        s = 0  # 模式串相对于文本的偏移
        
        while s <= n - m:
            j = m - 1
            
            # 从右向左匹配
            while j >= 0 and pattern[j] == text[s + j]:
                j -= 1
            
            if j < 0:
                matches.append(s)
                s += m - bad_char.get(text[s + m], -1) if s + m < n else 1
            else:
                s += max(1, j - bad_char.get(text[s + j], -1))
        
        return matches
    
    # 测试字符串匹配
    text = "ABABDABACDABABCABCABCABCABC"
    patterns = ["ABABCAB", "ABC", "XYZ"]
    
    for pattern in patterns:
        naive_matches = naive_string_match(text, pattern)
        kmp_matches = kmp_string_match(text, pattern)
        bm_matches = boyer_moore_simple(text, pattern)
        
        print(f"  在'{text[:20]}...'中查找'{pattern}':")
        print(f"    朴素算法: {naive_matches}")
        print(f"    KMP算法: {kmp_matches}")
        print(f"    Boyer-Moore: {bm_matches}")
    
    print("\n问题3: 编辑距离优化")
    
    def edit_distance_recursive(s1, s2):
        """递归解法 - 指数时间复杂度"""
        def helper(i, j):
            if i == 0:
                return j
            if j == 0:
                return i
            
            if s1[i-1] == s2[j-1]:
                return helper(i-1, j-1)
            
            return 1 + min(
                helper(i-1, j),    # 删除
                helper(i, j-1),    # 插入
                helper(i-1, j-1)   # 替换
            )
        
        return helper(len(s1), len(s2))
    
    def edit_distance_dp(s1, s2):
        """动态规划解法 - O(mn)"""
        m, n = len(s1), len(s2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # 初始化边界
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        
        # 填充DP表
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if s1[i-1] == s2[j-1]:
                    dp[i][j] = dp[i-1][j-1]
                else:
                    dp[i][j] = 1 + min(
                        dp[i-1][j],    # 删除
                        dp[i][j-1],    # 插入
                        dp[i-1][j-1]   # 替换
                    )
        
        return dp[m][n]
    
    def edit_distance_optimized(s1, s2):
        """空间优化的DP - O(min(m,n))"""
        if len(s1) < len(s2):
            s1, s2 = s2, s1
        
        m, n = len(s1), len(s2)
        prev = list(range(n + 1))
        curr = [0] * (n + 1)
        
        for i in range(1, m + 1):
            curr[0] = i
            for j in range(1, n + 1):
                if s1[i-1] == s2[j-1]:
                    curr[j] = prev[j-1]
                else:
                    curr[j] = 1 + min(prev[j], curr[j-1], prev[j-1])
            prev, curr = curr, prev
        
        return prev[n]
    
    # 测试编辑距离（仅测试小字符串避免递归超时）
    string_pairs = [
        ("kitten", "sitting"),
        ("horse", "ros"),
        ("intention", "execution")
    ]
    
    for s1, s2 in string_pairs:
        if len(s1) <= 6 and len(s2) <= 6:  # 仅对小字符串测试递归
            recursive_result = edit_distance_recursive(s1, s2)
        else:
            recursive_result = "跳过"
        
        dp_result = edit_distance_dp(s1, s2)
        optimized_result = edit_distance_optimized(s1, s2)
        
        print(f"  '{s1}' -> '{s2}':")
        print(f"    递归解法: {recursive_result}")
        print(f"    DP解法: {dp_result}")
        print(f"    优化DP: {optimized_result}")

# 运行字符串优化问题
string_optimization_problems()

# ============================================================================
# 4. 图算法优化
# ============================================================================
print("\n\n🌐 4. 图算法优化")
print("-" * 50)

def graph_optimization_problems():
    """图算法优化问题"""
    
    print("问题1: 单词接龙问题")
    
    def ladder_length_bfs(begin_word, end_word, word_list):
        """BFS解法 - O(M²×N) M为单词长度，N为词典大小"""
        if end_word not in word_list:
            return 0
        
        word_set = set(word_list)
        queue = deque([(begin_word, 1)])
        visited = {begin_word}
        
        while queue:
            word, length = queue.popleft()
            
            if word == end_word:
                return length
            
            for i in range(len(word)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    if c != word[i]:
                        new_word = word[:i] + c + word[i+1:]
                        if new_word in word_set and new_word not in visited:
                            visited.add(new_word)
                            queue.append((new_word, length + 1))
        
        return 0
    
    def ladder_length_bidirectional_bfs(begin_word, end_word, word_list):
        """双向BFS优化 - 减少搜索空间"""
        if end_word not in word_list:
            return 0
        
        word_set = set(word_list)
        if begin_word in word_set:
            word_set.remove(begin_word)
        
        # 双向BFS的两个队列
        forward_queue = {begin_word}
        backward_queue = {end_word}
        visited = set()
        length = 1
        
        while forward_queue and backward_queue:
            # 始终从较小的队列开始搜索
            if len(forward_queue) > len(backward_queue):
                forward_queue, backward_queue = backward_queue, forward_queue
            
            next_queue = set()
            
            for word in forward_queue:
                if word in backward_queue:
                    return length
                
                if word in visited:
                    continue
                
                visited.add(word)
                
                for i in range(len(word)):
                    for c in 'abcdefghijklmnopqrstuvwxyz':
                        if c != word[i]:
                            new_word = word[:i] + c + word[i+1:]
                            if new_word in word_set:
                                if new_word in backward_queue:
                                    return length + 1
                                next_queue.add(new_word)
            
            forward_queue = next_queue
            length += 1
        
        return 0
    
    # 测试单词接龙
    test_cases = [
        ("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]),
        ("hit", "cog", ["hot", "dot", "dog", "lot", "log"])
    ]
    
    for begin_word, end_word, word_list in test_cases:
        bfs_result = ladder_length_bfs(begin_word, end_word, word_list.copy())
        bidirectional_result = ladder_length_bidirectional_bfs(begin_word, end_word, word_list.copy())
        
        print(f"  '{begin_word}' -> '{end_word}':")
        print(f"    BFS: {bfs_result}")
        print(f"    双向BFS: {bidirectional_result}")
    
    print("\n问题2: 岛屿数量问题")
    
    def num_islands_dfs(grid):
        """DFS解法 - O(mn)"""
        if not grid:
            return 0
        
        def dfs(i, j):
            if (i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or 
                grid[i][j] != '1'):
                return
            
            grid[i][j] = '0'  # 标记为已访问
            
            # 访问四个方向
            dfs(i+1, j)
            dfs(i-1, j)
            dfs(i, j+1)
            dfs(i, j-1)
        
        islands = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    islands += 1
                    dfs(i, j)
        
        return islands
    
    def num_islands_bfs(grid):
        """BFS解法 - O(mn)"""
        if not grid:
            return 0
        
        islands = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    islands += 1
                    
                    # BFS
                    queue = deque([(i, j)])
                    grid[i][j] = '0'
                    
                    while queue:
                        x, y = queue.popleft()
                        
                        for dx, dy in directions:
                            nx, ny = x + dx, y + dy
                            
                            if (0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and 
                                grid[nx][ny] == '1'):
                                grid[nx][ny] = '0'
                                queue.append((nx, ny))
        
        return islands
    
    def num_islands_union_find(grid):
        """并查集解法 - O(mn×α(mn))"""
        if not grid:
            return 0
        
        class UnionFind:
            def __init__(self, size):
                self.parent = list(range(size))
                self.rank = [0] * size
                self.count = 0
            
            def find(self, x):
                if self.parent[x] != x:
                    self.parent[x] = self.find(self.parent[x])
                return self.parent[x]
            
            def union(self, x, y):
                px, py = self.find(x), self.find(y)
                if px != py:
                    if self.rank[px] < self.rank[py]:
                        px, py = py, px
                    self.parent[py] = px
                    if self.rank[px] == self.rank[py]:
                        self.rank[px] += 1
                    self.count -= 1
            
            def add(self):
                self.count += 1
        
        m, n = len(grid), len(grid[0])
        uf = UnionFind(m * n)
        
        # 统计陆地数量并建立连接
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    uf.add()
                    
                    # 与相邻的陆地连接
                    for di, dj in [(0, 1), (1, 0)]:  # 只检查右和下
                        ni, nj = i + di, j + dj
                        if (0 <= ni < m and 0 <= nj < n and 
                            grid[ni][nj] == '1'):
                            uf.union(i * n + j, ni * n + nj)
        
        return uf.count
    
    # 测试岛屿数量
    test_grids = [
        [
            ["1", "1", "1", "1", "0"],
            ["1", "1", "0", "1", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "0", "0", "0"]
        ],
        [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"]
        ]
    ]
    
    for i, grid in enumerate(test_grids):
        print(f"  网格{i+1}:")
        
        # 需要复制网格，因为DFS会修改原网格
        dfs_result = num_islands_dfs([row[:] for row in grid])
        bfs_result = num_islands_bfs([row[:] for row in grid])
        uf_result = num_islands_union_find([row[:] for row in grid])
        
        print(f"    DFS: {dfs_result}")
        print(f"    BFS: {bfs_result}")
        print(f"    并查集: {uf_result}")

# 运行图算法优化问题
graph_optimization_problems()

# ============================================================================
# 5. 动态规划优化
# ============================================================================
print("\n\n📈 5. 动态规划优化")
print("-" * 50)

def dp_optimization_problems():
    """动态规划优化问题"""
    
    print("问题1: 零钱兑换问题")
    
    def coin_change_recursive(coins, amount):
        """递归解法 - 指数时间复杂度"""
        def helper(remaining):
            if remaining < 0:
                return -1
            if remaining == 0:
                return 0
            
            min_coins = float('inf')
            for coin in coins:
                result = helper(remaining - coin)
                if result != -1:
                    min_coins = min(min_coins, result + 1)
            
            return min_coins if min_coins != float('inf') else -1
        
        return helper(amount)
    
    def coin_change_memo(coins, amount):
        """记忆化搜索 - O(amount × len(coins))"""
        memo = {}
        
        def helper(remaining):
            if remaining in memo:
                return memo[remaining]
            
            if remaining < 0:
                return -1
            if remaining == 0:
                return 0
            
            min_coins = float('inf')
            for coin in coins:
                result = helper(remaining - coin)
                if result != -1:
                    min_coins = min(min_coins, result + 1)
            
            memo[remaining] = min_coins if min_coins != float('inf') else -1
            return memo[remaining]
        
        return helper(amount)
    
    def coin_change_dp(coins, amount):
        """动态规划 - O(amount × len(coins))"""
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        
        for coin in coins:
            for i in range(coin, amount + 1):
                if dp[i - coin] != float('inf'):
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        
        return dp[amount] if dp[amount] != float('inf') else -1
    
    def coin_change_bfs(coins, amount):
        """BFS解法 - 层次遍历"""
        if amount == 0:
            return 0
        
        queue = deque([0])
        visited = {0}
        level = 0
        
        while queue:
            level += 1
            for _ in range(len(queue)):
                current = queue.popleft()
                
                for coin in coins:
                    next_amount = current + coin
                    
                    if next_amount == amount:
                        return level
                    
                    if next_amount < amount and next_amount not in visited:
                        visited.add(next_amount)
                        queue.append(next_amount)
        
        return -1
    
    # 测试零钱兑换（递归仅测试小数值）
    test_cases = [
        ([1, 3, 4], 6),
        ([2], 3),
        ([1], 0),
        ([1, 3, 4], 15)  # 较大值不测试递归
    ]
    
    for coins, amount in test_cases:
        print(f"  硬币{coins}, 金额{amount}:")
        
        if amount <= 10:  # 仅对小金额测试递归
            recursive_result = coin_change_recursive(coins, amount)
            print(f"    递归: {recursive_result}")
        
        memo_result = coin_change_memo(coins, amount)
        dp_result = coin_change_dp(coins, amount)
        bfs_result = coin_change_bfs(coins, amount)
        
        print(f"    记忆化: {memo_result}")
        print(f"    DP: {dp_result}")
        print(f"    BFS: {bfs_result}")
    
    print("\n问题2: 最长递增子序列优化")
    
    def lis_dp(nums):
        """动态规划 - O(n²)"""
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
        """二分搜索优化 - O(nlogn)"""
        if not nums:
            return 0
        
        # tails[i] 表示长度为 i+1 的递增子序列的最小尾元素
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
            
            # 如果num比所有元素都大，添加到末尾
            if left == len(tails):
                tails.append(num)
            else:
                tails[left] = num
        
        return len(tails)
    
    def lis_segment_tree(nums):
        """线段树优化 - O(nlogn) 但常数较大"""
        # 离散化
        sorted_nums = sorted(set(nums))
        compress = {v: i for i, v in enumerate(sorted_nums)}
        
        # 简化的线段树实现
        class SegmentTree:
            def __init__(self, size):
                self.size = size
                self.tree = [0] * (4 * size)
            
            def update(self, node, start, end, idx, val):
                if start == end:
                    self.tree[node] = max(self.tree[node], val)
                else:
                    mid = (start + end) // 2
                    if idx <= mid:
                        self.update(2 * node, start, mid, idx, val)
                    else:
                        self.update(2 * node + 1, mid + 1, end, idx, val)
                    self.tree[node] = max(self.tree[2 * node], self.tree[2 * node + 1])
            
            def query(self, node, start, end, left, right):
                if right < start or left > end:
                    return 0
                if left <= start and end <= right:
                    return self.tree[node]
                
                mid = (start + end) // 2
                left_val = self.query(2 * node, start, mid, left, right)
                right_val = self.query(2 * node + 1, mid + 1, end, left, right)
                return max(left_val, right_val)
        
        if not nums:
            return 0
        
        seg_tree = SegmentTree(len(sorted_nums))
        max_length = 0
        
        for num in nums:
            compressed = compress[num]
            # 查询小于当前数的最大长度
            current_max = seg_tree.query(1, 0, len(sorted_nums) - 1, 0, compressed - 1)
            new_length = current_max + 1
            max_length = max(max_length, new_length)
            
            # 更新线段树
            seg_tree.update(1, 0, len(sorted_nums) - 1, compressed, new_length)
        
        return max_length
    
    # 测试最长递增子序列
    test_arrays = [
        [10, 9, 2, 5, 3, 7, 101, 18],
        [0, 1, 0, 3, 2, 3],
        [7, 7, 7, 7, 7, 7, 7],
        [1, 3, 6, 7, 9, 4, 10, 5, 6]
    ]
    
    for nums in test_arrays:
        dp_result = lis_dp(nums)
        binary_result = lis_binary_search(nums)
        segment_result = lis_segment_tree(nums)
        
        print(f"  数组{nums[:8]}{'...' if len(nums) > 8 else ''}:")
        print(f"    DP: {dp_result}")
        print(f"    二分搜索: {binary_result}")
        print(f"    线段树: {segment_result}")

# 运行动态规划优化问题
dp_optimization_problems()

# ============================================================================
# 6. 空间复杂度优化
# ============================================================================
print("\n\n💾 6. 空间复杂度优化")
print("-" * 50)

def space_optimization_problems():
    """空间复杂度优化问题"""
    
    print("问题1: 斐波那契数列空间优化")
    
    def fibonacci_recursive(n):
        """递归 - O(n)空间（调用栈）"""
        if n <= 1:
            return n
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
    
    def fibonacci_dp_array(n):
        """DP数组 - O(n)空间"""
        if n <= 1:
            return n
        
        dp = [0] * (n + 1)
        dp[1] = 1
        
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        
        return dp[n]
    
    def fibonacci_optimized(n):
        """滚动变量 - O(1)空间"""
        if n <= 1:
            return n
        
        prev2, prev1 = 0, 1
        
        for i in range(2, n + 1):
            current = prev1 + prev2
            prev2, prev1 = prev1, current
        
        return prev1
    
    # 测试斐波那契（递归仅测试小数值）
    test_values = [5, 10, 20]
    
    for n in test_values:
        print(f"  F({n}):")
        
        if n <= 10:
            recursive_result = fibonacci_recursive(n)
            print(f"    递归 (O(n)空间): {recursive_result}")
        
        dp_result = fibonacci_dp_array(n)
        optimized_result = fibonacci_optimized(n)
        
        print(f"    DP数组 (O(n)空间): {dp_result}")
        print(f"    滚动变量 (O(1)空间): {optimized_result}")
    
    print("\n问题2: 最长公共子序列空间优化")
    
    def lcs_2d_dp(text1, text2):
        """二维DP - O(mn)空间"""
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        
        return dp[m][n]
    
    def lcs_1d_dp(text1, text2):
        """一维DP - O(min(m,n))空间"""
        if len(text1) < len(text2):
            text1, text2 = text2, text1
        
        m, n = len(text1), len(text2)
        prev = [0] * (n + 1)
        curr = [0] * (n + 1)
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = max(prev[j], curr[j - 1])
            prev, curr = curr, prev
        
        return prev[n]
    
    def lcs_rolling_array(text1, text2):
        """滚动数组进一步优化"""
        if len(text1) < len(text2):
            text1, text2 = text2, text1
        
        m, n = len(text1), len(text2)
        dp = [0] * (n + 1)
        
        for i in range(1, m + 1):
            prev = 0
            for j in range(1, n + 1):
                temp = dp[j]
                if text1[i - 1] == text2[j - 1]:
                    dp[j] = prev + 1
                else:
                    dp[j] = max(dp[j], dp[j - 1])
                prev = temp
        
        return dp[n]
    
    # 测试LCS空间优化
    text_pairs = [
        ("abcde", "ace"),
        ("abc", "abc"),
        ("abc", "def"),
        ("programming", "algorithm")
    ]
    
    for text1, text2 in text_pairs:
        result_2d = lcs_2d_dp(text1, text2)
        result_1d = lcs_1d_dp(text1, text2)
        result_rolling = lcs_rolling_array(text1, text2)
        
        print(f"  '{text1}' vs '{text2}':")
        print(f"    二维DP (O(mn)空间): {result_2d}")
        print(f"    一维DP (O(min(m,n))空间): {result_1d}")
        print(f"    滚动数组 (O(min(m,n))空间): {result_rolling}")
    
    print("\n问题3: 路径计数空间优化")
    
    def unique_paths_2d(m, n):
        """二维DP - O(mn)空间"""
        dp = [[1] * n for _ in range(m)]
        
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
        
        return dp[m - 1][n - 1]
    
    def unique_paths_1d(m, n):
        """一维DP - O(n)空间"""
        dp = [1] * n
        
        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]
        
        return dp[n - 1]
    
    def unique_paths_math(m, n):
        """数学公式 - O(1)空间"""
        from math import factorial
        
        # C(m+n-2, m-1) = (m+n-2)! / ((m-1)! * (n-1)!)
        total_steps = m + n - 2
        down_steps = m - 1
        
        # 优化的组合数计算，避免大数阶乘
        result = 1
        for i in range(down_steps):
            result = result * (total_steps - i) // (i + 1)
        
        return result
    
    # 测试路径计数空间优化
    test_dimensions = [(3, 7), (3, 2), (7, 3), (10, 10)]
    
    for m, n in test_dimensions:
        result_2d = unique_paths_2d(m, n)
        result_1d = unique_paths_1d(m, n)
        result_math = unique_paths_math(m, n)
        
        print(f"  {m}×{n} 网格:")
        print(f"    二维DP (O(mn)空间): {result_2d}")
        print(f"    一维DP (O(n)空间): {result_1d}")
        print(f"    数学公式 (O(1)空间): {result_math}")

# 运行空间复杂度优化问题
space_optimization_problems()

# ============================================================================
# 7. 优化技巧总结
# ============================================================================
print("\n\n🎯 7. 算法优化技巧总结")
print("-" * 50)

def optimization_techniques_summary():
    """优化技巧总结"""
    
    print("🏆 算法优化策略总览:")
    
    optimization_strategies = {
        "时间复杂度优化": [
            "双指针技术 - 减少嵌套循环",
            "二分搜索 - 对数时间查找",
            "哈希表 - 常数时间访问",
            "堆结构 - 高效优先级操作",
            "动态规划 - 避免重复计算",
            "贪心算法 - 局部最优选择"
        ],
        "空间复杂度优化": [
            "滚动数组 - 降维优化",
            "原地算法 - 避免额外空间",
            "位运算 - 压缩状态表示",
            "双向搜索 - 减少搜索空间",
            "迭代替代递归 - 避免栈开销"
        ],
        "数据结构选择": [
            "数组 vs 链表 - 访问模式优化",
            "平衡树 - 保证操作效率",
            "并查集 - 连通性问题",
            "线段树 - 区间查询更新",
            "字典树 - 字符串匹配"
        ],
        "算法策略优化": [
            "分治思想 - 大问题分解",
            "预处理 - 提前计算结果",
            "缓存机制 - 记忆化搜索",
            "剪枝技术 - 减少搜索分支",
            "数学方法 - 直接公式计算"
        ]
    }
    
    for category, techniques in optimization_strategies.items():
        print(f"\n{category}:")
        for technique in techniques:
            print(f"  • {technique}")
    
    print("\n💡 优化思路指南:")
    
    optimization_mindset = [
        "🎯 分析瓶颈 - 找出最耗时的操作",
        "📊 评估复杂度 - 时间和空间权衡",
        "🔍 寻找模式 - 识别问题特征",
        "🛠️ 选择工具 - 合适的数据结构",
        "🧪 测试验证 - 确保正确性",
        "📈 性能测试 - 实际效果评估"
    ]
    
    for mindset in optimization_mindset:
        print(f"  {mindset}")
    
    print("\n⚡ 常见优化模式:")
    
    patterns = [
        ("O(n²) → O(nlogn)", "排序 + 二分搜索"),
        ("O(n²) → O(n)", "哈希表 + 双指针"),
        ("O(2ⁿ) → O(n²)", "动态规划记忆化"),
        ("O(mn) → O(min(m,n))", "滚动数组优化"),
        ("O(n) → O(logn)", "二分搜索优化")
    ]
    
    for before_after, technique in patterns:
        print(f"  {before_after}: {technique}")
    
    print("\n🎯 选择优化策略的原则:")
    
    principles = [
        "先保证正确性，再考虑优化",
        "优化最频繁执行的部分",
        "考虑数据规模和使用场景",
        "平衡时间复杂度和空间复杂度",
        "选择合适的数据结构",
        "利用问题的特殊性质",
        "权衡代码复杂度和性能提升"
    ]
    
    for principle in principles:
        print(f"  • {principle}")
    
    print("\n⚠️ 优化误区:")
    
    pitfalls = [
        "过早优化 - 在确定瓶颈前就优化",
        "过度优化 - 牺牲可读性换取微小提升",
        "忽略空间 - 只关注时间复杂度",
        "脱离实际 - 不考虑数据规模",
        "盲目使用 - 不理解算法适用场景",
        "忘记测试 - 优化后不验证正确性"
    ]
    
    for pitfall in pitfalls:
        print(f"  ⚠️ {pitfall}")

# 运行优化技巧总结
optimization_techniques_summary()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 算法优化问题案例教程完成！")
    print("="*70)
    
    print("\n📊 知识点覆盖:")
    coverage = [
        "✅ 数组和列表操作优化技巧",
        "✅ 查找和搜索算法优化方案", 
        "✅ 字符串处理性能提升方法",
        "✅ 图算法的优化策略应用",
        "✅ 动态规划的时空优化",
        "✅ 空间复杂度优化实践",
        "✅ 综合优化技巧和最佳实践",
        "✅ 实际问题的性能分析对比"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print(f"\n🎯 学习建议:")
    learning_tips = [
        "理解不同算法的时空复杂度特点",
        "掌握常见的优化技巧和模式",
        "学会分析问题的瓶颈所在",
        "练习在正确性和性能间平衡",
        "积累不同场景下的最优解法",
        "培养性能分析和测试的习惯"
    ]
    
    for tip in learning_tips:
        print(f"  📚 {tip}")
    
    print("\n💪 优化让算法更高效！")
