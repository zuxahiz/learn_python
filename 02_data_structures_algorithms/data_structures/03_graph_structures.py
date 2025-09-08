#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图结构与图算法详解

本文件深入讲解图的数据结构和相关算法，包括：
图的表示方法、图的遍历、最短路径、最小生成树、拓扑排序等
"""

import heapq
from collections import defaultdict, deque
from typing import List, Dict, Set, Tuple, Optional

print("="*70)
print("图结构与图算法详解")
print("="*70)

# ============================================================================
# 1. 图的基本概念和表示方法
# ============================================================================
print("\n📊 1. 图的基本概念和表示方法")
print("-" * 50)

class Graph:
    """图的基本实现类"""
    
    def __init__(self, directed=False):
        self.directed = directed
        self.vertices = set()
        self.edges = defaultdict(list)
        self.weights = {}  # 存储边的权重
    
    def add_vertex(self, vertex):
        """添加顶点"""
        self.vertices.add(vertex)
    
    def add_edge(self, u, v, weight=1):
        """添加边"""
        self.vertices.add(u)
        self.vertices.add(v)
        self.edges[u].append(v)
        self.weights[(u, v)] = weight
        
        if not self.directed:
            self.edges[v].append(u)
            self.weights[(v, u)] = weight
    
    def remove_edge(self, u, v):
        """删除边"""
        if v in self.edges[u]:
            self.edges[u].remove(v)
            if (u, v) in self.weights:
                del self.weights[(u, v)]
        
        if not self.directed and u in self.edges[v]:
            self.edges[v].remove(u)
            if (v, u) in self.weights:
                del self.weights[(v, u)]
    
    def get_neighbors(self, vertex):
        """获取邻接顶点"""
        return self.edges[vertex]
    
    def has_edge(self, u, v):
        """检查是否存在边"""
        return v in self.edges[u]
    
    def get_weight(self, u, v):
        """获取边的权重"""
        return self.weights.get((u, v), float('inf'))
    
    def get_vertices(self):
        """获取所有顶点"""
        return list(self.vertices)
    
    def get_edges(self):
        """获取所有边"""
        edges = []
        for u in self.edges:
            for v in self.edges[u]:
                if self.directed or u <= v:  # 避免无向图重复边
                    edges.append((u, v, self.weights.get((u, v), 1)))
        return edges
    
    def __str__(self):
        result = f"Graph ({'Directed' if self.directed else 'Undirected'}):\n"
        result += f"Vertices: {sorted(self.vertices)}\n"
        result += "Edges:\n"
        for u in sorted(self.edges.keys()):
            for v in self.edges[u]:
                weight = self.weights.get((u, v), 1)
                result += f"  {u} -> {v} (weight: {weight})\n"
        return result

def graph_representations():
    """图的不同表示方法演示"""
    
    print("🗂️ 图的表示方法:")
    
    # 方法1: 邻接列表
    print("\n1. 邻接列表表示:")
    adj_list = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    print("  邻接列表:", adj_list)
    print("  优点: 空间效率高，适合稀疏图")
    print("  缺点: 检查边的存在需要O(V)时间")
    
    # 方法2: 邻接矩阵
    print("\n2. 邻接矩阵表示:")
    vertices = ['A', 'B', 'C', 'D', 'E', 'F']
    n = len(vertices)
    adj_matrix = [[0] * n for _ in range(n)]
    
    # 根据邻接列表构建矩阵
    vertex_to_index = {v: i for i, v in enumerate(vertices)}
    
    for u, neighbors in adj_list.items():
        u_idx = vertex_to_index[u]
        for v in neighbors:
            v_idx = vertex_to_index[v]
            adj_matrix[u_idx][v_idx] = 1
    
    print("  邻接矩阵:")
    print("   ", " ".join(vertices))
    for i, vertex in enumerate(vertices):
        print(f"  {vertex}: {adj_matrix[i]}")
    
    print("  优点: 检查边的存在O(1)时间")
    print("  缺点: 空间复杂度O(V²)，不适合稀疏图")
    
    # 方法3: 边列表
    print("\n3. 边列表表示:")
    edge_list = [
        ('A', 'B'), ('A', 'C'), ('B', 'D'), 
        ('B', 'E'), ('C', 'F'), ('E', 'F')
    ]
    
    print("  边列表:", edge_list)
    print("  优点: 简单直观，适合某些算法")
    print("  缺点: 查找邻接点效率低")

# 运行图表示方法演示
graph_representations()

# ============================================================================
# 2. 图的遍历算法
# ============================================================================
print("\n\n🚶 2. 图的遍历算法")
print("-" * 50)

def graph_traversal():
    """图的遍历算法实现"""
    
    # 创建示例图
    graph = Graph()
    edges = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'), ('C', 'F'), ('E', 'F')]
    for u, v in edges:
        graph.add_edge(u, v)
    
    print("示例图结构:")
    print("  A --- B --- D")
    print("  |     |    ")
    print("  C --- F --- E")
    
    def dfs_recursive(graph, start, visited=None):
        """深度优先搜索 - 递归实现"""
        if visited is None:
            visited = set()
        
        visited.add(start)
        path = [start]
        
        for neighbor in graph.get_neighbors(start):
            if neighbor not in visited:
                path.extend(dfs_recursive(graph, neighbor, visited))
        
        return path
    
    def dfs_iterative(graph, start):
        """深度优先搜索 - 迭代实现"""
        visited = set()
        stack = [start]
        path = []
        
        while stack:
            vertex = stack.pop()
            if vertex not in visited:
                visited.add(vertex)
                path.append(vertex)
                
                # 添加邻接点到栈中（逆序以保持某种顺序）
                neighbors = sorted(graph.get_neighbors(vertex), reverse=True)
                for neighbor in neighbors:
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return path
    
    def bfs(graph, start):
        """广度优先搜索"""
        visited = set()
        queue = deque([start])
        path = []
        
        visited.add(start)
        
        while queue:
            vertex = queue.popleft()
            path.append(vertex)
            
            for neighbor in sorted(graph.get_neighbors(vertex)):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return path
    
    def find_all_paths(graph, start, end, path=None):
        """找到从start到end的所有路径"""
        if path is None:
            path = []
        
        path = path + [start]
        
        if start == end:
            return [path]
        
        paths = []
        for neighbor in graph.get_neighbors(start):
            if neighbor not in path:  # 避免循环
                new_paths = find_all_paths(graph, neighbor, end, path)
                paths.extend(new_paths)
        
        return paths
    
    def find_shortest_path(graph, start, end):
        """找到最短路径（边数最少）"""
        if start == end:
            return [start]
        
        visited = set()
        queue = deque([(start, [start])])
        visited.add(start)
        
        while queue:
            vertex, path = queue.popleft()
            
            for neighbor in graph.get_neighbors(vertex):
                if neighbor == end:
                    return path + [neighbor]
                
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        return None  # 没有路径
    
    # 测试遍历算法
    start_vertex = 'A'
    
    print(f"\n从顶点 {start_vertex} 开始遍历:")
    
    dfs_rec_path = dfs_recursive(graph, start_vertex)
    print(f"  DFS (递归): {dfs_rec_path}")
    
    dfs_iter_path = dfs_iterative(graph, start_vertex)
    print(f"  DFS (迭代): {dfs_iter_path}")
    
    bfs_path = bfs(graph, start_vertex)
    print(f"  BFS: {bfs_path}")
    
    # 路径查找
    start, end = 'A', 'F'
    all_paths = find_all_paths(graph, start, end)
    shortest_path = find_shortest_path(graph, start, end)
    
    print(f"\n从 {start} 到 {end} 的路径:")
    print(f"  所有路径: {all_paths}")
    print(f"  最短路径: {shortest_path}")

# 运行图遍历演示
graph_traversal()

# ============================================================================
# 3. 最短路径算法
# ============================================================================
print("\n\n🛣️ 3. 最短路径算法")
print("-" * 50)

def shortest_path_algorithms():
    """最短路径算法实现"""
    
    def dijkstra(graph, start):
        """Dijkstra算法 - 单源最短路径"""
        distances = {vertex: float('inf') for vertex in graph.get_vertices()}
        distances[start] = 0
        
        # 存储最短路径
        previous = {vertex: None for vertex in graph.get_vertices()}
        
        # 优先队列 (distance, vertex)
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            if current in visited:
                continue
                
            visited.add(current)
            
            for neighbor in graph.get_neighbors(current):
                if neighbor not in visited:
                    weight = graph.get_weight(current, neighbor)
                    new_dist = current_dist + weight
                    
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        previous[neighbor] = current
                        heapq.heappush(pq, (new_dist, neighbor))
        
        return distances, previous
    
    def bellman_ford(graph, start):
        """Bellman-Ford算法 - 处理负权边"""
        distances = {vertex: float('inf') for vertex in graph.get_vertices()}
        distances[start] = 0
        previous = {vertex: None for vertex in graph.get_vertices()}
        
        vertices = graph.get_vertices()
        
        # 松弛操作 V-1 次
        for _ in range(len(vertices) - 1):
            for u, v, weight in graph.get_edges():
                if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight
                    previous[v] = u
        
        # 检查负权回路
        for u, v, weight in graph.get_edges():
            if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                return None, None  # 存在负权回路
        
        return distances, previous
    
    def floyd_warshall(graph):
        """Floyd-Warshall算法 - 所有节点对最短路径"""
        vertices = graph.get_vertices()
        n = len(vertices)
        vertex_to_index = {v: i for i, v in enumerate(vertices)}
        
        # 初始化距离矩阵
        dist = [[float('inf')] * n for _ in range(n)]
        
        # 对角线为0
        for i in range(n):
            dist[i][i] = 0
        
        # 设置直接连接的边
        for u, v, weight in graph.get_edges():
            i, j = vertex_to_index[u], vertex_to_index[v]
            dist[i][j] = weight
            if not graph.directed:
                dist[j][i] = weight
        
        # Floyd-Warshall核心算法
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
        
        return dist, vertices
    
    def reconstruct_path(previous, start, end):
        """根据前驱节点重构路径"""
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = previous[current]
        
        path.reverse()
        
        if path[0] != start:
            return None  # 无法到达
        
        return path
    
    # 创建带权重的示例图
    weighted_graph = Graph(directed=True)
    weighted_edges = [
        ('A', 'B', 4), ('A', 'C', 2),
        ('B', 'C', 1), ('B', 'D', 5),
        ('C', 'D', 8), ('C', 'E', 10),
        ('D', 'E', 2), ('D', 'F', 6),
        ('E', 'F', 3)
    ]
    
    for u, v, weight in weighted_edges:
        weighted_graph.add_edge(u, v, weight)
    
    print("带权有向图:")
    print("  A --4--> B")
    print("  |        |")
    print("  2        5")
    print("  |        |")
    print("  v        v")
    print("  C --8--> D --6--> F")
    print("   \\       |       /")
    print("   10      2      3")
    print("    \\     |     /")
    print("     v    v    v")
    print("       E -----")
    
    start_vertex = 'A'
    
    # Dijkstra算法测试
    print(f"\nDijkstra算法 (从 {start_vertex} 开始):")
    distances, previous = dijkstra(weighted_graph, start_vertex)
    
    for vertex in sorted(distances.keys()):
        dist = distances[vertex]
        if dist == float('inf'):
            print(f"  到 {vertex}: 不可达")
        else:
            path = reconstruct_path(previous, start_vertex, vertex)
            print(f"  到 {vertex}: 距离 {dist}, 路径 {' -> '.join(path)}")
    
    # Floyd-Warshall算法测试
    print(f"\nFloyd-Warshall算法 (所有节点对最短距离):")
    dist_matrix, vertices = floyd_warshall(weighted_graph)
    
    print("  距离矩阵:")
    print("     ", " ".join(f"{v:>4}" for v in vertices))
    for i, u in enumerate(vertices):
        row = [f"{dist_matrix[i][j]:>4.0f}" if dist_matrix[i][j] != float('inf') else " ∞" for j in range(len(vertices))]
        print(f"  {u}: {' '.join(row)}")

# 运行最短路径算法演示
shortest_path_algorithms()

# ============================================================================
# 4. 最小生成树算法
# ============================================================================
print("\n\n🌳 4. 最小生成树算法")
print("-" * 50)

def minimum_spanning_tree():
    """最小生成树算法实现"""
    
    class UnionFind:
        """并查集数据结构"""
        def __init__(self, vertices):
            self.parent = {v: v for v in vertices}
            self.rank = {v: 0 for v in vertices}
        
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
    
    def kruskal_mst(graph):
        """Kruskal算法求最小生成树"""
        edges = graph.get_edges()
        # 按权重排序
        edges.sort(key=lambda x: x[2])
        
        mst_edges = []
        total_weight = 0
        uf = UnionFind(graph.get_vertices())
        
        for u, v, weight in edges:
            if uf.union(u, v):
                mst_edges.append((u, v, weight))
                total_weight += weight
                
                if len(mst_edges) == len(graph.get_vertices()) - 1:
                    break
        
        return mst_edges, total_weight
    
    def prim_mst(graph, start=None):
        """Prim算法求最小生成树"""
        vertices = graph.get_vertices()
        if not vertices:
            return [], 0
        
        if start is None:
            start = vertices[0]
        
        mst_edges = []
        total_weight = 0
        visited = {start}
        
        # 优先队列存储边 (weight, u, v)
        edges = []
        for neighbor in graph.get_neighbors(start):
            weight = graph.get_weight(start, neighbor)
            heapq.heappush(edges, (weight, start, neighbor))
        
        while edges and len(visited) < len(vertices):
            weight, u, v = heapq.heappop(edges)
            
            if v in visited:
                continue
            
            # 添加到MST
            visited.add(v)
            mst_edges.append((u, v, weight))
            total_weight += weight
            
            # 添加新顶点的边
            for neighbor in graph.get_neighbors(v):
                if neighbor not in visited:
                    edge_weight = graph.get_weight(v, neighbor)
                    heapq.heappush(edges, (edge_weight, v, neighbor))
        
        return mst_edges, total_weight
    
    # 创建无向带权图
    mst_graph = Graph(directed=False)
    mst_edges = [
        ('A', 'B', 4), ('A', 'H', 8),
        ('B', 'C', 8), ('B', 'H', 11),
        ('C', 'D', 7), ('C', 'F', 4), ('C', 'I', 2),
        ('D', 'E', 9), ('D', 'F', 14),
        ('E', 'F', 10),
        ('F', 'G', 2),
        ('G', 'H', 1), ('G', 'I', 6),
        ('H', 'I', 7)
    ]
    
    for u, v, weight in mst_edges:
        mst_graph.add_edge(u, v, weight)
    
    print("无向带权图:")
    print("    A ----4---- B")
    print("    |\\         /|")
    print("    | 8      8  |")
    print("    |  \\    /   | 11")
    print("    |    H      |")
    print("    |   /|\\     |")
    print("    |  7 | 6    |")
    print("    | /  1  \\   |")
    print("    |/   G    \\ |")
    print("    I ---6--- G |")
    print("    |          \\|")
    print("    2          C")
    print("    |       /  |\\")
    print("    F ----4   7 4\\")
    print("   / \\         D  \\")
    print("  10 2              E")
    print(" /   G              |")
    print("E                   9")
    
    # 测试Kruskal算法
    print(f"\nKruskal算法求最小生成树:")
    kruskal_edges, kruskal_weight = kruskal_mst(mst_graph)
    print(f"  MST边: {kruskal_edges}")
    print(f"  总权重: {kruskal_weight}")
    
    # 测试Prim算法
    print(f"\nPrim算法求最小生成树 (从A开始):")
    prim_edges, prim_weight = prim_mst(mst_graph, 'A')
    print(f"  MST边: {prim_edges}")
    print(f"  总权重: {prim_weight}")
    
    print(f"\n验证: 两种算法得到相同的总权重: {kruskal_weight == prim_weight}")

# 运行最小生成树演示
minimum_spanning_tree()

# ============================================================================
# 5. 拓扑排序
# ============================================================================
print("\n\n📋 5. 拓扑排序")
print("-" * 50)

def topological_sorting():
    """拓扑排序算法实现"""
    
    def topological_sort_kahn(graph):
        """Kahn算法实现拓扑排序"""
        # 计算每个顶点的入度
        in_degree = {vertex: 0 for vertex in graph.get_vertices()}
        
        for vertex in graph.get_vertices():
            for neighbor in graph.get_neighbors(vertex):
                in_degree[neighbor] += 1
        
        # 找到所有入度为0的顶点
        queue = deque([vertex for vertex, degree in in_degree.items() if degree == 0])
        result = []
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            # 移除该顶点，更新邻接点的入度
            for neighbor in graph.get_neighbors(vertex):
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        
        # 检查是否有环
        if len(result) != len(graph.get_vertices()):
            return None  # 存在环，无法拓扑排序
        
        return result
    
    def topological_sort_dfs(graph):
        """DFS实现拓扑排序"""
        visited = set()
        rec_stack = set()  # 递归栈，用于检测环
        result = []
        
        def dfs(vertex):
            visited.add(vertex)
            rec_stack.add(vertex)
            
            for neighbor in graph.get_neighbors(vertex):
                if neighbor in rec_stack:
                    return False  # 发现环
                if neighbor not in visited and not dfs(neighbor):
                    return False
            
            rec_stack.remove(vertex)
            result.append(vertex)
            return True
        
        for vertex in graph.get_vertices():
            if vertex not in visited:
                if not dfs(vertex):
                    return None  # 存在环
        
        return result[::-1]  # 逆序得到拓扑序列
    
    def has_cycle(graph):
        """检测有向图是否有环"""
        WHITE, GRAY, BLACK = 0, 1, 2
        color = {vertex: WHITE for vertex in graph.get_vertices()}
        
        def dfs(vertex):
            color[vertex] = GRAY
            
            for neighbor in graph.get_neighbors(vertex):
                if color[neighbor] == GRAY:
                    return True  # 发现后向边，存在环
                if color[neighbor] == WHITE and dfs(neighbor):
                    return True
            
            color[vertex] = BLACK
            return False
        
        for vertex in graph.get_vertices():
            if color[vertex] == WHITE:
                if dfs(vertex):
                    return True
        
        return False
    
    def find_all_topological_orders(graph):
        """找到所有可能的拓扑序列"""
        in_degree = {vertex: 0 for vertex in graph.get_vertices()}
        
        for vertex in graph.get_vertices():
            for neighbor in graph.get_neighbors(vertex):
                in_degree[neighbor] += 1
        
        def backtrack(current_order, remaining_in_degree):
            if len(current_order) == len(graph.get_vertices()):
                return [current_order.copy()]
            
            all_orders = []
            candidates = [v for v in remaining_in_degree if remaining_in_degree[v] == 0]
            
            for vertex in candidates:
                # 选择这个顶点
                current_order.append(vertex)
                new_in_degree = remaining_in_degree.copy()
                del new_in_degree[vertex]
                
                # 更新邻接点的入度
                for neighbor in graph.get_neighbors(vertex):
                    if neighbor in new_in_degree:
                        new_in_degree[neighbor] -= 1
                
                # 递归
                all_orders.extend(backtrack(current_order, new_in_degree))
                
                # 回溯
                current_order.pop()
            
            return all_orders
        
        return backtrack([], in_degree)
    
    # 创建有向无环图(DAG)
    dag = Graph(directed=True)
    dag_edges = [
        ('A', 'C'), ('B', 'C'), ('B', 'D'),
        ('C', 'E'), ('D', 'F'), ('E', 'F'), ('E', 'G'),
        ('F', 'H'), ('G', 'H')
    ]
    
    for u, v in dag_edges:
        dag.add_edge(u, v)
    
    print("有向无环图(DAG):")
    print("  A     B")
    print("   \\   / \\")
    print("    \\ /   \\")
    print("     C     D")
    print("     |     |")
    print("     E --- F")
    print("     |     |")
    print("     G --- H")
    
    # 测试拓扑排序
    print(f"\n拓扑排序结果:")
    
    kahn_result = topological_sort_kahn(dag)
    print(f"  Kahn算法: {kahn_result}")
    
    dfs_result = topological_sort_dfs(dag)
    print(f"  DFS算法: {dfs_result}")
    
    # 检测环
    has_cycle_result = has_cycle(dag)
    print(f"  是否有环: {has_cycle_result}")
    
    # 所有可能的拓扑序列
    print(f"\n所有可能的拓扑序列:")
    all_orders = find_all_topological_orders(dag)
    for i, order in enumerate(all_orders, 1):
        print(f"  {i}: {order}")
    
    # 测试有环图
    print(f"\n测试有环的有向图:")
    cyclic_graph = Graph(directed=True)
    cyclic_edges = [('X', 'Y'), ('Y', 'Z'), ('Z', 'X')]
    for u, v in cyclic_edges:
        cyclic_graph.add_edge(u, v)
    
    cyclic_result = topological_sort_kahn(cyclic_graph)
    has_cycle_cyclic = has_cycle(cyclic_graph)
    
    print(f"  有环图的拓扑排序: {cyclic_result}")
    print(f"  是否有环: {has_cycle_cyclic}")

# 运行拓扑排序演示
topological_sorting()

# ============================================================================
# 6. 连通性和强连通分量
# ============================================================================
print("\n\n🔗 6. 连通性和强连通分量")
print("-" * 50)

def connectivity_algorithms():
    """连通性相关算法"""
    
    def is_connected(graph):
        """判断无向图是否连通"""
        if not graph.get_vertices():
            return True
        
        # 从任意顶点开始DFS
        start = next(iter(graph.get_vertices()))
        visited = set()
        stack = [start]
        
        while stack:
            vertex = stack.pop()
            if vertex not in visited:
                visited.add(vertex)
                stack.extend(neighbor for neighbor in graph.get_neighbors(vertex) 
                           if neighbor not in visited)
        
        return len(visited) == len(graph.get_vertices())
    
    def find_connected_components(graph):
        """找到无向图的所有连通分量"""
        visited = set()
        components = []
        
        for vertex in graph.get_vertices():
            if vertex not in visited:
                component = []
                stack = [vertex]
                
                while stack:
                    current = stack.pop()
                    if current not in visited:
                        visited.add(current)
                        component.append(current)
                        stack.extend(neighbor for neighbor in graph.get_neighbors(current)
                                   if neighbor not in visited)
                
                components.append(sorted(component))
        
        return components
    
    def tarjan_scc(graph):
        """Tarjan算法求强连通分量"""
        index_counter = [0]
        stack = []
        lowlinks = {}
        index = {}
        on_stack = {}
        sccs = []
        
        def strongconnect(vertex):
            # 设置顶点的索引和lowlink值
            index[vertex] = index_counter[0]
            lowlinks[vertex] = index_counter[0]
            index_counter[0] += 1
            stack.append(vertex)
            on_stack[vertex] = True
            
            # 考虑vertex的所有邻接点
            for neighbor in graph.get_neighbors(vertex):
                if neighbor not in index:
                    # 邻接点未访问，递归调用
                    strongconnect(neighbor)
                    lowlinks[vertex] = min(lowlinks[vertex], lowlinks[neighbor])
                elif on_stack[neighbor]:
                    # 邻接点在栈中，这是一个后向边
                    lowlinks[vertex] = min(lowlinks[vertex], index[neighbor])
            
            # 如果vertex是强连通分量的根节点
            if lowlinks[vertex] == index[vertex]:
                scc = []
                while True:
                    w = stack.pop()
                    on_stack[w] = False
                    scc.append(w)
                    if w == vertex:
                        break
                sccs.append(scc)
        
        for vertex in graph.get_vertices():
            if vertex not in index:
                strongconnect(vertex)
        
        return sccs
    
    def kosaraju_scc(graph):
        """Kosaraju算法求强连通分量"""
        # 第一步：在原图上进行DFS，记录完成顺序
        visited = set()
        finish_order = []
        
        def dfs1(vertex):
            visited.add(vertex)
            for neighbor in graph.get_neighbors(vertex):
                if neighbor not in visited:
                    dfs1(neighbor)
            finish_order.append(vertex)
        
        for vertex in graph.get_vertices():
            if vertex not in visited:
                dfs1(vertex)
        
        # 第二步：构建转置图
        transpose_graph = Graph(directed=True)
        for vertex in graph.get_vertices():
            transpose_graph.add_vertex(vertex)
        
        for u, v, _ in graph.get_edges():
            transpose_graph.add_edge(v, u)
        
        # 第三步：按完成时间逆序在转置图上DFS
        visited.clear()
        sccs = []
        
        def dfs2(vertex, current_scc):
            visited.add(vertex)
            current_scc.append(vertex)
            for neighbor in transpose_graph.get_neighbors(vertex):
                if neighbor not in visited:
                    dfs2(neighbor, current_scc)
        
        for vertex in reversed(finish_order):
            if vertex not in visited:
                current_scc = []
                dfs2(vertex, current_scc)
                sccs.append(current_scc)
        
        return sccs
    
    # 测试无向图连通性
    print("无向图连通性测试:")
    
    # 连通图
    connected_graph = Graph(directed=False)
    connected_edges = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')]
    for u, v in connected_edges:
        connected_graph.add_edge(u, v)
    
    print(f"  连通图: 边{connected_edges}")
    print(f"  是否连通: {is_connected(connected_graph)}")
    
    # 非连通图
    disconnected_graph = Graph(directed=False)
    disconnected_edges = [('A', 'B'), ('C', 'D'), ('E', 'F')]
    for u, v in disconnected_edges:
        disconnected_graph.add_edge(u, v)
    
    print(f"  非连通图: 边{disconnected_edges}")
    print(f"  是否连通: {is_connected(disconnected_graph)}")
    
    components = find_connected_components(disconnected_graph)
    print(f"  连通分量: {components}")
    
    # 测试强连通分量
    print(f"\n强连通分量测试:")
    
    scc_graph = Graph(directed=True)
    scc_edges = [
        ('A', 'B'), ('B', 'C'), ('C', 'A'),  # SCC1: A-B-C
        ('B', 'D'), ('D', 'E'), ('E', 'F'), ('F', 'D'),  # SCC2: D-E-F
        ('C', 'G'), ('G', 'H'), ('H', 'I'), ('I', 'G')   # SCC3: G-H-I
    ]
    
    for u, v in scc_edges:
        scc_graph.add_edge(u, v)
    
    print("  有向图:")
    print("    A --> B --> D --> E")
    print("    ^     |     ^     |")
    print("    |     v     |     v")
    print("    C <---+     +<--- F")
    print("    |")
    print("    v")
    print("    G --> H")
    print("    ^     |")
    print("    |     v")
    print("    I <---+")
    
    tarjan_result = tarjan_scc(scc_graph)
    kosaraju_result = kosaraju_scc(scc_graph)
    
    print(f"  Tarjan算法: {tarjan_result}")
    print(f"  Kosaraju算法: {kosaraju_result}")

# 运行连通性算法演示
connectivity_algorithms()

# ============================================================================
# 7. 图的应用实例
# ============================================================================
print("\n\n🎯 7. 图的应用实例")
print("-" * 50)

def graph_applications():
    """图的实际应用示例"""
    
    def social_network_analysis():
        """社交网络分析"""
        print("🌐 社交网络分析:")
        
        # 创建社交网络图
        social_graph = Graph(directed=False)
        friendships = [
            ('Alice', 'Bob'), ('Alice', 'Charlie'),
            ('Bob', 'David'), ('Charlie', 'David'),
            ('David', 'Eve'), ('Eve', 'Frank'),
            ('Charlie', 'Grace'), ('Grace', 'Henry')
        ]
        
        for u, v in friendships:
            social_graph.add_edge(u, v)
        
        # 计算每个人的度数（好友数量）
        degrees = {}
        for person in social_graph.get_vertices():
            degrees[person] = len(social_graph.get_neighbors(person))
        
        print("  好友数量排名:")
        for person, degree in sorted(degrees.items(), key=lambda x: x[1], reverse=True):
            print(f"    {person}: {degree} 个好友")
        
        # 找到中心人物（度数最高）
        central_person = max(degrees, key=degrees.get)
        print(f"  中心人物: {central_person} ({degrees[central_person]} 个好友)")
        
        # 计算两人之间的距离
        def social_distance(person1, person2):
            if person1 == person2:
                return 0
            
            visited = {person1}
            queue = deque([(person1, 0)])
            
            while queue:
                current, dist = queue.popleft()
                for friend in social_graph.get_neighbors(current):
                    if friend == person2:
                        return dist + 1
                    if friend not in visited:
                        visited.add(friend)
                        queue.append((friend, dist + 1))
            
            return -1  # 不连通
        
        print(f"  社交距离示例:")
        print(f"    Alice到Frank的距离: {social_distance('Alice', 'Frank')}")
        print(f"    Bob到Grace的距离: {social_distance('Bob', 'Grace')}")
    
    def course_scheduling():
        """课程调度问题"""
        print("\n📚 课程调度问题:")
        
        # 课程依赖关系
        courses = Graph(directed=True)
        prerequisites = [
            ('Math1', 'Math2'), ('Math1', 'Physics1'),
            ('Math2', 'Math3'), ('Physics1', 'Physics2'),
            ('Math3', 'Algorithm'), ('Physics2', 'Algorithm'),
            ('Algorithm', 'AI'), ('Algorithm', 'Database'),
            ('Database', 'WebDev')
        ]
        
        for prereq, course in prerequisites:
            courses.add_edge(prereq, course)
        
        print("  课程依赖关系:")
        for prereq, course in prerequisites:
            print(f"    {prereq} -> {course}")
        
        # 使用拓扑排序确定学习顺序
        def topological_sort(graph):
            in_degree = {vertex: 0 for vertex in graph.get_vertices()}
            
            for vertex in graph.get_vertices():
                for neighbor in graph.get_neighbors(vertex):
                    in_degree[neighbor] += 1
            
            queue = deque([v for v, d in in_degree.items() if d == 0])
            result = []
            
            while queue:
                vertex = queue.popleft()
                result.append(vertex)
                
                for neighbor in graph.get_neighbors(vertex):
                    in_degree[neighbor] -= 1
                    if in_degree[neighbor] == 0:
                        queue.append(neighbor)
            
            return result if len(result) == len(graph.get_vertices()) else None
        
        schedule = topological_sort(courses)
        if schedule:
            print(f"  推荐学习顺序: {' -> '.join(schedule)}")
        else:
            print("  存在循环依赖，无法安排学习顺序!")
    
    def road_network_navigation():
        """道路网络导航"""
        print("\n🚗 道路网络导航:")
        
        # 创建城市道路网络
        city_map = Graph(directed=False)
        roads = [
            ('Home', 'Mall', 5), ('Home', 'School', 3),
            ('Mall', 'Office', 4), ('Mall', 'Park', 6),
            ('School', 'Office', 2), ('School', 'Hospital', 7),
            ('Office', 'Park', 3), ('Office', 'Hospital', 5),
            ('Park', 'Airport', 8), ('Hospital', 'Airport', 4)
        ]
        
        for u, v, distance in roads:
            city_map.add_edge(u, v, distance)
        
        print("  城市地图:")
        for u, v, distance in roads:
            print(f"    {u} <-{distance}km-> {v}")
        
        # 使用Dijkstra算法找最短路径
        def dijkstra_path(graph, start, end):
            distances = {vertex: float('inf') for vertex in graph.get_vertices()}
            distances[start] = 0
            previous = {vertex: None for vertex in graph.get_vertices()}
            
            pq = [(0, start)]
            visited = set()
            
            while pq:
                current_dist, current = heapq.heappop(pq)
                
                if current in visited:
                    continue
                
                visited.add(current)
                
                if current == end:
                    break
                
                for neighbor in graph.get_neighbors(current):
                    weight = graph.get_weight(current, neighbor)
                    new_dist = current_dist + weight
                    
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        previous[neighbor] = current
                        heapq.heappush(pq, (new_dist, neighbor))
            
            # 重构路径
            path = []
            current = end
            while current is not None:
                path.append(current)
                current = previous[current]
            
            return path[::-1], distances[end]
        
        start, end = 'Home', 'Airport'
        path, distance = dijkstra_path(city_map, start, end)
        
        print(f"  从{start}到{end}的最短路径:")
        print(f"    路径: {' -> '.join(path)}")
        print(f"    距离: {distance}km")
    
    def web_crawler_simulation():
        """网页爬虫模拟"""
        print("\n🕷️ 网页爬虫模拟:")
        
        # 创建网站链接图
        web_graph = Graph(directed=True)
        links = [
            ('index.html', 'about.html'),
            ('index.html', 'products.html'),
            ('about.html', 'contact.html'),
            ('products.html', 'product1.html'),
            ('products.html', 'product2.html'),
            ('product1.html', 'reviews.html'),
            ('product2.html', 'reviews.html'),
            ('contact.html', 'index.html')  # 回链
        ]
        
        for u, v in links:
            web_graph.add_edge(u, v)
        
        # BFS爬取策略
        def crawl_website(graph, start_page, max_pages=None):
            visited = set()
            queue = deque([start_page])
            crawl_order = []
            
            while queue and (max_pages is None or len(crawl_order) < max_pages):
                page = queue.popleft()
                if page not in visited:
                    visited.add(page)
                    crawl_order.append(page)
                    
                    # 添加链接页面到队列
                    for linked_page in graph.get_neighbors(page):
                        if linked_page not in visited:
                            queue.append(linked_page)
            
            return crawl_order
        
        print("  网站结构:")
        for u, v in links:
            print(f"    {u} -> {v}")
        
        crawl_result = crawl_website(web_graph, 'index.html')
        print(f"  爬取顺序: {crawl_result}")
    
    # 运行所有应用示例
    social_network_analysis()
    course_scheduling()
    road_network_navigation()
    web_crawler_simulation()

# 运行图应用示例
graph_applications()

# ============================================================================
# 8. 图算法总结
# ============================================================================
print("\n\n🎓 8. 图算法总结")
print("-" * 50)

def graph_algorithms_summary():
    """图算法知识总结"""
    
    print("🏆 图算法知识体系:")
    
    algorithm_categories = {
        "基础概念": [
            "图的表示方法（邻接表、邻接矩阵、边列表）",
            "有向图 vs 无向图",
            "加权图 vs 无权图",
            "稠密图 vs 稀疏图"
        ],
        "遍历算法": [
            "深度优先搜索(DFS) - O(V+E)",
            "广度优先搜索(BFS) - O(V+E)",
            "路径查找算法",
            "连通性检测"
        ],
        "最短路径": [
            "Dijkstra算法 - O((V+E)logV)",
            "Bellman-Ford算法 - O(VE)", 
            "Floyd-Warshall算法 - O(V³)",
            "A*搜索算法"
        ],
        "最小生成树": [
            "Kruskal算法 - O(ElogE)",
            "Prim算法 - O((V+E)logV)",
            "并查集数据结构",
            "切割定理"
        ],
        "高级算法": [
            "拓扑排序 - O(V+E)",
            "强连通分量(Tarjan, Kosaraju)",
            "网络流算法",
            "二分图匹配"
        ]
    }
    
    for category, algorithms in algorithm_categories.items():
        print(f"\n{category}:")
        for algorithm in algorithms:
            print(f"  • {algorithm}")
    
    print("\n💡 算法选择指南:")
    
    selection_guide = {
        "最短路径问题": {
            "单源非负权": "Dijkstra算法",
            "单源可能负权": "Bellman-Ford算法",
            "所有节点对": "Floyd-Warshall算法",
            "无权图": "BFS算法"
        },
        "最小生成树": {
            "稀疏图": "Kruskal算法",
            "稠密图": "Prim算法",
            "在线算法": "Prim算法",
            "离线算法": "Kruskal算法"
        },
        "图遍历": {
            "路径查找": "BFS（最短路径）或DFS",
            "连通性检测": "DFS或BFS",
            "拓扑排序": "DFS或Kahn算法",
            "强连通分量": "Tarjan或Kosaraju"
        }
    }
    
    for problem_type, solutions in selection_guide.items():
        print(f"\n{problem_type}:")
        for scenario, algorithm in solutions.items():
            print(f"  • {scenario}: {algorithm}")
    
    print("\n⚡ 性能分析:")
    
    performance_table = [
        ("算法", "时间复杂度", "空间复杂度", "适用场景"),
        ("DFS", "O(V+E)", "O(V)", "路径查找、连通性"),
        ("BFS", "O(V+E)", "O(V)", "最短路径、层序遍历"),
        ("Dijkstra", "O((V+E)logV)", "O(V)", "单源最短路径"),
        ("Bellman-Ford", "O(VE)", "O(V)", "负权边、检测负环"),
        ("Floyd-Warshall", "O(V³)", "O(V²)", "所有节点对最短路径"),
        ("Kruskal", "O(ElogE)", "O(V)", "最小生成树"),
        ("Prim", "O((V+E)logV)", "O(V)", "最小生成树"),
        ("Tarjan SCC", "O(V+E)", "O(V)", "强连通分量")
    ]
    
    for i, row in enumerate(performance_table):
        if i == 0:
            print(f"  {row[0]:<15} {row[1]:<15} {row[2]:<12} {row[3]}")
            print("  " + "-" * 65)
        else:
            print(f"  {row[0]:<15} {row[1]:<15} {row[2]:<12} {row[3]}")
    
    print("\n🎯 实际应用场景:")
    
    applications = [
        "社交网络分析 - 好友推荐、影响力分析",
        "导航系统 - 最短路径规划、交通优化", 
        "任务调度 - 拓扑排序、依赖管理",
        "网络路由 - 最短路径、负载均衡",
        "推荐系统 - 协同过滤、关联分析",
        "生物信息学 - 蛋白质网络、基因分析",
        "电路设计 - 最小生成树、布线优化",
        "编译器 - 依赖分析、代码优化"
    ]
    
    for application in applications:
        print(f"  • {application}")

# 运行总结
graph_algorithms_summary()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 图结构与图算法教程完成！")
    print("="*70)
    
    print("\n📊 知识点覆盖:")
    coverage = [
        "✅ 图的基本概念和表示方法",
        "✅ 图的遍历算法（DFS、BFS）",
        "✅ 最短路径算法（Dijkstra、Bellman-Ford、Floyd-Warshall）",
        "✅ 最小生成树算法（Kruskal、Prim）",
        "✅ 拓扑排序算法实现",
        "✅ 连通性和强连通分量",
        "✅ 图的实际应用案例",
        "✅ 算法性能分析和选择指南"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print(f"\n🎯 学习建议:")
    learning_tips = [
        "理解不同图表示方法的优缺点",
        "掌握基础遍历算法，这是其他算法的基础",
        "重点学习最短路径和最小生成树算法",
        "练习将实际问题转化为图问题",
        "注意算法的时间空间复杂度分析",
        "结合具体应用场景加深理解"
    ]
    
    for tip in learning_tips:
        print(f"  📚 {tip}")
    
    print("\n💪 图算法让世界更连通！")
