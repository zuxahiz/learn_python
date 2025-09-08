#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据结构面试算法题

本文件包含面试中常见的数据结构相关算法题，包括：
链表操作、栈队列应用、树的遍历、图算法等
"""

import heapq
from collections import deque, defaultdict
from typing import List, Optional

print("="*70)
print("数据结构面试算法题")
print("="*70)

# ============================================================================
# 1. 链表相关面试题
# ============================================================================
print("\n🔗 1. 链表相关面试题")
print("-" * 50)

class ListNode:
    """链表节点定义"""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __repr__(self):
        """用于打印链表"""
        result = []
        current = self
        visited = set()
        
        while current and id(current) not in visited:
            visited.add(id(current))
            result.append(str(current.val))
            current = current.next
            if len(result) > 10:  # 防止过长输出
                result.append("...")
                break
        
        if current and id(current) in visited:
            result.append(f"->cycle")
        
        return " -> ".join(result)

def create_linked_list(values):
    """根据数组创建链表"""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head

def linked_list_problems():
    """链表相关面试题"""
    
    print("Q1: 反转链表")
    
    def reverse_list_iterative(head):
        """迭代反转链表"""
        prev = None
        current = head
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        return prev
    
    def reverse_list_recursive(head):
        """递归反转链表"""
        if not head or not head.next:
            return head
        
        new_head = reverse_list_recursive(head.next)
        head.next.next = head
        head.next = None
        
        return new_head
    
    # 测试反转链表
    original = create_linked_list([1, 2, 3, 4, 5])
    print(f"  原链表: {original}")
    
    reversed_iter = reverse_list_iterative(create_linked_list([1, 2, 3, 4, 5]))
    print(f"  迭代反转: {reversed_iter}")
    
    reversed_rec = reverse_list_recursive(create_linked_list([1, 2, 3, 4, 5]))
    print(f"  递归反转: {reversed_rec}")
    
    print("\nQ2: 合并两个有序链表")
    
    def merge_two_lists(l1, l2):
        """合并两个有序链表"""
        dummy = ListNode(0)
        current = dummy
        
        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next
        
        # 连接剩余部分
        current.next = l1 if l1 else l2
        
        return dummy.next
    
    # 测试合并链表
    list1 = create_linked_list([1, 2, 4])
    list2 = create_linked_list([1, 3, 4])
    merged = merge_two_lists(list1, list2)
    print(f"  合并结果: {merged}")
    
    print("\nQ3: 环形链表检测")
    
    def has_cycle(head):
        """Floyd环检测算法"""
        if not head:
            return False
        
        slow = fast = head
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                return True
        
        return False
    
    def detect_cycle_start(head):
        """找到环的起始节点"""
        if not head:
            return None
        
        slow = fast = head
        
        # 第一阶段：检测是否有环
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                break
        else:
            return None  # 无环
        
        # 第二阶段：找到环的起点
        slow = head
        while slow != fast:
            slow = slow.next
            fast = fast.next
        
        return slow
    
    # 测试环检测
    no_cycle_list = create_linked_list([1, 2, 3, 4, 5])
    print(f"  无环链表检测: {has_cycle(no_cycle_list)}")
    
    # 创建有环链表
    cycle_list = create_linked_list([3, 2, 0, -4])
    # 让最后一个节点指向索引1的节点（值为2）
    tail = cycle_list
    second_node = cycle_list.next
    while tail.next:
        tail = tail.next
    tail.next = second_node
    
    print(f"  有环链表检测: {has_cycle(cycle_list)}")
    cycle_start = detect_cycle_start(cycle_list)
    print(f"  环起始节点值: {cycle_start.val if cycle_start else None}")
    
    print("\nQ4: 删除链表倒数第N个节点")
    
    def remove_nth_from_end(head, n):
        """双指针法删除倒数第n个节点"""
        dummy = ListNode(0)
        dummy.next = head
        
        first = second = dummy
        
        # first指针先移动n+1步
        for _ in range(n + 1):
            first = first.next
        
        # 两指针同时移动直到first到达末尾
        while first:
            first = first.next
            second = second.next
        
        # 删除倒数第n个节点
        second.next = second.next.next
        
        return dummy.next
    
    # 测试删除倒数第N个节点
    test_list = create_linked_list([1, 2, 3, 4, 5])
    print(f"  原链表: {test_list}")
    result = remove_nth_from_end(test_list, 2)
    print(f"  删除倒数第2个: {result}")

# 运行链表问题
linked_list_problems()

# ============================================================================
# 2. 栈和队列面试题
# ============================================================================
print("\n\n📚 2. 栈和队列面试题")
print("-" * 50)

def stack_queue_problems():
    """栈和队列相关面试题"""
    
    print("Q5: 有效的括号")
    
    def is_valid_parentheses(s):
        """检查括号是否有效"""
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}
        
        for char in s:
            if char in mapping:
                # 右括号
                if not stack or stack.pop() != mapping[char]:
                    return False
            else:
                # 左括号
                stack.append(char)
        
        return not stack
    
    # 测试括号匹配
    test_cases = ["()", "()[]{}", "(]", "([)]", "{[]}"]
    for test in test_cases:
        result = is_valid_parentheses(test)
        print(f"  '{test}': {result}")
    
    print("\nQ6: 用栈实现队列")
    
    class MyQueue:
        """用栈实现队列"""
        
        def __init__(self):
            self.input_stack = []
            self.output_stack = []
        
        def push(self, x):
            """入队"""
            self.input_stack.append(x)
        
        def pop(self):
            """出队"""
            self.peek()
            return self.output_stack.pop()
        
        def peek(self):
            """查看队首元素"""
            if not self.output_stack:
                while self.input_stack:
                    self.output_stack.append(self.input_stack.pop())
            return self.output_stack[-1]
        
        def empty(self):
            """判断队列是否为空"""
            return not self.input_stack and not self.output_stack
    
    # 测试用栈实现队列
    queue = MyQueue()
    operations = [
        ("push", 1), ("push", 2), ("peek", None),
        ("pop", None), ("empty", None)
    ]
    
    print("  队列操作序列:")
    for op, val in operations:
        if op == "push":
            queue.push(val)
            print(f"    push({val})")
        elif op == "pop":
            result = queue.pop()
            print(f"    pop() -> {result}")
        elif op == "peek":
            result = queue.peek()
            print(f"    peek() -> {result}")
        elif op == "empty":
            result = queue.empty()
            print(f"    empty() -> {result}")
    
    print("\nQ7: 每日温度")
    
    def daily_temperatures(temperatures):
        """找到下一个更高温度的天数"""
        result = [0] * len(temperatures)
        stack = []  # 存储索引
        
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                prev_index = stack.pop()
                result[prev_index] = i - prev_index
            stack.append(i)
        
        return result
    
    # 测试每日温度
    temps = [73, 74, 75, 71, 69, 72, 76, 73]
    result = daily_temperatures(temps)
    print(f"  温度: {temps}")
    print(f"  等待天数: {result}")
    
    print("\nQ8: 滑动窗口最大值")
    
    def max_sliding_window(nums, k):
        """滑动窗口最大值"""
        from collections import deque
        
        result = []
        dq = deque()  # 存储数组索引，保持递减顺序
        
        for i, num in enumerate(nums):
            # 移除窗口外的元素
            while dq and dq[0] <= i - k:
                dq.popleft()
            
            # 移除所有小于当前元素的元素
            while dq and nums[dq[-1]] < num:
                dq.pop()
            
            dq.append(i)
            
            # 当窗口大小达到k时，记录最大值
            if i >= k - 1:
                result.append(nums[dq[0]])
        
        return result
    
    # 测试滑动窗口最大值
    test_nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    max_values = max_sliding_window(test_nums, k)
    print(f"  数组: {test_nums}, k={k}")
    print(f"  滑动窗口最大值: {max_values}")

# 运行栈队列问题
stack_queue_problems()

# ============================================================================
# 3. 树的面试题
# ============================================================================
print("\n\n🌳 3. 树的面试题")
print("-" * 50)

class TreeNode:
    """二叉树节点定义"""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def tree_problems():
    """树相关面试题"""
    
    print("Q9: 二叉树的最大深度")
    
    def max_depth_recursive(root):
        """递归求最大深度"""
        if not root:
            return 0
        
        left_depth = max_depth_recursive(root.left)
        right_depth = max_depth_recursive(root.right)
        
        return max(left_depth, right_depth) + 1
    
    def max_depth_iterative(root):
        """迭代求最大深度"""
        if not root:
            return 0
        
        stack = [(root, 1)]
        max_depth = 0
        
        while stack:
            node, depth = stack.pop()
            max_depth = max(max_depth, depth)
            
            if node.left:
                stack.append((node.left, depth + 1))
            if node.right:
                stack.append((node.right, depth + 1))
        
        return max_depth
    
    # 创建测试树
    #       3
    #      / \
    #     9   20
    #        /  \
    #       15   7
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    
    recursive_depth = max_depth_recursive(root)
    iterative_depth = max_depth_iterative(root)
    print(f"  递归求深度: {recursive_depth}")
    print(f"  迭代求深度: {iterative_depth}")
    
    print("\nQ10: 验证二叉搜索树")
    
    def is_valid_bst(root):
        """验证BST"""
        def validate(node, min_val, max_val):
            if not node:
                return True
            
            if node.val <= min_val or node.val >= max_val:
                return False
            
            return (validate(node.left, min_val, node.val) and
                    validate(node.right, node.val, max_val))
        
        return validate(root, float('-inf'), float('inf'))
    
    def is_valid_bst_inorder(root):
        """中序遍历验证BST"""
        def inorder(node):
            if not node:
                return []
            return inorder(node.left) + [node.val] + inorder(node.right)
        
        values = inorder(root)
        return all(values[i] < values[i + 1] for i in range(len(values) - 1))
    
    # 测试BST验证
    bst_root = TreeNode(5)
    bst_root.left = TreeNode(3)
    bst_root.right = TreeNode(8)
    bst_root.left.left = TreeNode(2)
    bst_root.left.right = TreeNode(4)
    bst_root.right.left = TreeNode(7)
    bst_root.right.right = TreeNode(9)
    
    print(f"  BST验证(递归): {is_valid_bst(bst_root)}")
    print(f"  BST验证(中序): {is_valid_bst_inorder(bst_root)}")
    
    print("\nQ11: 二叉树的层序遍历")
    
    def level_order(root):
        """层序遍历"""
        if not root:
            return []
        
        result = []
        queue = deque([root])
        
        while queue:
            level_size = len(queue)
            current_level = []
            
            for _ in range(level_size):
                node = queue.popleft()
                current_level.append(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            result.append(current_level)
        
        return result
    
    def zigzag_level_order(root):
        """之字形层序遍历"""
        if not root:
            return []
        
        result = []
        queue = deque([root])
        left_to_right = True
        
        while queue:
            level_size = len(queue)
            current_level = deque()
            
            for _ in range(level_size):
                node = queue.popleft()
                
                if left_to_right:
                    current_level.append(node.val)
                else:
                    current_level.appendleft(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            result.append(list(current_level))
            left_to_right = not left_to_right
        
        return result
    
    # 测试层序遍历
    level_order_result = level_order(root)
    zigzag_result = zigzag_level_order(root)
    print(f"  层序遍历: {level_order_result}")
    print(f"  之字形遍历: {zigzag_result}")
    
    print("\nQ12: 二叉树的最近公共祖先")
    
    def lowest_common_ancestor(root, p, q):
        """找最近公共祖先"""
        if not root or root == p or root == q:
            return root
        
        left = lowest_common_ancestor(root.left, p, q)
        right = lowest_common_ancestor(root.right, p, q)
        
        if left and right:
            return root
        
        return left if left else right
    
    # 测试最近公共祖先
    p_node = root.left  # 节点9
    q_node = root.right.left  # 节点15
    lca = lowest_common_ancestor(root, p_node, q_node)
    print(f"  节点{p_node.val}和{q_node.val}的LCA: {lca.val if lca else None}")

# 运行树问题
tree_problems()

# ============================================================================
# 4. 堆相关面试题
# ============================================================================
print("\n\n🏔️ 4. 堆相关面试题")
print("-" * 50)

def heap_problems():
    """堆相关面试题"""
    
    print("Q13: 数组中的第K个最大元素")
    
    def find_kth_largest_sort(nums, k):
        """排序方法 - O(nlogn)"""
        nums.sort(reverse=True)
        return nums[k - 1]
    
    def find_kth_largest_heap(nums, k):
        """最小堆方法 - O(nlogk)"""
        import heapq
        
        # 维护大小为k的最小堆
        heap = []
        
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)
        
        return heap[0]
    
    def find_kth_largest_quickselect(nums, k):
        """快速选择算法 - 平均O(n)"""
        def quickselect(left, right, k_smallest):
            if left == right:
                return nums[left]
            
            # 随机选择枢轴
            import random
            pivot_index = random.randint(left, right)
            nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
            
            # 分区
            pivot_index = partition(left, right)
            
            if k_smallest == pivot_index:
                return nums[k_smallest]
            elif k_smallest < pivot_index:
                return quickselect(left, pivot_index - 1, k_smallest)
            else:
                return quickselect(pivot_index + 1, right, k_smallest)
        
        def partition(left, right):
            pivot = nums[right]
            i = left
            
            for j in range(left, right):
                if nums[j] < pivot:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
            
            nums[i], nums[right] = nums[right], nums[i]
            return i
        
        # 第k大等于第(n-k)小
        return quickselect(0, len(nums) - 1, len(nums) - k)
    
    # 测试第K大元素
    test_nums = [3, 2, 1, 5, 6, 4]
    k = 2
    
    sort_result = find_kth_largest_sort(test_nums.copy(), k)
    heap_result = find_kth_largest_heap(test_nums.copy(), k)
    quickselect_result = find_kth_largest_quickselect(test_nums.copy(), k)
    
    print(f"  数组: {test_nums}, k={k}")
    print(f"  排序方法: {sort_result}")
    print(f"  堆方法: {heap_result}")
    print(f"  快速选择: {quickselect_result}")
    
    print("\nQ14: 前K个高频元素")
    
    def top_k_frequent(nums, k):
        """找前k个高频元素"""
        from collections import Counter
        import heapq
        
        # 统计频率
        count = Counter(nums)
        
        # 使用最小堆维护前k个高频元素
        heap = []
        
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [num for freq, num in heap]
    
    def top_k_frequent_bucket_sort(nums, k):
        """桶排序方法"""
        from collections import Counter
        
        count = Counter(nums)
        
        # 创建桶，索引表示频率
        buckets = [[] for _ in range(len(nums) + 1)]
        
        for num, freq in count.items():
            buckets[freq].append(num)
        
        # 从高频率到低频率收集结果
        result = []
        for i in range(len(buckets) - 1, -1, -1):
            for num in buckets[i]:
                if len(result) < k:
                    result.append(num)
        
        return result
    
    # 测试前k高频元素
    test_nums = [1, 1, 1, 2, 2, 3]
    k = 2
    
    heap_result = top_k_frequent(test_nums, k)
    bucket_result = top_k_frequent_bucket_sort(test_nums, k)
    
    print(f"  数组: {test_nums}, k={k}")
    print(f"  堆方法: {heap_result}")
    print(f"  桶排序: {bucket_result}")
    
    print("\nQ15: 合并K个升序链表")
    
    def merge_k_lists(lists):
        """合并k个有序链表"""
        import heapq
        
        if not lists:
            return None
        
        # 最小堆
        heap = []
        
        # 将每个链表的第一个节点加入堆
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))
        
        dummy = ListNode(0)
        current = dummy
        
        while heap:
            val, list_idx, node = heapq.heappop(heap)
            
            current.next = node
            current = current.next
            
            # 将下一个节点加入堆
            if node.next:
                heapq.heappush(heap, (node.next.val, list_idx, node.next))
        
        return dummy.next
    
    # 测试合并k个链表
    list1 = create_linked_list([1, 4, 5])
    list2 = create_linked_list([1, 3, 4])
    list3 = create_linked_list([2, 6])
    
    merged_result = merge_k_lists([list1, list2, list3])
    print(f"  合并结果: {merged_result}")

# 运行堆问题
heap_problems()

# ============================================================================
# 5. 图的面试题
# ============================================================================
print("\n\n🕸️ 5. 图的面试题")
print("-" * 50)

def graph_problems():
    """图相关面试题"""
    
    print("Q16: 岛屿数量")
    
    def num_islands(grid):
        """计算岛屿数量"""
        if not grid:
            return 0
        
        def dfs(i, j):
            if (i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or
                grid[i][j] != '1'):
                return
            
            grid[i][j] = '0'  # 标记为已访问
            
            # 访问四个方向
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)
        
        count = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    count += 1
                    dfs(i, j)
        
        return count
    
    # 测试岛屿数量
    test_grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    
    islands_count = num_islands([row[:] for row in test_grid])  # 复制避免修改原数据
    print(f"  岛屿数量: {islands_count}")
    
    print("\nQ17: 课程表问题")
    
    def can_finish(num_courses, prerequisites):
        """判断是否能完成所有课程（拓扑排序）"""
        # 构建图和入度数组
        graph = defaultdict(list)
        in_degree = [0] * num_courses
        
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course] += 1
        
        # BFS拓扑排序
        queue = deque([i for i in range(num_courses) if in_degree[i] == 0])
        completed = 0
        
        while queue:
            course = queue.popleft()
            completed += 1
            
            for next_course in graph[course]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    queue.append(next_course)
        
        return completed == num_courses
    
    def find_order(num_courses, prerequisites):
        """返回课程学习顺序"""
        graph = defaultdict(list)
        in_degree = [0] * num_courses
        
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course] += 1
        
        queue = deque([i for i in range(num_courses) if in_degree[i] == 0])
        order = []
        
        while queue:
            course = queue.popleft()
            order.append(course)
            
            for next_course in graph[course]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    queue.append(next_course)
        
        return order if len(order) == num_courses else []
    
    # 测试课程表问题
    prerequisites1 = [[1, 0]]
    prerequisites2 = [[1, 0], [0, 1]]
    
    print(f"  能完成课程(2, {prerequisites1}): {can_finish(2, prerequisites1)}")
    print(f"  能完成课程(2, {prerequisites2}): {can_finish(2, prerequisites2)}")
    
    order1 = find_order(2, prerequisites1)
    order2 = find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    
    print(f"  学习顺序1: {order1}")
    print(f"  学习顺序2: {order2}")
    
    print("\nQ18: 克隆图")
    
    class GraphNode:
        """图节点定义"""
        def __init__(self, val=0, neighbors=None):
            self.val = val
            self.neighbors = neighbors if neighbors is not None else []
    
    def clone_graph(node):
        """克隆图"""
        if not node:
            return None
        
        # 使用哈希表存储原节点到克隆节点的映射
        cloned = {}
        
        def dfs(original):
            if original in cloned:
                return cloned[original]
            
            # 创建克隆节点
            clone = GraphNode(original.val)
            cloned[original] = clone
            
            # 递归克隆邻居节点
            for neighbor in original.neighbors:
                clone.neighbors.append(dfs(neighbor))
            
            return clone
        
        return dfs(node)
    
    # 创建测试图并克隆
    node1 = GraphNode(1)
    node2 = GraphNode(2)
    node3 = GraphNode(3)
    node4 = GraphNode(4)
    
    node1.neighbors = [node2, node4]
    node2.neighbors = [node1, node3]
    node3.neighbors = [node2, node4]
    node4.neighbors = [node1, node3]
    
    cloned_graph = clone_graph(node1)
    print(f"  原图节点1的邻居数: {len(node1.neighbors)}")
    print(f"  克隆图节点1的邻居数: {len(cloned_graph.neighbors)}")
    print(f"  是否为不同对象: {node1 is not cloned_graph}")

# 运行图问题
graph_problems()

# ============================================================================
# 6. 面试技巧总结
# ============================================================================
print("\n\n🎯 6. 数据结构面试技巧总结")
print("-" * 50)

def interview_tips_summary():
    """面试技巧总结"""
    
    print("🏆 数据结构面试要点:")
    
    key_topics = {
        "链表问题": [
            "双指针技巧（快慢指针、前后指针）",
            "虚拟头节点简化边界处理",
            "递归vs迭代的权衡",
            "环检测和环处理"
        ],
        "栈队列问题": [
            "单调栈解决Next Greater Element类问题",
            "用栈实现递归的迭代版本",
            "滑动窗口最值问题的deque解法",
            "表达式求值和括号匹配"
        ],
        "树的问题": [
            "递归思维：分解为子问题",
            "层序遍历的BFS应用",
            "前中后序遍历的特点和应用",
            "BST性质的灵活运用"
        ],
        "堆的问题": [
            "Top K问题的经典解法",
            "最小堆vs最大堆的选择",
            "堆排序和快速选择的比较",
            "优先队列在图算法中的应用"
        ],
        "图的问题": [
            "DFS vs BFS的选择",
            "拓扑排序检测环和依赖关系",
            "并查集处理连通性问题",
            "最短路径算法的应用场景"
        ]
    }
    
    for category, tips in key_topics.items():
        print(f"\n{category}:")
        for tip in tips:
            print(f"  • {tip}")
    
    print("\n💡 解题方法论:")
    
    methodology = [
        "🎯 理解问题本质，识别数据结构模式",
        "📊 分析时间空间复杂度要求",
        "🔧 选择合适的数据结构",
        "🧪 考虑边界情况和特殊输入",
        "🚀 从暴力解法开始，逐步优化",
        "💬 与面试官沟通思路和权衡"
    ]
    
    for method in methodology:
        print(f"  {method}")
    
    print("\n🔥 高频考点:")
    
    hot_topics = [
        "链表反转和合并",
        "二叉树的各种遍历",
        "括号匹配和表达式求值",
        "Top K问题和堆的应用",
        "岛屿问题和DFS/BFS",
        "拓扑排序和环检测",
        "LRU缓存的实现",
        "滑动窗口最值问题"
    ]
    
    for topic in hot_topics:
        print(f"  🔥 {topic}")

# 运行面试技巧总结
interview_tips_summary()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 数据结构面试算法题完成！")
    print("="*70)
    
    print("\n📊 题目覆盖:")
    coverage = [
        "✅ 链表操作：反转、合并、环检测、删除节点",
        "✅ 栈队列应用：括号匹配、温度问题、滑动窗口",
        "✅ 二叉树算法：深度、验证BST、层序遍历、LCA",
        "✅ 堆的应用：Top K问题、合并链表、频率统计",
        "✅ 图算法：岛屿问题、拓扑排序、图克隆",
        "✅ 解题技巧和面试策略总结"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print("\n💪 准备充分，面试必胜！")
