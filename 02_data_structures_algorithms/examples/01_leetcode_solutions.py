#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode经典问题Python解法

本文件包含LeetCode上的经典算法问题及其Python解法，
展示了如何用Python实现高效的算法来解决实际问题
"""

from typing import List, Optional

print("="*60)
print("LeetCode经典问题Python解法")
print("="*60)

# 1. 两数之和 (Two Sum) - Easy
def two_sum(nums: List[int], target: int) -> List[int]:
    """
    给定一个整数数组和目标值，找出数组中和为目标值的两个数的索引
    
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    num_to_index = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_to_index:
            return [num_to_index[complement], i]
        num_to_index[num] = i
    
    return []

print("1. 两数之和")
print(f"   输入: nums=[2,7,11,15], target=9")
print(f"   输出: {two_sum([2,7,11,15], 9)}")

# 2. 反转链表 (Reverse Linked List) - Easy
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    反转链表
    
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    prev = None
    current = head
    
    while current:
        next_temp = current.next
        current.next = prev
        prev = current
        current = next_temp
    
    return prev

def print_linked_list(head: Optional[ListNode]) -> List[int]:
    """打印链表"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

# 创建测试链表: 1->2->3->4->5
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

print("\n2. 反转链表")
print(f"   原链表: {print_linked_list(head)}")
reversed_head = reverse_linked_list(head)
print(f"   反转后: {print_linked_list(reversed_head)}")

# 3. 有效的括号 (Valid Parentheses) - Easy
def is_valid_parentheses(s: str) -> bool:
    """
    判断括号字符串是否有效
    
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
        else:
            stack.append(char)
    
    return not stack

print("\n3. 有效的括号")
test_cases = ["()", "()[]{}", "(]", "([)]", "{[]}"]
for case in test_cases:
    result = is_valid_parentheses(case)
    print(f"   '{case}': {result}")

# 4. 合并两个有序数组 (Merge Sorted Array) - Easy
def merge_sorted_arrays(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    """
    合并两个有序数组
    
    时间复杂度: O(m+n)
    空间复杂度: O(1)
    """
    # 从后往前合并
    i, j, k = m - 1, n - 1, m + n - 1
    
    while i >= 0 and j >= 0:
        if nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1
    
    # 如果nums2还有剩余元素
    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1

print("\n4. 合并两个有序数组")
nums1 = [1, 2, 3, 0, 0, 0]
nums2 = [2, 5, 6]
print(f"   合并前: nums1={nums1[:3]}, nums2={nums2}")
merge_sorted_arrays(nums1, 3, nums2, 3)
print(f"   合并后: {nums1}")

# 5. 最大子数组和 (Maximum Subarray) - Medium
def max_subarray(nums: List[int]) -> int:
    """
    找到数组中最大连续子数组的和 (Kadane算法)
    
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    max_sum = current_sum = nums[0]
    
    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)
    
    return max_sum

print("\n5. 最大子数组和")
test_array = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
result = max_subarray(test_array)
print(f"   数组: {test_array}")
print(f"   最大子数组和: {result}")

# 6. 爬楼梯 (Climbing Stairs) - Easy
def climb_stairs(n: int) -> int:
    """
    爬楼梯问题 - 动态规划解法
    
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    if n <= 2:
        return n
    
    prev2, prev1 = 1, 2
    
    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1

print("\n6. 爬楼梯")
for i in range(1, 6):
    ways = climb_stairs(i)
    print(f"   {i}阶楼梯有 {ways} 种爬法")

# 7. 买卖股票的最佳时机 (Best Time to Buy and Sell Stock) - Easy
def max_profit(prices: List[int]) -> int:
    """
    股票买卖最大利润
    
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    if not prices:
        return 0
    
    min_price = prices[0]
    max_profit_val = 0
    
    for price in prices[1:]:
        max_profit_val = max(max_profit_val, price - min_price)
        min_price = min(min_price, price)
    
    return max_profit_val

print("\n7. 买卖股票的最佳时机")
stock_prices = [7, 1, 5, 3, 6, 4]
profit = max_profit(stock_prices)
print(f"   股价: {stock_prices}")
print(f"   最大利润: {profit}")

# 8. 旋转数组 (Rotate Array) - Medium
def rotate_array(nums: List[int], k: int) -> None:
    """
    旋转数组
    
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    n = len(nums)
    k = k % n
    
    # 反转整个数组
    nums.reverse()
    # 反转前k个元素
    nums[:k] = reversed(nums[:k])
    # 反转后n-k个元素
    nums[k:] = reversed(nums[k:])

print("\n8. 旋转数组")
test_nums = [1, 2, 3, 4, 5, 6, 7]
print(f"   原数组: {test_nums}")
rotate_array(test_nums, 3)
print(f"   旋转3位后: {test_nums}")

# 9. 缺失数字 (Missing Number) - Easy
def missing_number(nums: List[int]) -> int:
    """
    找出缺失的数字
    
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum

print("\n9. 缺失数字")
test_nums = [3, 0, 1]
missing = missing_number(test_nums)
print(f"   数组: {test_nums}")
print(f"   缺失数字: {missing}")

# 10. 环形链表 (Linked List Cycle) - Easy
def has_cycle(head: Optional[ListNode]) -> bool:
    """
    检测链表是否有环 - 快慢指针法
    
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    if not head or not head.next:
        return False
    
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False

print("\n10. 环形链表")
print("    创建有环链表进行测试...")
# 创建有环的链表: 1->2->3->4->2 (环)
cycle_head = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)
node4 = ListNode(4)

cycle_head.next = node2
node2.next = node3
node3.next = node4
node4.next = node2  # 形成环

