#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
贪心算法详解与实现

本文件深入讲解贪心算法思想和经典问题，包括：
基本概念、贪心策略选择、经典问题解析、与其他算法对比等
"""

import heapq
import time
from collections import defaultdict, Counter
from typing import List, Tuple, Dict

print("="*70)
print("贪心算法详解与实现")
print("="*70)

# ============================================================================
# 1. 贪心算法基础概念
# ============================================================================
print("\n🎯 1. 贪心算法基础概念")
print("-" * 50)

def greedy_concepts():
    """贪心算法基础概念介绍"""
    
    print("💡 贪心算法核心思想:")
    concepts = [
        "在每一步选择中都采取当前最好或最优的选择",
        "希望通过每次局部最优选择达到全局最优",
        "一旦做出选择，不会回溯或修改之前的决策",
        "问题必须具有贪心选择性质和最优子结构"
    ]
    
    for concept in concepts:
        print(f"  • {concept}")
    
    print("\n🔍 贪心算法特点:")
    features = {
        "优点": [
            "简单直观，容易实现",
            "时间复杂度通常较低",
            "空间复杂度较小",
            "适合解决优化问题"
        ],
        "缺点": [
            "不一定能得到全局最优解",
            "需要严格的数学证明",
            "适用范围相对有限",
            "难以处理复杂约束"
        ]
    }
    
    for category, items in features.items():
        print(f"\n{category}:")
        for item in items:
            print(f"  • {item}")
    
    print("\n🏆 贪心 vs 其他算法:")
    comparisons = {
        "vs 动态规划": "贪心不考虑子问题重叠，DP需要存储子问题解",
        "vs 回溯": "贪心不回溯，回溯会尝试所有可能",
        "vs 分治": "贪心只选择一个子问题，分治处理所有子问题"
    }
    
    for comp, desc in comparisons.items():
        print(f"  {comp}: {desc}")

# 运行基础概念介绍
greedy_concepts()

# ============================================================================
# 2. 活动选择问题
# ============================================================================
print("\n\n📅 2. 活动选择问题")
print("-" * 50)

def activity_selection_problems():
    """活动选择相关的贪心问题"""
    
    print("问题1: 经典活动选择")
    def activity_selection(activities):
        """
        选择最多的不重叠活动
        activities: [(start_time, end_time, name), ...]
        """
        if not activities:
            return []
        
        # 按结束时间排序（贪心策略）
        sorted_activities = sorted(activities, key=lambda x: x[1])
        
        selected = [sorted_activities[0]]
        last_end_time = sorted_activities[0][1]
        
        for i in range(1, len(sorted_activities)):
            start_time = sorted_activities[i][0]
            if start_time >= last_end_time:
                selected.append(sorted_activities[i])
                last_end_time = sorted_activities[i][1]
        
        return selected
    
    print("问题2: 会议室分配")
    def min_meeting_rooms(intervals):
        """
        求需要的最少会议室数量
        intervals: [(start, end), ...]
        """
        if not intervals:
            return 0
        
        # 开始时间和结束时间分别排序
        starts = sorted([interval[0] for interval in intervals])
        ends = sorted([interval[1] for interval in intervals])
        
        rooms_needed = 0
        max_rooms = 0
        start_ptr = end_ptr = 0
        
        while start_ptr < len(starts):
            if starts[start_ptr] < ends[end_ptr]:
                # 新会议开始，需要房间
                rooms_needed += 1
                max_rooms = max(max_rooms, rooms_needed)
                start_ptr += 1
            else:
                # 会议结束，释放房间
                rooms_needed -= 1
                end_ptr += 1
        
        return max_rooms
    
    def min_meeting_rooms_heap(intervals):
        """
        使用堆的方法求最少会议室
        """
        if not intervals:
            return 0
        
        # 按开始时间排序
        intervals.sort(key=lambda x: x[0])
        
        # 最小堆存储会议结束时间
        heap = []
        
        for start, end in intervals:
            # 移除已经结束的会议
            while heap and heap[0] <= start:
                heapq.heappop(heap)
            
            # 添加当前会议的结束时间
            heapq.heappush(heap, end)
        
        return len(heap)
    
    print("问题3: 重叠区间合并")
    def merge_intervals(intervals):
        """
        合并重叠的区间
        """
        if not intervals:
            return []
        
        # 按开始时间排序
        intervals.sort(key=lambda x: x[0])
        
        merged = [intervals[0]]
        
        for current in intervals[1:]:
            last = merged[-1]
            
            if current[0] <= last[1]:
                # 有重叠，合并区间
                merged[-1] = (last[0], max(last[1], current[1]))
            else:
                # 无重叠，添加新区间
                merged.append(current)
        
        return merged
    
    print("问题4: 移除区间")
    def erase_overlap_intervals(intervals):
        """
        移除最少的区间使剩余区间不重叠
        """
        if not intervals:
            return 0
        
        # 按结束时间排序
        intervals.sort(key=lambda x: x[1])
        
        count = 0
        end = intervals[0][1]
        
        for i in range(1, len(intervals)):
            if intervals[i][0] < end:
                # 有重叠，移除当前区间
                count += 1
            else:
                # 无重叠，更新结束时间
                end = intervals[i][1]
        
        return count
    
    # 测试用例
    print("\n测试结果:")
    
    # 活动选择
    activities = [
        (1, 4, "活动A"),
        (3, 5, "活动B"), 
        (0, 6, "活动C"),
        (5, 7, "活动D"),
        (3, 8, "活动E"),
        (5, 9, "活动F"),
        (6, 10, "活动G"),
        (8, 11, "活动H"),
        (8, 12, "活动I"),
        (2, 13, "活动J"),
        (12, 14, "活动K")
    ]
    
    selected = activity_selection(activities)
    print(f"  选择的活动: {[act[2] for act in selected]}")
    print(f"  活动数量: {len(selected)}")
    
    # 会议室分配
    meetings = [(0, 30), (5, 10), (15, 20)]
    rooms1 = min_meeting_rooms(meetings)
    rooms2 = min_meeting_rooms_heap(meetings)
    print(f"  会议室需求: {meetings} -> {rooms1} (堆方法: {rooms2})")
    
    meetings = [(7, 10), (2, 4)]
    rooms = min_meeting_rooms(meetings)
    print(f"  会议室需求: {meetings} -> {rooms}")
    
    # 区间合并
    intervals = [(1, 3), (2, 6), (8, 10), (15, 18)]
    merged = merge_intervals(intervals)
    print(f"  区间合并: {intervals} -> {merged}")
    
    # 移除重叠区间
    intervals = [(1, 2), (2, 3), (3, 4), (1, 3)]
    removed = erase_overlap_intervals(intervals)
    print(f"  移除重叠区间: {intervals}, 移除{removed}个")

# 运行活动选择问题
activity_selection_problems()

# ============================================================================
# 3. 分发问题
# ============================================================================
print("\n\n🍪 3. 分发问题")
print("-" * 50)

def distribution_problems():
    """分发相关的贪心问题"""
    
    print("问题1: 分发饼干")
    def find_content_children(children, cookies):
        """
        给孩子分发饼干，使满足的孩子数量最多
        children: 孩子的贪心因子（胃口）
        cookies: 饼干的大小
        """
        children.sort()
        cookies.sort()
        
        child_i = cookie_j = 0
        
        while child_i < len(children) and cookie_j < len(cookies):
            if cookies[cookie_j] >= children[child_i]:
                # 饼干能满足孩子
                child_i += 1
            cookie_j += 1
        
        return child_i
    
    print("问题2: 分发糖果")
    def candy_distribution(ratings):
        """
        给孩子分发糖果，相邻孩子评分高的要多得糖果
        """
        if not ratings:
            return 0
        
        n = len(ratings)
        candies = [1] * n
        
        # 从左到右扫描
        for i in range(1, n):
            if ratings[i] > ratings[i-1]:
                candies[i] = candies[i-1] + 1
        
        # 从右到左扫描
        for i in range(n-2, -1, -1):
            if ratings[i] > ratings[i+1]:
                candies[i] = max(candies[i], candies[i+1] + 1)
        
        return sum(candies)
    
    print("问题3: 柠檬水找零")
    def lemonade_change(bills):
        """
        柠檬水5元一杯，顾客付5、10、20元，判断能否找零
        """
        five_count = ten_count = 0
        
        for bill in bills:
            if bill == 5:
                five_count += 1
            elif bill == 10:
                if five_count > 0:
                    five_count -= 1
                    ten_count += 1
                else:
                    return False
            else:  # bill == 20
                if ten_count > 0 and five_count > 0:
                    # 优先用10+5找零
                    ten_count -= 1
                    five_count -= 1
                elif five_count >= 3:
                    # 用3张5元找零
                    five_count -= 3
                else:
                    return False
        
        return True
    
    print("问题4: 加油站")
    def can_complete_circuit(gas, cost):
        """
        判断从哪个加油站开始能绕一圈
        gas: 各加油站的汽油量
        cost: 到下一站需要的汽油量
        """
        total_gas = sum(gas)
        total_cost = sum(cost)
        
        # 总汽油不够，无法完成
        if total_gas < total_cost:
            return -1
        
        current_gas = 0
        start = 0
        
        for i in range(len(gas)):
            current_gas += gas[i] - cost[i]
            
            # 汽油不够到达下一站
            if current_gas < 0:
                start = i + 1
                current_gas = 0
        
        return start
    
    # 测试用例
    print("\n测试结果:")
    
    # 分发饼干
    children = [1, 2, 3]
    cookies = [1, 1]
    satisfied = find_content_children(children.copy(), cookies.copy())
    print(f"  分发饼干: 孩子{children}, 饼干{cookies} -> 满足{satisfied}个孩子")
    
    children = [1, 2]
    cookies = [1, 2, 3]
    satisfied = find_content_children(children.copy(), cookies.copy())
    print(f"  分发饼干: 孩子{children}, 饼干{cookies} -> 满足{satisfied}个孩子")
    
    # 分发糖果
    ratings = [1, 0, 2]
    total_candies = candy_distribution(ratings)
    print(f"  分发糖果: 评分{ratings} -> 需要{total_candies}个糖果")
    
    ratings = [1, 2, 2]
    total_candies = candy_distribution(ratings)
    print(f"  分发糖果: 评分{ratings} -> 需要{total_candies}个糖果")
    
    # 柠檬水找零
    bills = [5, 5, 5, 10, 20]
    can_change = lemonade_change(bills)
    print(f"  柠檬水找零: {bills} -> {'可以' if can_change else '不能'}找零")
    
    bills = [5, 5, 10, 10, 20]
    can_change = lemonade_change(bills)
    print(f"  柠檬水找零: {bills} -> {'可以' if can_change else '不能'}找零")
    
    # 加油站
    gas = [1, 2, 3, 4, 5]
    cost = [3, 4, 5, 1, 2]
    start_station = can_complete_circuit(gas, cost)
    print(f"  加油站: 汽油{gas}, 消耗{cost} -> 从第{start_station}站开始")

# 运行分发问题
distribution_problems()

# ============================================================================
# 4. 排序贪心问题
# ============================================================================
print("\n\n🔢 4. 排序贪心问题")
print("-" * 50)

def sorting_greedy_problems():
    """基于排序的贪心问题"""
    
    print("问题1: 最大数")
    def largest_number(nums):
        """
        重新排列数组形成最大的数
        """
        from functools import cmp_to_key
        
        # 自定义比较函数
        def compare(x, y):
            if x + y > y + x:
                return -1
            elif x + y < y + x:
                return 1
            else:
                return 0
        
        # 转换为字符串并排序
        str_nums = list(map(str, nums))
        str_nums.sort(key=cmp_to_key(compare))
        
        # 处理全0的情况
        result = ''.join(str_nums)
        return '0' if result[0] == '0' else result
    
    print("问题2: 摆动序列")
    def wiggle_max_length(nums):
        """
        找到最长摆动子序列的长度
        """
        if len(nums) < 2:
            return len(nums)
        
        # 寻找第一个不相等的相邻对
        i = 0
        while i < len(nums) - 1 and nums[i] == nums[i + 1]:
            i += 1
        
        if i == len(nums) - 1:
            return 1  # 所有数字都相同
        
        length = 2
        is_ascending = nums[i] < nums[i + 1]
        
        for j in range(i + 1, len(nums) - 1):
            if (is_ascending and nums[j] > nums[j + 1]) or \
               (not is_ascending and nums[j] < nums[j + 1]):
                length += 1
                is_ascending = not is_ascending
        
        return length
    
    print("问题3: 单调递增数字")
    def monotone_increasing_digits(n):
        """
        找小于等于n的最大单调递增数字
        """
        digits = list(str(n))
        mark = len(digits)  # 标记从哪里开始改为9
        
        # 从右到左扫描
        for i in range(len(digits) - 1, 0, -1):
            if digits[i-1] > digits[i]:
                mark = i
                digits[i-1] = str(int(digits[i-1]) - 1)
        
        # 将mark及之后的位置都设为9
        for i in range(mark, len(digits)):
            digits[i] = '9'
        
        return int(''.join(digits))
    
    print("问题4: 根据身高重建队列")
    def reconstruct_queue(people):
        """
        根据身高和前面比自己高的人数重建队列
        people: [(height, count), ...]
        """
        # 按身高降序，count升序排序
        people.sort(key=lambda x: (-x[0], x[1]))
        
        result = []
        for person in people:
            # 在person[1]位置插入
            result.insert(person[1], person)
        
        return result
    
    print("问题5: 任务调度器")
    def least_interval(tasks, n):
        """
        带冷却时间的任务调度，求最短完成时间
        """
        # 统计每个任务的频次
        task_counts = Counter(tasks)
        max_count = max(task_counts.values())
        
        # 计算有多少个任务达到最大频次
        max_count_tasks = sum(1 for count in task_counts.values() if count == max_count)
        
        # 计算最短时间
        # (max_count - 1) * (n + 1) + max_count_tasks
        # 或者总任务数（如果冷却时间不是瓶颈）
        return max(len(tasks), (max_count - 1) * (n + 1) + max_count_tasks)
    
    # 测试用例
    print("\n测试结果:")
    
    # 最大数
    nums = [10, 2]
    largest = largest_number(nums)
    print(f"  最大数: {nums} -> {largest}")
    
    nums = [3, 30, 34, 5, 9]
    largest = largest_number(nums)
    print(f"  最大数: {nums} -> {largest}")
    
    # 摆动序列
    nums = [1, 7, 4, 9, 2, 5]
    wiggle_len = wiggle_max_length(nums)
    print(f"  摆动序列: {nums} -> 长度{wiggle_len}")
    
    # 单调递增数字
    n = 10
    mono_num = monotone_increasing_digits(n)
    print(f"  单调递增数字: {n} -> {mono_num}")
    
    n = 1332
    mono_num = monotone_increasing_digits(n)
    print(f"  单调递增数字: {n} -> {mono_num}")
    
    # 重建队列
    people = [(7, 0), (4, 4), (7, 1), (5, 0), (6, 1), (5, 2)]
    queue = reconstruct_queue(people)
    print(f"  重建队列: {people}")
    print(f"           -> {queue}")
    
    # 任务调度器
    tasks = ['A', 'A', 'A', 'B', 'B', 'B']
    n = 2
    min_time = least_interval(tasks, n)
    print(f"  任务调度: {tasks}, n={n} -> 最短时间{min_time}")

# 运行排序贪心问题
sorting_greedy_problems()

# ============================================================================
# 5. 字符串贪心问题
# ============================================================================
print("\n\n📝 5. 字符串贪心问题")
print("-" * 50)

def string_greedy_problems():
    """字符串相关的贪心问题"""
    
    print("问题1: 移掉K位数字")
    def remove_k_digits(num, k):
        """
        移掉k位数字使剩余数字最小
        """
        stack = []
        to_remove = k
        
        for digit in num:
            # 当前数字比栈顶小，移除栈顶
            while to_remove > 0 and stack and stack[-1] > digit:
                stack.pop()
                to_remove -= 1
            stack.append(digit)
        
        # 如果还需要移除数字，从末尾移除
        while to_remove > 0:
            stack.pop()
            to_remove -= 1
        
        # 构建结果，移除前导零
        result = ''.join(stack).lstrip('0')
        return result if result else '0'
    
    print("问题2: 拼接最小字典序")
    def smallest_string_from_leaf(root):
        """
        这里用列表模拟，实际是树的问题
        将字符串列表拼接成字典序最小的结果
        """
        def compare_strings(strings):
            # 简化版：选择字典序最小的排列
            return ''.join(sorted(strings))
        
        # 示例实现
        strings = ["b", "a", "c"]
        return compare_strings(strings)
    
    print("问题3: 删除字符使字符串字典序最小")
    def remove_duplicate_letters(s):
        """
        移除重复字母，使结果字典序最小且包含每个字母
        """
        # 统计每个字符的出现次数
        count = Counter(s)
        stack = []
        in_stack = set()
        
        for char in s:
            count[char] -= 1
            
            if char in in_stack:
                continue
            
            # 当前字符比栈顶小，且栈顶字符后面还会出现
            while stack and stack[-1] > char and count[stack[-1]] > 0:
                removed = stack.pop()
                in_stack.remove(removed)
            
            stack.append(char)
            in_stack.add(char)
        
        return ''.join(stack)
    
    print("问题4: 分割字符串使字符唯一")
    def partition_labels(s):
        """
        分割字符串，使每个分割中的字符不出现在其他分割中
        """
        # 记录每个字符最后出现的位置
        last_occurrence = {}
        for i, char in enumerate(s):
            last_occurrence[char] = i
        
        partitions = []
        start = 0
        end = 0
        
        for i, char in enumerate(s):
            end = max(end, last_occurrence[char])
            
            if i == end:
                # 找到一个分割点
                partitions.append(end - start + 1)
                start = i + 1
        
        return partitions
    
    print("问题5: 验证回文串（可删除一个字符）")
    def valid_palindrome_ii(s):
        """
        判断删除最多一个字符后是否能构成回文
        """
        def is_palindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        
        left, right = 0, len(s) - 1
        
        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                # 尝试删除左边或右边的字符
                return is_palindrome(left + 1, right) or is_palindrome(left, right - 1)
        
        return True
    
    # 测试用例
    print("\n测试结果:")
    
    # 移掉K位数字
    num = "1432219"
    k = 3
    result = remove_k_digits(num, k)
    print(f"  移掉K位数字: {num}, k={k} -> {result}")
    
    num = "10200"
    k = 1
    result = remove_k_digits(num, k)
    print(f"  移掉K位数字: {num}, k={k} -> {result}")
    
    # 删除重复字母
    s = "bcabc"
    result = remove_duplicate_letters(s)
    print(f"  删除重复字母: '{s}' -> '{result}'")
    
    s = "cbacdcbc"
    result = remove_duplicate_letters(s)
    print(f"  删除重复字母: '{s}' -> '{result}'")
    
    # 分割字符串
    s = "ababcbacadefegdehijhklij"
    partitions = partition_labels(s)
    print(f"  分割字符串: '{s}'")
    print(f"              -> 分割长度: {partitions}")
    
    # 验证回文串
    s = "aba"
    is_valid = valid_palindrome_ii(s)
    print(f"  验证回文串: '{s}' -> {is_valid}")
    
    s = "abca"
    is_valid = valid_palindrome_ii(s)
    print(f"  验证回文串: '{s}' -> {is_valid}")

# 运行字符串贪心问题
string_greedy_problems()

# ============================================================================
# 6. 图和树的贪心问题
# ============================================================================
print("\n\n🌳 6. 图和树的贪心问题")
print("-" * 50)

def graph_tree_greedy_problems():
    """图和树相关的贪心问题"""
    
    print("问题1: 最小生成树 (Kruskal算法)")
    
    class UnionFind:
        def __init__(self, n):
            self.parent = list(range(n))
            self.rank = [0] * n
        
        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]
        
        def union(self, x, y):
            px, py = self.find(x), self.find(y)
            if px == py:
                return False
            
            if self.rank[px] < self.rank[py]:
                px, py = py, px
            
            self.parent[py] = px
            if self.rank[px] == self.rank[py]:
                self.rank[px] += 1
            
            return True
    
    def kruskal_mst(n, edges):
        """
        Kruskal算法求最小生成树
        edges: [(weight, u, v), ...]
        """
        # 按权重排序
        edges.sort()
        
        uf = UnionFind(n)
        mst_edges = []
        total_weight = 0
        
        for weight, u, v in edges:
            if uf.union(u, v):
                mst_edges.append((u, v, weight))
                total_weight += weight
                
                if len(mst_edges) == n - 1:
                    break
        
        return mst_edges, total_weight
    
    print("问题2: 单源最短路径 (Dijkstra算法)")
    def dijkstra_shortest_path(graph, start):
        """
        Dijkstra算法求单源最短路径
        graph: {node: [(neighbor, weight), ...]}
        """
        import heapq
        
        distances = {node: float('inf') for node in graph}
        distances[start] = 0
        pq = [(0, start)]  # (distance, node)
        visited = set()
        
        while pq:
            current_dist, current_node = heapq.heappop(pq)
            
            if current_node in visited:
                continue
            
            visited.add(current_node)
            
            for neighbor, weight in graph.get(current_node, []):
                distance = current_dist + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances
    
    print("问题3: 跳跃游戏")
    def can_jump(nums):
        """
        判断能否从第一个位置跳到最后一个位置
        """
        max_reach = 0
        
        for i in range(len(nums)):
            if i > max_reach:
                return False
            
            max_reach = max(max_reach, i + nums[i])
            
            if max_reach >= len(nums) - 1:
                return True
        
        return False
    
    def jump_game_ii(nums):
        """
        求跳到最后位置的最少步数
        """
        if len(nums) <= 1:
            return 0
        
        jumps = 0
        current_max = 0
        next_max = 0
        
        for i in range(len(nums) - 1):
            next_max = max(next_max, i + nums[i])
            
            if i == current_max:
                jumps += 1
                current_max = next_max
        
        return jumps
    
    print("问题4: 监控二叉树")
    def min_camera_cover_greedy():
        """
        在二叉树上放置最少的摄像头监控所有节点
        这里用模拟的方式展示贪心策略
        """
        # 状态：0-未监控，1-有摄像头，2-被监控
        def simulate_tree_monitoring():
            # 模拟一个简单的树结构
            # 贪心策略：从叶子节点的父节点开始放摄像头
            
            tree_structure = [
                "    root",
                "   /    \\",
                " left   right", 
                " /  \\     \\",
                "a    b     c"
            ]
            
            print("  树结构:")
            for line in tree_structure:
                print(f"    {line}")
            
            print("  贪心策略: 优先在叶子节点的父节点放置摄像头")
            print("  最少摄像头数量: 2 (在left和right节点)")
            
            return 2
        
        return simulate_tree_monitoring()
    
    # 测试用例
    print("\n测试结果:")
    
    # 最小生成树
    n = 4
    edges = [
        (10, 0, 1),
        (6, 0, 2),
        (5, 0, 3),
        (15, 1, 3),
        (4, 2, 3)
    ]
    mst_edges, total_weight = kruskal_mst(n, edges)
    print(f"  最小生成树: 节点数{n}")
    print(f"    MST边: {mst_edges}")
    print(f"    总权重: {total_weight}")
    
    # 最短路径
    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2)],
        'E': []
    }
    distances = dijkstra_shortest_path(graph, 'A')
    print(f"  最短路径(从A开始): {distances}")
    
    # 跳跃游戏
    nums = [2, 3, 1, 1, 4]
    can_reach = can_jump(nums)
    min_jumps = jump_game_ii(nums)
    print(f"  跳跃游戏: {nums}")
    print(f"    能否到达: {can_reach}")
    print(f"    最少步数: {min_jumps}")
    
    nums = [3, 2, 1, 0, 4]
    can_reach = can_jump(nums)
    print(f"  跳跃游戏: {nums}")
    print(f"    能否到达: {can_reach}")
    
    # 监控二叉树
    min_cameras = min_camera_cover_greedy()
    print(f"  二叉树监控最少摄像头: {min_cameras}")

# 运行图和树贪心问题
graph_tree_greedy_problems()

# ============================================================================
# 7. 贪心算法证明技巧
# ============================================================================
print("\n\n📐 7. 贪心算法证明技巧")
print("-" * 50)

def greedy_proof_techniques():
    """贪心算法证明技巧"""
    
    print("🔍 贪心算法正确性证明:")
    
    proof_methods = {
        "贪心选择性质": [
            "证明贪心选择不会影响后续选择",
            "每一步的局部最优选择能导致全局最优",
            "可以通过交换论证或归纳法证明"
        ],
        "最优子结构": [
            "子问题的最优解包含在全局最优解中",
            "贪心选择后剩下的子问题仍然最优",
            "可以递归地应用贪心策略"
        ],
        "反证法": [
            "假设贪心算法得到的不是最优解",
            "通过修改最优解，证明贪心解更优",
            "导出矛盾，证明假设错误"
        ]
    }
    
    for method, details in proof_methods.items():
        print(f"\n{method}:")
        for detail in details:
            print(f"  • {detail}")
    
    print("\n📋 证明模板:")
    
    proof_template = [
        "1. 定义问题和贪心策略",
        "2. 证明贪心选择性质",
        "3. 证明最优子结构性质",
        "4. 用数学归纳法或交换论证",
        "5. 分析时间复杂度"
    ]
    
    for step in proof_template:
        print(f"  {step}")
    
    print("\n🎯 经典证明示例 - 活动选择问题:")
    
    activity_proof = [
        "贪心策略：选择结束时间最早的活动",
        "证明：设最优解为S，贪心解为G",
        "如果G的第一个活动不在S中，",
        "可以用G的第一个活动替换S的第一个活动，",
        "不会减少总的活动数量，",
        "因此贪心选择是正确的。"
    ]
    
    for line in activity_proof:
        print(f"  {line}")
    
    print("\n⚠️ 常见陷阱:")
    
    common_pitfalls = [
        "局部最优不一定导致全局最优",
        "需要严格的数学证明，不能靠直觉",
        "反例很重要，一个反例就能否定算法",
        "贪心策略的选择非常关键",
        "边界条件和特殊情况要特别考虑"
    ]
    
    for pitfall in common_pitfalls:
        print(f"  ⚠️ {pitfall}")

# 运行证明技巧
greedy_proof_techniques()

# ============================================================================
# 8. 贪心 vs 动态规划对比
# ============================================================================
print("\n\n⚔️ 8. 贪心 vs 动态规划对比")
print("-" * 50)

def greedy_vs_dp_comparison():
    """贪心算法与动态规划的对比"""
    
    print("🎯 相同问题的不同解法对比:")
    
    # 问题：硬币兑换
    print("\n问题1: 硬币兑换")
    
    def coin_change_greedy(coins, amount):
        """
        贪心法：优先使用大面额硬币
        注意：只对特定硬币系统有效（如1,5,10,25）
        """
        coins.sort(reverse=True)
        count = 0
        
        for coin in coins:
            if amount >= coin:
                count += amount // coin
                amount %= coin
        
        return count if amount == 0 else -1
    
    def coin_change_dp(coins, amount):
        """
        动态规划：考虑所有可能组合
        适用于任意硬币系统
        """
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        
        for coin in coins:
            for i in range(coin, amount + 1):
                if dp[i - coin] != float('inf'):
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        
        return dp[amount] if dp[amount] != float('inf') else -1
    
    # 问题：跳跃游戏（可以用贪心）vs 不规则跳跃（需要DP）
    print("\n问题2: 跳跃问题对比")
    
    def jump_greedy(nums):
        """贪心：每次跳到能达到的最远位置"""
        max_reach = 0
        for i in range(len(nums)):
            if i > max_reach:
                return False
            max_reach = max(max_reach, i + nums[i])
        return max_reach >= len(nums) - 1
    
    def jump_dp(nums):
        """DP：考虑所有可能的跳跃方案"""
        n = len(nums)
        dp = [False] * n
        dp[0] = True
        
        for i in range(n):
            if dp[i]:
                for j in range(1, min(nums[i] + 1, n - i)):
                    dp[i + j] = True
        
        return dp[n - 1]
    
    print("🔄 算法特点对比:")
    
    comparison_table = {
        "特性": ["贪心算法", "动态规划"],
        "决策方式": ["局部最优", "全局最优"],
        "是否回溯": ["不回溯", "考虑所有选择"],
        "适用条件": ["贪心选择性质", "重叠子问题"],
        "时间复杂度": ["通常较低", "可能较高"],
        "空间复杂度": ["O(1)", "O(n)或更高"],
        "实现难度": ["相对简单", "需要状态设计"]
    }
    
    for i, feature in enumerate(comparison_table["特性"]):
        if i == 0:
            print(f"  {'特性':<12} {'贪心算法':<15} {'动态规划':<15}")
            print("  " + "-" * 45)
        else:
            greedy_val = comparison_table["特性"][1] if i == 1 else list(comparison_table.values())[i][0]
            dp_val = comparison_table["特性"][1] if i == 1 else list(comparison_table.values())[i][1]
            print(f"  {feature:<12} {greedy_val:<15} {dp_val:<15}")
    
    # 测试用例
    print("\n测试结果:")
    
    # 硬币兑换测试
    coins = [1, 5, 10, 25]
    amount = 67
    
    greedy_result = coin_change_greedy(coins.copy(), amount)
    dp_result = coin_change_dp(coins, amount)
    
    print(f"  硬币兑换: 面额{coins}, 金额{amount}")
    print(f"    贪心结果: {greedy_result}枚")
    print(f"    DP结果: {dp_result}枚")
    
    # 对贪心不适用的硬币系统
    coins = [1, 3, 4]
    amount = 6
    
    greedy_result = coin_change_greedy(coins.copy(), amount)
    dp_result = coin_change_dp(coins, amount)
    
    print(f"  硬币兑换: 面额{coins}, 金额{amount}")
    print(f"    贪心结果: {greedy_result}枚 (次优)")
    print(f"    DP结果: {dp_result}枚 (最优)")
    
    # 跳跃游戏测试
    nums = [2, 3, 1, 1, 4]
    greedy_jump = jump_greedy(nums)
    dp_jump = jump_dp(nums)
    
    print(f"  跳跃游戏: {nums}")
    print(f"    贪心结果: {greedy_jump}")
    print(f"    DP结果: {dp_jump}")

# 运行对比分析
greedy_vs_dp_comparison()

# ============================================================================
# 9. 贪心算法总结
# ============================================================================
print("\n\n🎓 9. 贪心算法总结")
print("-" * 50)

def greedy_summary():
    """贪心算法知识总结"""
    
    print("🏆 贪心算法知识体系:")
    
    categories = {
        "基础问题": [
            "活动选择问题",
            "分数背包问题",
            "硬币兑换（特定系统）",
            "区间调度问题"
        ],
        "排序贪心": [
            "最大数排列",
            "摆动序列",
            "任务调度",
            "队列重建"
        ],
        "字符串贪心": [
            "移除K位数字",
            "删除重复字母",
            "分割字符串",
            "字典序问题"
        ],
        "图论贪心": [
            "最小生成树(Kruskal)",
            "最短路径(Dijkstra)",
            "拓扑排序",
            "网络流问题"
        ],
        "分发问题": [
            "分发饼干",
            "分发糖果",
            "加油站问题",
            "柠檬水找零"
        ]
    }
    
    for category, problems in categories.items():
        print(f"\n{category}:")
        for problem in problems:
            print(f"  • {problem}")
    
    print("\n💡 贪心策略选择技巧:")
    
    strategy_tips = [
        "🎯 排序：按某个关键属性排序后顺序处理",
        "📊 优先队列：动态选择当前最优元素",
        "⏰ 时间窗口：优先选择结束时间早的活动",
        "📏 长度优先：优先处理短的/长的元素",
        "💰 价值密度：按单位价值选择",
        "🔄 局部替换：用更优的元素替换当前选择"
    ]
    
    for tip in strategy_tips:
        print(f"  {tip}")
    
    print("\n⚡ 算法复杂度分析:")
    
    complexity_examples = {
        "活动选择": "O(nlogn) - 主要是排序",
        "最小生成树": "O(mlogm) - 边排序+并查集",
        "最短路径": "O((V+E)logV) - 堆操作",
        "分发问题": "O(nlogn) - 通常需要排序",
        "字符串处理": "O(n) - 单次扫描+栈操作"
    }
    
    for problem, complexity in complexity_examples.items():
        print(f"  • {problem}: {complexity}")
    
    print("\n🎯 何时使用贪心算法:")
    
    when_to_use = [
        "✅ 问题具有贪心选择性质",
        "✅ 问题具有最优子结构",
        "✅ 局部最优能导致全局最优",
        "✅ 问题可以分解为独立的子决策",
        "✅ 有明确的选择标准"
    ]
    
    when_not_to_use = [
        "❌ 需要考虑所有可能组合",
        "❌ 局部最优与全局最优冲突",
        "❌ 子问题之间有复杂依赖",
        "❌ 需要回溯或重新选择",
        "❌ 问题有多个优化目标"
    ]
    
    print("\n适用情况:")
    for item in when_to_use:
        print(f"  {item}")
    
    print("\n不适用情况:")
    for item in when_not_to_use:
        print(f"  {item}")

# 运行总结
greedy_summary()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 贪心算法教程完成！")
    print("="*70)
    
    print("\n📊 知识点覆盖:")
    coverage = [
        "✅ 贪心算法基本概念和特点",
        "✅ 活动选择和区间调度问题",
        "✅ 分发问题和资源分配",
        "✅ 排序贪心和字符串处理",
        "✅ 图论中的贪心算法应用",
        "✅ 贪心算法正确性证明技巧",
        "✅ 贪心与动态规划的对比分析",
        "✅ 实际问题的贪心策略设计"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print(f"\n🎯 学习建议:")
    learning_tips = [
        "理解贪心选择性质的重要性",
        "多练习证明贪心算法的正确性",
        "学会识别适合贪心的问题特征",
        "掌握常见的贪心策略模式",
        "注意贪心算法的局限性",
        "结合具体问题分析最优解结构"
    ]
    
    for tip in learning_tips:
        print(f"  📚 {tip}")
    
    print("\n💪 贪心让选择更明智！")
