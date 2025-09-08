#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python数据结构教程 - 树和图

本文件实现和介绍非线性数据结构：
二叉树、二叉搜索树、平衡树、图的表示和遍历算法
"""

from typing import Any, Optional, List, Dict, Set
from collections import deque, defaultdict
import heapq

print("="*60)
print("Python树和图数据结构教程")
print("="*60)

# 1. 二叉树基础
print("\n1. 二叉树基础")
print("-" * 40)

class TreeNode:
    """二叉树节点"""
    
    def __init__(self, val: Any = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right
    
    def __str__(self):
        return str(self.val)

class BinaryTree:
    """二叉树实现"""
    
    def __init__(self, root: Optional[TreeNode] = None):
        self.root = root
    
    def insert_level_order(self, values: List[Any]) -> None:
        """按层序插入节点"""
        if not values:
            return
        
        self.root = TreeNode(values[0])
        queue = deque([self.root])
        i = 1
        
        while queue and i < len(values):
            node = queue.popleft()
            
            # 插入左子节点
            if i < len(values) and values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1
            
            # 插入右子节点
            if i < len(values) and values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1
    
    def inorder_traversal(self, node: Optional[TreeNode] = None) -> List[Any]:
        """中序遍历（左-根-右）"""
        if node is None:
            node = self.root
        
        result = []
        if node:
            result.extend(self.inorder_traversal(node.left))
            result.append(node.val)
            result.extend(self.inorder_traversal(node.right))
        
        return result
    
    def preorder_traversal(self, node: Optional[TreeNode] = None) -> List[Any]:
        """前序遍历（根-左-右）"""
        if node is None:
            node = self.root
        
        result = []
        if node:
            result.append(node.val)
            result.extend(self.preorder_traversal(node.left))
            result.extend(self.preorder_traversal(node.right))
        
        return result
    
    def postorder_traversal(self, node: Optional[TreeNode] = None) -> List[Any]:
        """后序遍历（左-右-根）"""
        if node is None:
            node = self.root
        
        result = []
        if node:
            result.extend(self.postorder_traversal(node.left))
            result.extend(self.postorder_traversal(node.right))
            result.append(node.val)
        
        return result
    
    def level_order_traversal(self) -> List[List[Any]]:
        """层序遍历"""
        if not self.root:
            return []
        
        result = []
        queue = deque([self.root])
        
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
    
    def height(self, node: Optional[TreeNode] = None) -> int:
        """计算树的高度"""
        if node is None:
            node = self.root
        
        if not node:
            return -1
        
        return 1 + max(self.height(node.left), self.height(node.right))
    
    def size(self, node: Optional[TreeNode] = None) -> int:
        """计算树的节点数量"""
        if node is None:
            node = self.root
        
        if not node:
            return 0
        
        return 1 + self.size(node.left) + self.size(node.right)

# 测试二叉树
print("二叉树基本操作:")
bt = BinaryTree()
bt.insert_level_order([1, 2, 3, 4, 5, 6, 7])

print(f"  前序遍历: {bt.preorder_traversal()}")
print(f"  中序遍历: {bt.inorder_traversal()}")
print(f"  后序遍历: {bt.postorder_traversal()}")
print(f"  层序遍历: {bt.level_order_traversal()}")
print(f"  树高度: {bt.height()}")
print(f"  节点数量: {bt.size()}")

# 2. 二叉搜索树 (BST)
print("\n2. 二叉搜索树 (BST)")
print("-" * 40)

class BST:
    """二叉搜索树实现"""
    
    def __init__(self):
        self.root = None
    
    def insert(self, val: Any) -> None:
        """插入节点"""
        self.root = self._insert_recursive(self.root, val)
    
    def _insert_recursive(self, node: Optional[TreeNode], val: Any) -> TreeNode:
        """递归插入"""
        if not node:
            return TreeNode(val)
        
        if val < node.val:
            node.left = self._insert_recursive(node.left, val)
        elif val > node.val:
            node.right = self._insert_recursive(node.right, val)
        
        return node
    
    def search(self, val: Any) -> bool:
        """搜索节点"""
        return self._search_recursive(self.root, val)
    
    def _search_recursive(self, node: Optional[TreeNode], val: Any) -> bool:
        """递归搜索"""
        if not node:
            return False
        
        if val == node.val:
            return True
        elif val < node.val:
            return self._search_recursive(node.left, val)
        else:
            return self._search_recursive(node.right, val)
    
    def delete(self, val: Any) -> None:
        """删除节点"""
        self.root = self._delete_recursive(self.root, val)
    
    def _delete_recursive(self, node: Optional[TreeNode], val: Any) -> Optional[TreeNode]:
        """递归删除"""
        if not node:
            return node
        
        if val < node.val:
            node.left = self._delete_recursive(node.left, val)
        elif val > node.val:
            node.right = self._delete_recursive(node.right, val)
        else:
            # 找到要删除的节点
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            
            # 节点有两个子节点：找到右子树的最小值
            min_node = self._find_min(node.right)
            node.val = min_node.val
            node.right = self._delete_recursive(node.right, min_node.val)
        
        return node
    
    def _find_min(self, node: TreeNode) -> TreeNode:
        """找到最小值节点"""
        while node.left:
            node = node.left
        return node
    
    def inorder(self) -> List[Any]:
        """中序遍历（得到有序序列）"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: Optional[TreeNode], result: List[Any]) -> None:
        """递归中序遍历"""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.val)
            self._inorder_recursive(node.right, result)