print(f"    有环链表检测: {has_cycle(cycle_head)}")

# 11. 数组中的第K个最大元素 (Kth Largest Element) - Medium
def find_kth_largest(nums: List[int], k: int) -> int:
    """
    找到数组中第K个最大元素 - 快速选择算法
    
    时间复杂度: O(n) 平均，O(n²) 最坏
    空间复杂度: O(1)
    """
    def partition(left, right, pivot_index):
        pivot = nums[pivot_index]
        # 将pivot移到末尾
        nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
        
        store_index = left
        for i in range(left, right):
            if nums[i] > pivot:  # 注意：我们要找第K大，所以用>
                nums[store_index], nums[i] = nums[i], nums[store_index]
                store_index += 1
        
        # 将pivot放到正确位置
        nums[right], nums[store_index] = nums[store_index], nums[right]
        return store_index
    
    def select(left, right, k_smallest):
        if left == right:
            return nums[left]
        
        # 选择随机pivot
        import random
        pivot_index = random.randint(left, right)
        
        # 分区
        pivot_index = partition(left, right, pivot_index)
        
        if k_smallest == pivot_index:
            return nums[k_smallest]
        elif k_smallest < pivot_index:
            return select(left, pivot_index - 1, k_smallest)
        else:
            return select(pivot_index + 1, right, k_smallest)
    
    return select(0, len(nums) - 1, k - 1)

print("\n11. 数组中的第K个最大元素")
test_nums = [3, 2, 1, 5, 6, 4]
k = 2
result = find_kth_largest(test_nums.copy(), k)
print(f"    数组: {[3, 2, 1, 5, 6, 4]}")
print(f"    第{k}大元素: {result}")

# 12. 岛屿数量 (Number of Islands) - Medium
def num_islands(grid: List[List[str]]) -> int:
    """
    计算岛屿数量 - DFS解法
    
    时间复杂度: O(m*n)
    空间复杂度: O(m*n)
    """
    if not grid or not grid[0]:
        return 0
    
    def dfs(i, j):
        if (i < 0 or i >= len(grid) or 
            j < 0 or j >= len(grid[0]) or 
            grid[i][j] != '1'):
            return
        
        grid[i][j] = '0'  # 标记为已访问
        
        # 访问四个方向
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)
    
    islands = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '1':
                islands += 1
                dfs(i, j)
    
    return islands

print("\n12. 岛屿数量")
test_grid = [
    ["1","1","1","1","0"],
    ["1","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
]
# 复制网格用于测试
grid_copy = [row[:] for row in test_grid]
islands = num_islands(grid_copy)
print(f"    网格中的岛屿数量: {islands}")

# 13. 最长公共前缀 (Longest Common Prefix) - Easy
def longest_common_prefix(strs: List[str]) -> str:
    """
    找到字符串数组中的最长公共前缀
    
    时间复杂度: O(S) S是所有字符串的字符总数
    空间复杂度: O(1)
    """
    if not strs:
        return ""
    
    # 找到最短字符串长度
    min_len = min(len(s) for s in strs)
    
    for i in range(min_len):
        char = strs[0][i]
        for s in strs[1:]:
            if s[i] != char:
                return strs[0][:i]
    
    return strs[0][:min_len]

print("\n13. 最长公共前缀")
test_strs = ["flower", "flow", "flight"]
prefix = longest_common_prefix(test_strs)
print(f"    字符串: {test_strs}")
print(f"    最长公共前缀: '{prefix}'")

# 14. 三数之和 (3Sum) - Medium
def three_sum(nums: List[int]) -> List[List[int]]:
    """
    找出数组中所有和为0的三元组
    
    时间复杂度: O(n²)
    空间复杂度: O(1)
    """
    nums.sort()
    result = []
    
    for i in range(len(nums) - 2):
        # 跳过重复元素
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        left, right = i + 1, len(nums) - 1
        
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                
                # 跳过重复元素
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                left += 1
                right -= 1
    
    return result

print("\n14. 三数之和")
test_nums = [-1, 0, 1, 2, -1, -4]
triplets = three_sum(test_nums)
print(f"    数组: {test_nums}")
print(f"    和为0的三元组: {triplets}")

# 15. 合并区间 (Merge Intervals) - Medium
def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """
    合并重叠区间
    
    时间复杂度: O(n log n)
    空间复杂度: O(1)
    """
    if not intervals:
        return []
    
    # 按起始位置排序
    intervals.sort(key=lambda x: x[0])
    
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last = merged[-1]
        
        if current[0] <= last[1]:  # 有重叠
            last[1] = max(last[1], current[1])  # 合并
        else:
            merged.append(current)  # 无重叠，直接添加
    
    return merged

print("\n15. 合并区间")
test_intervals = [[1,3],[2,6],[8,10],[15,18]]
merged = merge_intervals(test_intervals)
print(f"    原区间: {test_intervals}")
print(f"    合并后: {merged}")

print("\n" + "="*60)
print("LeetCode经典问题解法完成！")
print("="*60)

print("\n🎯 解题技巧总结:")
print("  - 双指针技巧：适用于数组、链表问题")
print("  - 哈希表：快速查找和计数")
print("  - 栈：处理括号匹配、表达式求值")
print("  - 动态规划：最优子结构问题")
print("  - 贪心算法：局部最优解")
print("  - 分治算法：大问题分解为小问题")
print("  - BFS/DFS：图和树的遍历")
print("  - 快慢指针：链表环检测")
print("  - 滑动窗口：子数组/子字符串问题")
print("  - 排序+双指针：和类问题的常见解法")
