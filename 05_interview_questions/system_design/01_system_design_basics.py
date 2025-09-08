#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python系统设计面试题

本文件包含系统设计相关的面试问题，重点关注Python在系统设计中的应用，包括：
架构模式、缓存策略、数据库设计、分布式系统、性能优化等
"""

import asyncio
import threading
import time
import json
import hashlib
from typing import Dict, List, Optional, Any
from collections import defaultdict, OrderedDict
from dataclasses import dataclass
from datetime import datetime, timedelta
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import weakref

print("="*70)
print("Python系统设计面试题")
print("="*70)

# ============================================================================
# 1. 缓存系统设计
# ============================================================================
print("\n💾 1. 缓存系统设计")
print("-" * 50)

def cache_system_design():
    """缓存系统设计面试题"""
    
    print("Q1: LRU缓存实现")
    
    class LRUCache:
        """最近最少使用缓存"""
        
        def __init__(self, capacity: int):
            self.capacity = capacity
            self.cache = OrderedDict()
        
        def get(self, key: int) -> int:
            """获取缓存值"""
            if key not in self.cache:
                return -1
            
            # 移动到末尾（最近使用）
            self.cache.move_to_end(key)
            return self.cache[key]
        
        def put(self, key: int, value: int) -> None:
            """设置缓存值"""
            if key in self.cache:
                # 更新现有键
                self.cache[key] = value
                self.cache.move_to_end(key)
            else:
                # 添加新键
                if len(self.cache) >= self.capacity:
                    # 删除最久未使用的项
                    self.cache.popitem(last=False)
                self.cache[key] = value
        
        def display(self):
            """显示缓存状态"""
            return list(self.cache.items())
    
    class DoublyLinkedNode:
        """双向链表节点（手动实现LRU）"""
        def __init__(self, key=0, value=0):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None
    
    class LRUCacheManual:
        """手动实现的LRU缓存（双向链表+哈希表）"""
        
        def __init__(self, capacity: int):
            self.capacity = capacity
            self.cache = {}  # 哈希表
            
            # 创建虚拟头尾节点
            self.head = DoublyLinkedNode()
            self.tail = DoublyLinkedNode()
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
        
        def get(self, key: int) -> int:
            """获取值"""
            node = self.cache.get(key)
            
            if not node:
                return -1
            
            # 移动到头部
            self._move_to_head(node)
            return node.value
        
        def put(self, key: int, value: int) -> None:
            """设置值"""
            node = self.cache.get(key)
            
            if not node:
                new_node = DoublyLinkedNode(key, value)
                
                if len(self.cache) >= self.capacity:
                    # 删除尾部节点
                    tail = self._pop_tail()
                    del self.cache[tail.key]
                
                self.cache[key] = new_node
                self._add_node(new_node)
            else:
                # 更新现有节点
                node.value = value
                self._move_to_head(node)
    
    # 演示LRU缓存
    print("  LRU缓存演示:")
    
    lru = LRUCache(3)
    operations = [
        ("put", 1, 1), ("put", 2, 2), ("put", 3, 3),
        ("get", 2), ("put", 4, 4), ("get", 1), ("get", 3), ("get", 4)
    ]
    
    for op in operations:
        if op[0] == "put":
            lru.put(op[1], op[2])
            print(f"    put({op[1]}, {op[2]}) -> 缓存: {lru.display()}")
        else:
            result = lru.get(op[1])
            print(f"    get({op[1]}) -> {result}, 缓存: {lru.display()}")
    
    print("\nQ2: 多级缓存系统")
    
    class MultiLevelCache:
        """多级缓存系统"""
        
        def __init__(self):
            self.l1_cache = {}  # L1缓存（内存，快速）
            self.l2_cache = {}  # L2缓存（磁盘模拟，较慢）
            self.l1_capacity = 5
            self.l2_capacity = 20
            self.access_count = defaultdict(int)
        
        def get(self, key):
            """获取数据"""
            # L1缓存查找
            if key in self.l1_cache:
                self.access_count[key] += 1
                return self.l1_cache[key], "L1"
            
            # L2缓存查找
            if key in self.l2_cache:
                value = self.l2_cache[key]
                self.access_count[key] += 1
                
                # 热点数据提升到L1
                if self.access_count[key] > 2:
                    self._promote_to_l1(key, value)
                
                return value, "L2"
            
            return None, "MISS"
        
        def put(self, key, value):
            """存储数据"""
            self.access_count[key] += 1
            
            # 根据访问频率决定存储级别
            if self.access_count[key] > 1 or len(self.l1_cache) < self.l1_capacity:
                self._put_l1(key, value)
            else:
                self._put_l2(key, value)
        
        def _put_l1(self, key, value):
            """存储到L1缓存"""
            if len(self.l1_cache) >= self.l1_capacity and key not in self.l1_cache:
                # L1满了，淘汰到L2
                lru_key = min(self.l1_cache.keys(), 
                            key=lambda k: self.access_count[k])
                lru_value = self.l1_cache.pop(lru_key)
                self._put_l2(lru_key, lru_value)
            
            self.l1_cache[key] = value
        
        def _put_l2(self, key, value):
            """存储到L2缓存"""
            if len(self.l2_cache) >= self.l2_capacity and key not in self.l2_cache:
                # L2满了，删除最少访问的
                lru_key = min(self.l2_cache.keys(), 
                            key=lambda k: self.access_count[k])
                self.l2_cache.pop(lru_key)
            
            self.l2_cache[key] = value
        
        def _promote_to_l1(self, key, value):
            """将热点数据提升到L1"""
            if key in self.l2_cache:
                del self.l2_cache[key]
            self._put_l1(key, value)
        
        def stats(self):
            """缓存统计"""
            return {
                "L1缓存": len(self.l1_cache),
                "L2缓存": len(self.l2_cache),
                "L1键": list(self.l1_cache.keys()),
                "L2键": list(self.l2_cache.keys())
            }
    
    # 演示多级缓存
    print("  多级缓存演示:")
    
    multi_cache = MultiLevelCache()
    
    # 存储数据
    for i in range(8):
        multi_cache.put(f"key{i}", f"value{i}")
    
    print(f"    初始状态: {multi_cache.stats()}")
    
    # 访问数据创建热点
    for _ in range(3):
        result, level = multi_cache.get("key1")
        print(f"    访问key1: {result} 来自 {level}")
    
    print(f"    热点提升后: {multi_cache.stats()}")
    
    print("\nQ3: 分布式缓存一致性")
    
    class ConsistentHashing:
        """一致性哈希实现"""
        
        def __init__(self, nodes=None, replicas=3):
            self.replicas = replicas
            self.ring = {}  # 哈希环
            self.sorted_keys = []  # 排序的键
            
            if nodes:
                for node in nodes:
                    self.add_node(node)
        
        def _hash(self, key):
            """计算哈希值"""
            return int(hashlib.md5(key.encode()).hexdigest(), 16)
        
        def add_node(self, node):
            """添加节点"""
            for i in range(self.replicas):
                virtual_node = f"{node}:{i}"
                key = self._hash(virtual_node)
                self.ring[key] = node
                self.sorted_keys.append(key)
            
            self.sorted_keys.sort()
        
        def remove_node(self, node):
            """移除节点"""
            for i in range(self.replicas):
                virtual_node = f"{node}:{i}"
                key = self._hash(virtual_node)
                if key in self.ring:
                    del self.ring[key]
                    self.sorted_keys.remove(key)
        
        def get_node(self, key):
            """获取负责该键的节点"""
            if not self.ring:
                return None
            
            hash_key = self._hash(key)
            
            # 找到第一个大于等于hash_key的节点
            for node_key in self.sorted_keys:
                if node_key >= hash_key:
                    return self.ring[node_key]
            
            # 如果没找到，返回第一个节点（环形）
            return self.ring[self.sorted_keys[0]]
        
        def get_nodes_for_key(self, key, count=1):
            """获取负责该键的多个节点（用于复制）"""
            if not self.ring or count <= 0:
                return []
            
            hash_key = self._hash(key)
            nodes = []
            seen = set()
            
            # 找到起始位置
            start_idx = 0
            for i, node_key in enumerate(self.sorted_keys):
                if node_key >= hash_key:
                    start_idx = i
                    break
            
            # 收集不同的节点
            idx = start_idx
            while len(nodes) < count and len(seen) < len(set(self.ring.values())):
                node = self.ring[self.sorted_keys[idx % len(self.sorted_keys)]]
                if node not in seen:
                    nodes.append(node)
                    seen.add(node)
                idx += 1
            
            return nodes
    
    # 演示一致性哈希
    print("  一致性哈希演示:")
    
    # 初始节点
    nodes = ["node1", "node2", "node3"]
    ch = ConsistentHashing(nodes)
    
    # 测试数据分布
    keys = ["user1", "user2", "user3", "user4", "user5"]
    distribution = defaultdict(list)
    
    for key in keys:
        node = ch.get_node(key)
        distribution[node].append(key)
    
    print("    初始分布:")
    for node, keys in distribution.items():
        print(f"      {node}: {keys}")
    
    # 添加新节点
    ch.add_node("node4")
    new_distribution = defaultdict(list)
    
    for key in keys:
        node = ch.get_node(key)
        new_distribution[node].append(key)
    
    print("    添加node4后的分布:")
    for node, keys in new_distribution.items():
        print(f"      {node}: {keys}")
    
    # 展示复制策略
    print("    数据复制（副本=2）:")
    for key in keys[:3]:
        replica_nodes = ch.get_nodes_for_key(key, 2)
        print(f"      {key}: {replica_nodes}")

# 运行缓存系统设计
cache_system_design()

# ============================================================================
# 2. 数据库设计和ORM
# ============================================================================
print("\n\n🗄️ 2. 数据库设计和ORM")
print("-" * 50)

def database_design():
    """数据库设计面试题"""
    
    print("Q4: 简单ORM实现")
    
    class Field:
        """数据库字段基类"""
        def __init__(self, column_type, primary_key=False, nullable=True, default=None):
            self.column_type = column_type
            self.primary_key = primary_key
            self.nullable = nullable
            self.default = default
    
    class IntField(Field):
        def __init__(self, **kwargs):
            super().__init__("INTEGER", **kwargs)
    
    class StringField(Field):
        def __init__(self, max_length=255, **kwargs):
            super().__init__(f"VARCHAR({max_length})", **kwargs)
            self.max_length = max_length
    
    class DateTimeField(Field):
        def __init__(self, **kwargs):
            super().__init__("DATETIME", **kwargs)
    
    class ModelMeta(type):
        """模型元类"""
        def __new__(cls, name, bases, attrs):
            if name == 'Model':
                return type.__new__(cls, name, bases, attrs)
            
            # 收集字段
            fields = {}
            for key, value in attrs.items():
                if isinstance(value, Field):
                    fields[key] = value
            
            attrs['_fields'] = fields
            attrs['_table_name'] = name.lower()
            
            return type.__new__(cls, name, bases, attrs)
    
    class Model(metaclass=ModelMeta):
        """ORM模型基类"""
        
        def __init__(self, **kwargs):
            for field_name, field in self._fields.items():
                value = kwargs.get(field_name, field.default)
                setattr(self, field_name, value)
        
        def save(self):
            """保存到数据库（模拟）"""
            fields = []
            values = []
            
            for field_name, field in self._fields.items():
                if hasattr(self, field_name):
                    fields.append(field_name)
                    values.append(getattr(self, field_name))
            
            sql = f"INSERT INTO {self._table_name} ({', '.join(fields)}) VALUES ({', '.join(['?' for _ in values])})"
            return f"执行SQL: {sql} with values: {values}"
        
        def update(self, **kwargs):
            """更新记录"""
            for key, value in kwargs.items():
                if key in self._fields:
                    setattr(self, key, value)
        
        @classmethod
        def create_table_sql(cls):
            """生成建表SQL"""
            columns = []
            for field_name, field in cls._fields.items():
                column_def = f"{field_name} {field.column_type}"
                if field.primary_key:
                    column_def += " PRIMARY KEY"
                if not field.nullable:
                    column_def += " NOT NULL"
                columns.append(column_def)
            
            return f"CREATE TABLE {cls._table_name} ({', '.join(columns)})"
        
        def __repr__(self):
            attrs = []
            for field_name in self._fields:
                if hasattr(self, field_name):
                    attrs.append(f"{field_name}={getattr(self, field_name)}")
            return f"{self.__class__.__name__}({', '.join(attrs)})"
    
    # 定义模型
    class User(Model):
        id = IntField(primary_key=True)
        username = StringField(max_length=50, nullable=False)
        email = StringField(max_length=100)
        created_at = DateTimeField(default=datetime.now())
    
    class Post(Model):
        id = IntField(primary_key=True)
        title = StringField(max_length=200, nullable=False)
        content = StringField(max_length=1000)
        user_id = IntField(nullable=False)
        created_at = DateTimeField(default=datetime.now())
    
    # 演示ORM
    print("  简单ORM演示:")
    
    # 建表SQL
    print(f"    User建表SQL: {User.create_table_sql()}")
    print(f"    Post建表SQL: {Post.create_table_sql()}")
    
    # 创建记录
    user = User(id=1, username="alice", email="alice@example.com")
    post = Post(id=1, title="Python ORM", content="自定义ORM实现", user_id=1)
    
    print(f"    用户对象: {user}")
    print(f"    文章对象: {post}")
    print(f"    保存用户: {user.save()}")
    
    print("\nQ5: 数据库连接池")
    
    import queue
    import threading
    import time
    
    class DatabaseConnection:
        """模拟数据库连接"""
        def __init__(self, conn_id):
            self.conn_id = conn_id
            self.in_use = False
        
        def execute(self, sql):
            """执行SQL"""
            time.sleep(0.1)  # 模拟执行时间
            return f"Connection {self.conn_id} executed: {sql}"
        
        def close(self):
            """关闭连接"""
            return f"Connection {self.conn_id} closed"
    
    class ConnectionPool:
        """数据库连接池"""
        
        def __init__(self, min_connections=2, max_connections=10):
            self.min_connections = min_connections
            self.max_connections = max_connections
            self.pool = queue.Queue(maxsize=max_connections)
            self.created_connections = 0
            self.lock = threading.Lock()
            
            # 预创建最小连接数
            for i in range(min_connections):
                conn = DatabaseConnection(i)
                self.pool.put(conn)
                self.created_connections += 1
        
        def get_connection(self, timeout=5):
            """获取连接"""
            try:
                # 尝试从池中获取连接
                conn = self.pool.get(timeout=timeout)
                conn.in_use = True
                return conn
            except queue.Empty:
                # 池中无连接，尝试创建新连接
                with self.lock:
                    if self.created_connections < self.max_connections:
                        conn = DatabaseConnection(self.created_connections)
                        self.created_connections += 1
                        conn.in_use = True
                        return conn
                
                raise Exception("连接池已满，无法获取连接")
        
        def return_connection(self, conn):
            """归还连接"""
            if conn and conn.in_use:
                conn.in_use = False
                try:
                    self.pool.put(conn, block=False)
                except queue.Full:
                    # 池已满，关闭多余连接
                    conn.close()
        
        def close_all(self):
            """关闭所有连接"""
            while not self.pool.empty():
                try:
                    conn = self.pool.get(block=False)
                    conn.close()
                except queue.Empty:
                    break
        
        def stats(self):
            """连接池统计"""
            return {
                "总连接数": self.created_connections,
                "可用连接数": self.pool.qsize(),
                "使用中连接数": self.created_connections - self.pool.qsize()
            }
    
    # 演示连接池
    print("  连接池演示:")
    
    pool = ConnectionPool(min_connections=2, max_connections=5)
    print(f"    初始状态: {pool.stats()}")
    
    # 模拟并发使用
    def use_connection(pool, task_id):
        try:
            conn = pool.get_connection()
            result = conn.execute(f"SELECT * FROM users WHERE id = {task_id}")
            time.sleep(0.2)  # 模拟处理时间
            pool.return_connection(conn)
            return result
        except Exception as e:
            return f"任务{task_id}失败: {e}"
    
    # 并发执行
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(use_connection, pool, i) for i in range(6)]
        results = [future.result() for future in futures]
    
    for i, result in enumerate(results):
        print(f"    任务{i}: {result}")
    
    print(f"    最终状态: {pool.stats()}")
    
    print("\nQ6: 数据库分片策略")
    
    class DatabaseSharding:
        """数据库分片管理"""
        
        def __init__(self, shard_count=4):
            self.shard_count = shard_count
            self.shards = {i: f"shard_{i}_db" for i in range(shard_count)}
        
        def get_shard_by_hash(self, key):
            """基于哈希的分片"""
            hash_value = hash(str(key))
            shard_id = hash_value % self.shard_count
            return self.shards[shard_id]
        
        def get_shard_by_range(self, key):
            """基于范围的分片"""
            if isinstance(key, int):
                if key < 1000:
                    return self.shards[0]
                elif key < 2000:
                    return self.shards[1]
                elif key < 3000:
                    return self.shards[2]
                else:
                    return self.shards[3]
            return self.shards[0]
        
        def get_user_shard(self, user_id):
            """用户分片策略"""
            return self.get_shard_by_hash(user_id)
        
        def get_order_shard(self, order_id):
            """订单分片策略"""
            return self.get_shard_by_range(order_id)
        
        def execute_query(self, key, sql, strategy="hash"):
            """执行分片查询"""
            if strategy == "hash":
                shard = self.get_shard_by_hash(key)
            else:
                shard = self.get_shard_by_range(key)
            
            return f"在{shard}执行: {sql}"
        
        def cross_shard_query(self, sql):
            """跨分片查询"""
            results = []
            for shard_id, shard_name in self.shards.items():
                result = f"{shard_name}的结果"
                results.append(result)
            
            return f"合并{len(results)}个分片的结果: {results}"
    
    # 演示分片
    print("  数据库分片演示:")
    
    sharding = DatabaseSharding(shard_count=4)
    
    # 用户数据分片
    user_ids = [1001, 1002, 2001, 2002, 3001]
    print("    用户分片分布:")
    for uid in user_ids:
        shard = sharding.get_user_shard(uid)
        print(f"      用户{uid} -> {shard}")
    
    # 订单数据分片
    order_ids = [500, 1500, 2500, 3500]
    print("    订单分片分布:")
    for oid in order_ids:
        shard = sharding.get_order_shard(oid)
        print(f"      订单{oid} -> {shard}")
    
    # 查询示例
    print("    查询示例:")
    query_result = sharding.execute_query(1001, "SELECT * FROM users WHERE id = 1001")
    print(f"      {query_result}")
    
    cross_query_result = sharding.cross_shard_query("SELECT COUNT(*) FROM orders")
    print(f"      跨分片查询: {cross_query_result}")

# 运行数据库设计
database_design()

# ============================================================================
# 3. 消息队列和异步处理
# ============================================================================
print("\n\n📨 3. 消息队列和异步处理")
print("-" * 50)

def message_queue_async():
    """消息队列和异步处理面试题"""
    
    print("Q7: 简单消息队列实现")
    
    import asyncio
    from collections import deque
    from typing import Callable
    
    class Message:
        """消息对象"""
        def __init__(self, topic: str, data: Any, priority: int = 0):
            self.topic = topic
            self.data = data
            self.priority = priority
            self.timestamp = datetime.now()
            self.retry_count = 0
            self.max_retries = 3
    
    class MessageQueue:
        """内存消息队列"""
        
        def __init__(self):
            self.queues = defaultdict(deque)
            self.subscribers = defaultdict(list)
            self.dead_letter_queue = deque()
        
        def publish(self, topic: str, data: Any, priority: int = 0):
            """发布消息"""
            message = Message(topic, data, priority)
            self.queues[topic].append(message)
            return f"发布消息到主题 {topic}: {data}"
        
        def subscribe(self, topic: str, handler: Callable):
            """订阅主题"""
            self.subscribers[topic].append(handler)
            return f"订阅主题 {topic}"
        
        def consume(self, topic: str):
            """消费消息"""
            if topic in self.queues and self.queues[topic]:
                message = self.queues[topic].popleft()
                
                # 处理消息
                for handler in self.subscribers[topic]:
                    try:
                        result = handler(message.data)
                        return f"处理成功: {result}"
                    except Exception as e:
                        message.retry_count += 1
                        if message.retry_count < message.max_retries:
                            # 重试
                            self.queues[topic].appendleft(message)
                            return f"处理失败，重试 {message.retry_count}/{message.max_retries}: {e}"
                        else:
                            # 进入死信队列
                            self.dead_letter_queue.append(message)
                            return f"处理失败，进入死信队列: {e}"
            
            return f"主题 {topic} 无消息"
        
        def get_stats(self):
            """获取统计信息"""
            return {
                "主题数": len(self.queues),
                "订阅者数": {topic: len(handlers) for topic, handlers in self.subscribers.items()},
                "队列长度": {topic: len(queue) for topic, queue in self.queues.items()},
                "死信队列长度": len(self.dead_letter_queue)
            }
    
    # 演示消息队列
    print("  消息队列演示:")
    
    mq = MessageQueue()
    
    # 定义处理器
    def order_handler(data):
        if data.get("amount", 0) > 0:
            return f"处理订单: {data}"
        else:
            raise ValueError("订单金额必须大于0")
    
    def email_handler(data):
        return f"发送邮件给: {data.get('to')}"
    
    # 订阅主题
    mq.subscribe("orders", order_handler)
    mq.subscribe("emails", email_handler)
    
    # 发布消息
    mq.publish("orders", {"id": 1, "amount": 100})
    mq.publish("orders", {"id": 2, "amount": -50})  # 会失败
    mq.publish("emails", {"to": "user@example.com", "subject": "Welcome"})
    
    # 消费消息
    print(f"    {mq.consume('orders')}")
    print(f"    {mq.consume('orders')}")  # 失败消息
    print(f"    {mq.consume('emails')}")
    
    print(f"    队列统计: {mq.get_stats()}")
    
    print("\nQ8: 异步任务调度器")
    
    import asyncio
    from typing import Coroutine
    from dataclasses import dataclass, field
    from enum import Enum
    
    class TaskStatus(Enum):
        PENDING = "pending"
        RUNNING = "running" 
        COMPLETED = "completed"
        FAILED = "failed"
        CANCELLED = "cancelled"
    
    @dataclass
    class Task:
        id: str
        coro: Coroutine
        status: TaskStatus = TaskStatus.PENDING
        result: Any = None
        error: Exception = None
        created_at: datetime = field(default_factory=datetime.now)
        started_at: Optional[datetime] = None
        completed_at: Optional[datetime] = None
    
    class AsyncTaskScheduler:
        """异步任务调度器"""
        
        def __init__(self, max_concurrent=5):
            self.max_concurrent = max_concurrent
            self.tasks = {}
            self.pending_queue = asyncio.Queue()
            self.running_tasks = set()
            self.workers = []
        
        async def submit_task(self, task_id: str, coro: Coroutine):
            """提交任务"""
            task = Task(task_id, coro)
            self.tasks[task_id] = task
            await self.pending_queue.put(task)
            return task_id
        
        async def worker(self, worker_id: int):
            """工作协程"""
            while True:
                task = await self.pending_queue.get()
                
                if task.id not in self.tasks:
                    continue
                
                task.status = TaskStatus.RUNNING
                task.started_at = datetime.now()
                self.running_tasks.add(task.id)
                
                try:
                    print(f"    Worker {worker_id} 开始执行任务 {task.id}")
                    result = await task.coro
                    task.result = result
                    task.status = TaskStatus.COMPLETED
                    print(f"    Worker {worker_id} 完成任务 {task.id}: {result}")
                
                except Exception as e:
                    task.error = e
                    task.status = TaskStatus.FAILED
                    print(f"    Worker {worker_id} 任务失败 {task.id}: {e}")
                
                finally:
                    task.completed_at = datetime.now()
                    self.running_tasks.discard(task.id)
                    self.pending_queue.task_done()
        
        async def start(self):
            """启动调度器"""
            for i in range(self.max_concurrent):
                worker = asyncio.create_task(self.worker(i))
                self.workers.append(worker)
        
        async def stop(self):
            """停止调度器"""
            for worker in self.workers:
                worker.cancel()
        
        def get_task_status(self, task_id: str):
            """获取任务状态"""
            task = self.tasks.get(task_id)
            if not task:
                return None
            
            return {
                "id": task.id,
                "status": task.status.value,
                "result": task.result,
                "error": str(task.error) if task.error else None,
                "duration": (task.completed_at - task.started_at).total_seconds() 
                           if task.started_at and task.completed_at else None
            }
        
        def get_stats(self):
            """获取统计信息"""
            status_counts = defaultdict(int)
            for task in self.tasks.values():
                status_counts[task.status.value] += 1
            
            return {
                "总任务数": len(self.tasks),
                "状态统计": dict(status_counts),
                "运行中": len(self.running_tasks),
                "待处理": self.pending_queue.qsize()
            }
    
    # 演示异步任务调度器
    async def demo_async_scheduler():
        print("  异步任务调度器演示:")
        
        scheduler = AsyncTaskScheduler(max_concurrent=2)
        await scheduler.start()
        
        # 定义示例任务
        async def cpu_task(task_id, duration):
            await asyncio.sleep(duration)
            return f"CPU任务{task_id}完成，耗时{duration}秒"
        
        async def io_task(task_id, url):
            await asyncio.sleep(0.5)  # 模拟网络请求
            return f"IO任务{task_id}获取{url}完成"
        
        # 提交任务
        task_ids = []
        for i in range(5):
            tid = await scheduler.submit_task(f"cpu_{i}", cpu_task(i, 1.0))
            task_ids.append(tid)
        
        for i in range(3):
            tid = await scheduler.submit_task(f"io_{i}", 
                                           io_task(i, f"http://api{i}.example.com"))
            task_ids.append(tid)
        
        # 等待所有任务完成
        await asyncio.sleep(3)
        
        # 检查任务状态
        for tid in task_ids[:3]:  # 只显示前3个
            status = scheduler.get_task_status(tid)
            print(f"      {status}")
        
        print(f"    调度器统计: {scheduler.get_stats()}")
        
        await scheduler.stop()
    
    # 运行异步演示
    try:
        asyncio.run(demo_async_scheduler())
    except Exception as e:
        print(f"    异步演示出错: {e}")
    
    print("\nQ9: 生产者-消费者模式")
    
    import threading
    import queue
    import random
    
    class ProducerConsumerSystem:
        """生产者-消费者系统"""
        
        def __init__(self, buffer_size=10):
            self.buffer = queue.Queue(maxsize=buffer_size)
            self.running = False
            self.stats = {
                "produced": 0,
                "consumed": 0,
                "buffer_peak": 0
            }
            self.stats_lock = threading.Lock()
        
        def producer(self, producer_id, item_count):
            """生产者"""
            for i in range(item_count):
                if not self.running:
                    break
                
                item = f"item_{producer_id}_{i}"
                try:
                    self.buffer.put(item, timeout=1)
                    
                    with self.stats_lock:
                        self.stats["produced"] += 1
                        current_size = self.buffer.qsize()
                        self.stats["buffer_peak"] = max(self.stats["buffer_peak"], current_size)
                    
                    print(f"    生产者{producer_id}生产: {item} (缓冲区大小: {current_size})")
                    time.sleep(random.uniform(0.1, 0.3))
                    
                except queue.Full:
                    print(f"    生产者{producer_id}缓冲区满，跳过: {item}")
        
        def consumer(self, consumer_id, consume_time):
            """消费者"""
            start_time = time.time()
            
            while time.time() - start_time < consume_time and self.running:
                try:
                    item = self.buffer.get(timeout=1)
                    
                    with self.stats_lock:
                        self.stats["consumed"] += 1
                    
                    print(f"    消费者{consumer_id}消费: {item} (缓冲区大小: {self.buffer.qsize()})")
                    time.sleep(random.uniform(0.2, 0.4))
                    self.buffer.task_done()
                    
                except queue.Empty:
                    print(f"    消费者{consumer_id}缓冲区空，等待...")
        
        def run(self, producer_count=2, consumer_count=2, run_time=5):
            """运行系统"""
            self.running = True
            threads = []
            
            # 启动生产者
            for i in range(producer_count):
                t = threading.Thread(target=self.producer, args=(i, 10))
                threads.append(t)
                t.start()
            
            # 启动消费者
            for i in range(consumer_count):
                t = threading.Thread(target=self.consumer, args=(i, run_time))
                threads.append(t)
                t.start()
            
            # 运行指定时间
            time.sleep(run_time)
            self.running = False
            
            # 等待所有线程结束
            for t in threads:
                t.join()
            
            return self.stats
    
    # 演示生产者-消费者
    print("  生产者-消费者演示:")
    
    system = ProducerConsumerSystem(buffer_size=5)
    final_stats = system.run(producer_count=2, consumer_count=2, run_time=3)
    
    print(f"    最终统计: {final_stats}")
    print(f"    剩余缓冲区: {system.buffer.qsize()}")

# 运行消息队列和异步处理
message_queue_async()

# ============================================================================
# 4. 系统设计面试技巧总结
# ============================================================================
print("\n\n🎯 4. 系统设计面试技巧总结")
print("-" * 50)

def system_design_tips():
    """系统设计面试技巧总结"""
    
    print("🏆 系统设计面试要点:")
    
    key_components = {
        "缓存层": [
            "LRU、LFU等淘汰策略的实现",
            "多级缓存的设计和一致性",
            "分布式缓存的一致性哈希",
            "缓存穿透、雪崩、击穿的解决方案"
        ],
        "数据存储": [
            "关系型vs非关系型数据库选择",
            "数据库分片和分区策略",
            "主从复制和读写分离",
            "事务处理和ACID特性"
        ],
        "消息队列": [
            "发布-订阅模式的实现",
            "消息的可靠传输和幂等性",
            "死信队列和重试机制",
            "异步处理和流控制"
        ],
        "负载均衡": [
            "轮询、加权、最少连接算法",
            "一致性哈希的负载分布",
            "健康检查和故障转移",
            "会话粘性和无状态设计"
        ]
    }
    
    for component, details in key_components.items():
        print(f"\n{component}:")
        for detail in details:
            print(f"  • {detail}")
    
    print("\n💡 系统设计方法论:")
    
    methodology = [
        "🎯 需求分析：功能需求 + 非功能需求",
        "📊 容量估算：QPS、存储、带宽计算",
        "🏗️ 架构设计：从简单到复杂，逐步演进",
        "🔧 技术选择：根据场景选择合适的技术栈",
        "⚡ 性能优化：缓存、异步、分布式处理",
        "🛡️ 可靠性：容错、监控、降级策略"
    ]
    
    for method in methodology:
        print(f"  {method}")
    
    print("\n🔥 常见系统设计题:")
    
    common_problems = [
        "设计URL短链接服务（如TinyURL）",
        "设计聊天系统（如WhatsApp）",
        "设计新闻订阅系统（如Twitter）",
        "设计搜索引擎（如Google）",
        "设计视频网站（如YouTube）",
        "设计分布式缓存系统",
        "设计限流系统（Rate Limiter）",
        "设计日志收集系统"
    ]
    
    for i, problem in enumerate(common_problems, 1):
        print(f"  {i}. {problem}")
    
    print("\n📋 Python在系统设计中的优势:")
    
    python_advantages = [
        "丰富的网络和并发库（asyncio、concurrent.futures）",
        "强大的数据处理能力（pandas、numpy）",
        "完善的Web框架生态（Django、Flask、FastAPI）",
        "优秀的序列化支持（pickle、json、msgpack）",
        "内置的数据结构适合原型设计",
        "简洁的语法便于快速实现和迭代",
        "强大的第三方库生态系统",
        "良好的跨平台兼容性"
    ]
    
    for advantage in python_advantages:
        print(f"  ✓ {advantage}")
    
    print("\n⚠️  需要注意的限制:")
    
    limitations = [
        "GIL限制真正的多线程并发",
        "相比C/C++性能较低，需要优化热点",
        "内存使用相对较高",
        "移动端支持有限"
    ]
    
    for limitation in limitations:
        print(f"  • {limitation}")

# 运行系统设计技巧总结
system_design_tips()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 Python系统设计面试题完成！")
    print("="*70)
    
    print("\n📊 内容覆盖:")
    coverage = [
        "✅ 缓存系统：LRU实现、多级缓存、一致性哈希",
        "✅ 数据库设计：简单ORM、连接池、分片策略",
        "✅ 消息队列：发布订阅、异步调度、生产消费者",
        "✅ 系统架构：负载均衡、容错处理、性能优化",
        "✅ Python特性：在系统设计中的应用和限制",
        "✅ 面试技巧：设计方法论、常见问题、答题策略"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print("\n💪 系统设计能力提升，面试脱颖而出！")