# 测试二叉搜索树
print("二叉搜索树操作:")
bst = BST()
values = [50, 30, 70, 20, 40, 60, 80]

for val in values:
    bst.insert(val)
print(f"  插入序列: {values}")
print(f"  中序遍历(有序): {bst.inorder()}")

print(f"  搜索40: {bst.search(40)}")
print(f"  搜索25: {bst.search(25)}")

bst.delete(30)
print(f"  删除30后: {bst.inorder()}")

# 3. 平衡二叉树 (AVL树基础)
print("\n3. AVL树基础")
print("-" * 40)

class AVLNode:
    """AVL树节点"""
    
    def __init__(self, val: Any):
        self.val = val
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    """AVL树实现（简化版）"""
    
    def __init__(self):
        self.root = None
    
    def get_height(self, node: Optional[AVLNode]) -> int:
        """获取节点高度"""
        if not node:
            return 0
        return node.height
    
    def get_balance(self, node: Optional[AVLNode]) -> int:
        """获取平衡因子"""
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)
    
    def update_height(self, node: AVLNode) -> None:
        """更新节点高度"""
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
    
    def rotate_right(self, y: AVLNode) -> AVLNode:
        """右旋转"""
        x = y.left
        T2 = x.right
        
        # 执行旋转
        x.right = y
        y.left = T2
        
        # 更新高度
        self.update_height(y)
        self.update_height(x)
        
        return x
    
    def rotate_left(self, x: AVLNode) -> AVLNode:
        """左旋转"""
        y = x.right
        T2 = y.left
        
        # 执行旋转
        y.left = x
        x.right = T2
        
        # 更新高度
        self.update_height(x)
        self.update_height(y)
        
        return y
    
    def insert(self, val: Any) -> None:
        """插入节点"""
        self.root = self._insert_recursive(self.root, val)
    
    def _insert_recursive(self, node: Optional[AVLNode], val: Any) -> AVLNode:
        """递归插入并保持平衡"""
        # 标准BST插入
        if not node:
            return AVLNode(val)
        
        if val < node.val:
            node.left = self._insert_recursive(node.left, val)
        elif val > node.val:
            node.right = self._insert_recursive(node.right, val)
        else:
            return node  # 相等值，不插入
        
        # 更新高度
        self.update_height(node)
        
        # 获取平衡因子
        balance = self.get_balance(node)
        
        # 左左情况
        if balance > 1 and val < node.left.val:
            return self.rotate_right(node)
        
        # 右右情况
        if balance < -1 and val > node.right.val:
            return self.rotate_left(node)
        
        # 左右情况
        if balance > 1 and val > node.left.val:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        
        # 右左情况
        if balance < -1 and val < node.right.val:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        
        return node
    
    def inorder(self) -> List[Any]:
        """中序遍历"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: Optional[AVLNode], result: List[Any]) -> None:
        """递归中序遍历"""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.val)
            self._inorder_recursive(node.right, result)

# 测试AVL树
print("AVL树操作:")
avl = AVLTree()
values = [10, 20, 30, 40, 50, 25]

for val in values:
    avl.insert(val)
print(f"  插入序列: {values}")
print(f"  平衡后中序遍历: {avl.inorder()}")

# 4. 堆 (优先队列)
print("\n4. 堆 (优先队列)")
print("-" * 40)

class MinHeap:
    """最小堆实现"""
    
    def __init__(self):
        self.heap = []
    
    def parent(self, i: int) -> int:
        """父节点索引"""
        return (i - 1) // 2
    
    def left_child(self, i: int) -> int:
        """左子节点索引"""
        return 2 * i + 1
    
    def right_child(self, i: int) -> int:
        """右子节点索引"""
        return 2 * i + 2
    
    def swap(self, i: int, j: int) -> None:
        """交换元素"""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
    
    def insert(self, val: Any) -> None:
        """插入元素"""
        self.heap.append(val)
        self._heapify_up(len(self.heap) - 1)
    
    def _heapify_up(self, i: int) -> None:
        """向上调整堆"""
        while i > 0 and self.heap[self.parent(i)] > self.heap[i]:
            self.swap(i, self.parent(i))
            i = self.parent(i)
    
    def extract_min(self) -> Any:
        """提取最小元素"""
        if not self.heap:
            raise IndexError("堆为空")
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        min_val = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        
        return min_val
    
    def _heapify_down(self, i: int) -> None:
        """向下调整堆"""
        min_index = i
        left = self.left_child(i)
        right = self.right_child(i)
        
        if left < len(self.heap) and self.heap[left] < self.heap[min_index]:
            min_index = left
        
        if right < len(self.heap) and self.heap[right] < self.heap[min_index]:
            min_index = right
        
        if min_index != i:
            self.swap(i, min_index)
            self._heapify_down(min_index)
    
    def peek(self) -> Any:
        """查看最小元素"""
        if not self.heap:
            raise IndexError("堆为空")
        return self.heap[0]
    
    def size(self) -> int:
        """堆大小"""
        return len(self.heap)
    
    def is_empty(self) -> bool:
        """是否为空"""
        return len(self.heap) == 0

# 测试最小堆
print("最小堆操作:")
min_heap = MinHeap()
values = [5, 3, 8, 1, 9, 2, 7]

for val in values:
    min_heap.insert(val)
print(f"  插入序列: {values}")
print(f"  堆结构: {min_heap.heap}")

print(f"  提取最小元素:")
while not min_heap.is_empty():
    min_val = min_heap.extract_min()
    print(f"    {min_val}")

# 5. 图的基础表示
print("\n5. 图的基础表示")
print("-" * 40)

class Graph:
    """图的邻接表表示"""
    
    def __init__(self, directed: bool = False):
        self.graph = defaultdict(list)
        self.directed = directed
    
    def add_edge(self, u: Any, v: Any, weight: float = 1) -> None:
        """添加边"""
        self.graph[u].append((v, weight))
        if not self.directed:
            self.graph[v].append((u, weight))
    
    def get_vertices(self) -> Set[Any]:
        """获取所有顶点"""
        vertices = set(self.graph.keys())
        for neighbors in self.graph.values():
            for neighbor, _ in neighbors:
                vertices.add(neighbor)
        return vertices
    
    def get_neighbors(self, vertex: Any) -> List[tuple]:
        """获取邻接顶点"""
        return self.graph[vertex]
    
    def has_edge(self, u: Any, v: Any) -> bool:
        """检查是否存在边"""
        for neighbor, _ in self.graph[u]:
            if neighbor == v:
                return True
        return False
    
    def dfs(self, start: Any) -> List[Any]:
        """深度优先搜索"""
        visited = set()
        result = []
        
        def dfs_recursive(vertex):
            visited.add(vertex)
            result.append(vertex)
            
            for neighbor, _ in self.graph[vertex]:
                if neighbor not in visited:
                    dfs_recursive(neighbor)
        
        dfs_recursive(start)
        return result
    
    def bfs(self, start: Any) -> List[Any]:
        """广度优先搜索"""
        visited = set()
        result = []
        queue = deque([start])
        visited.add(start)
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            for neighbor, _ in self.graph[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return result
    
    def find_path(self, start: Any, end: Any) -> Optional[List[Any]]:
        """查找路径（BFS）"""
        if start == end:
            return [start]
        
        visited = set()
        queue = deque([(start, [start])])
        visited.add(start)
        
        while queue:
            vertex, path = queue.popleft()
            
            for neighbor, _ in self.graph[vertex]:
                if neighbor == end:
                    return path + [neighbor]
                
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        return None
    
    def is_connected(self) -> bool:
        """检查图是否连通"""
        if not self.graph:
            return True
        
        vertices = self.get_vertices()
        start_vertex = next(iter(vertices))
        visited = set(self.dfs(start_vertex))
        
        return len(visited) == len(vertices)

# 测试图操作
print("图的基本操作:")
g = Graph()

# 添加边
edges = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('D', 'E')]
for u, v in edges:
    g.add_edge(u, v)

print(f"  添加边: {edges}")
print(f"  所有顶点: {sorted(g.get_vertices())}")
print(f"  DFS遍历(从A): {g.dfs('A')}")
print(f"  BFS遍历(从A): {g.bfs('A')}")
print(f"  A到E的路径: {g.find_path('A', 'E')}")
print(f"  图是否连通: {g.is_connected()}")

# 6. 加权图和最短路径
print("\n6. 加权图和最短路径")
print("-" * 40)

class WeightedGraph(Graph):
    """加权图"""
    
    def dijkstra(self, start: Any) -> Dict[Any, float]:
        """Dijkstra最短路径算法"""
        distances = {vertex: float('infinity') for vertex in self.get_vertices()}
        distances[start] = 0
        
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_distance, current_vertex = heapq.heappop(pq)
            
            if current_vertex in visited:
                continue
            
            visited.add(current_vertex)
            
            for neighbor, weight in self.graph[current_vertex]:
                distance = current_distance + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances
    
    def bellman_ford(self, start: Any) -> tuple:
        """Bellman-Ford算法（处理负权边）"""
        vertices = self.get_vertices()
        distances = {vertex: float('infinity') for vertex in vertices}
        distances[start] = 0
        
        # 松弛边 V-1 次
        for _ in range(len(vertices) - 1):
            for u in vertices:
                for v, weight in self.graph[u]:
                    if distances[u] != float('infinity') and distances[u] + weight < distances[v]:
                        distances[v] = distances[u] + weight
        
        # 检查负环
        for u in vertices:
            for v, weight in self.graph[u]:
                if distances[u] != float('infinity') and distances[u] + weight < distances[v]:
                    return distances, False  # 存在负环
        
        return distances, True

# 测试加权图
print("加权图和最短路径:")
wg = WeightedGraph(directed=True)

# 添加加权边
weighted_edges = [
    ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1),
    ('B', 'D', 5), ('C', 'D', 8), ('C', 'E', 10),
    ('D', 'E', 2)
]

for u, v, w in weighted_edges:
    wg.add_edge(u, v, w)

print(f"  加权边: {weighted_edges}")

# Dijkstra算法
distances = wg.dijkstra('A')
print(f"  从A出发的最短距离:")
for vertex, distance in sorted(distances.items()):
    print(f"    到{vertex}: {distance}")

# 7. 图的应用：拓扑排序
print("\n7. 拓扑排序")
print("-" * 40)

class DAG(Graph):
    """有向无环图"""
    
    def __init__(self):
        super().__init__(directed=True)
    
    def topological_sort(self) -> List[Any]:
        """拓扑排序（Kahn算法）"""
        # 计算入度
        in_degree = {vertex: 0 for vertex in self.get_vertices()}
        
        for vertex in self.graph:
            for neighbor, _ in self.graph[vertex]:
                in_degree[neighbor] += 1
        
        # 将入度为0的顶点加入队列
        queue = deque([vertex for vertex, degree in in_degree.items() if degree == 0])
        result = []
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            # 减少相邻顶点的入度
            for neighbor, _ in self.graph[vertex]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        
        # 检查是否存在环
        if len(result) != len(self.get_vertices()):
            raise ValueError("图中存在环，无法进行拓扑排序")
        
        return result

# 测试拓扑排序
print("拓扑排序示例（课程依赖）:")
dag = DAG()

# 课程依赖关系
course_deps = [
    ('数学基础', '线性代数'),
    ('数学基础', '概率论'),
    ('线性代数', '机器学习'),
    ('概率论', '机器学习'),
    ('编程基础', '数据结构'),
    ('数据结构', '算法'),
    ('机器学习', '深度学习'),
    ('算法', '深度学习')
]

for prereq, course in course_deps:
    dag.add_edge(prereq, course)

print(f"  课程依赖: {course_deps}")
try:
    topo_order = dag.topological_sort()
    print(f"  学习顺序: {topo_order}")
except ValueError as e:
    print(f"  错误: {e}")

# 8. 图算法应用实例
print("\n8. 图算法应用实例")
print("-" * 40)

def social_network_analysis():
    """社交网络分析示例"""
    print("社交网络分析:")
    
    # 创建社交网络图
    social_graph = Graph()
    
    # 添加好友关系
    friendships = [
        ('Alice', 'Bob'), ('Alice', 'Charlie'),
        ('Bob', 'David'), ('Charlie', 'David'),
        ('David', 'Eve'), ('Eve', 'Frank'),
        ('Charlie', 'Grace')
    ]
    
    for person1, person2 in friendships:
        social_graph.add_edge(person1, person2)
    
    print(f"  好友关系: {friendships}")
    
    # 分析网络特性
    all_people = social_graph.get_vertices()
    print(f"  总人数: {len(all_people)}")
    
    # 计算每个人的好友数量
    friend_counts = {}
    for person in all_people:
        friend_counts[person] = len(social_graph.get_neighbors(person))
    
    # 找出最受欢迎的人
    most_popular = max(friend_counts, key=friend_counts.get)
    print(f"  最受欢迎: {most_popular} ({friend_counts[most_popular]} 个好友)")
    
    # 计算两人之间的关系距离
    def relationship_distance(person1, person2):
        path = social_graph.find_path(person1, person2)
        return len(path) - 1 if path else float('infinity')
    
    print(f"  Alice到Frank的关系距离: {relationship_distance('Alice', 'Frank')}")
    print(f"  网络是否连通: {social_graph.is_connected()}")

social_network_analysis()

print("\n" + "="*60)
print("树和图数据结构教程完成！")
print("="*60)

print("\n🎯 关键要点:")
print("  - 树是层次化的数据结构，适用于组织和搜索")
print("  - 二叉搜索树提供O(log n)的搜索效率")
print("  - AVL树通过旋转保持平衡，确保性能")
print("  - 堆适用于优先队列和排序算法")
print("  - 图能表示复杂的关系和网络")
print("  - DFS和BFS是图遍历的基础算法")
print("  - 最短路径算法解决实际导航问题")
print("  - 拓扑排序处理依赖关系问题")
