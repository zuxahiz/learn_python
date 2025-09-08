#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
系统设计编程题

本文件包含系统设计相关的编程实现题目，包括：
缓存系统、限流器、分布式锁、消息队列、负载均衡器等
"""

import time
import threading
import hashlib
from typing import Dict, List, Optional, Any, Callable
from collections import defaultdict, deque, OrderedDict
from dataclasses import dataclass
from datetime import datetime, timedelta
import heapq
import random
import weakref
from abc import ABC, abstractmethod

print("="*70)
print("系统设计编程题")
print("="*70)

# ============================================================================
# 1. 缓存系统实现
# ============================================================================
print("\n💾 1. 缓存系统实现")
print("-" * 50)

def cache_implementations():
    """各种缓存系统的实现"""
    
    print("Q1: 实现LRU缓存")
    
    class LRUCache:
        """最近最少使用缓存实现"""
        
        class Node:
            def __init__(self, key=0, value=0):
                self.key = key
                self.value = value
                self.prev = None
                self.next = None
        
        def __init__(self, capacity: int):
            self.capacity = capacity
            self.cache = {}  # key -> node
            
            # 创建哑元头尾节点
            self.head = self.Node()
            self.tail = self.Node()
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
            """弹出尾部节点"""
            last_node = self.tail.prev
            self._remove_node(last_node)
            return last_node
        
        def get(self, key: int) -> int:
            """获取缓存值"""
            node = self.cache.get(key)
            
            if not node:
                return -1
            
            # 移动到头部（最近使用）
            self._move_to_head(node)
            return node.value
        
        def put(self, key: int, value: int) -> None:
            """设置缓存值"""
            node = self.cache.get(key)
            
            if not node:
                new_node = self.Node(key, value)
                
                if len(self.cache) >= self.capacity:
                    # 移除最少使用的节点
                    tail = self._pop_tail()
                    del self.cache[tail.key]
                
                self.cache[key] = new_node
                self._add_node(new_node)
            else:
                # 更新现有节点
                node.value = value
                self._move_to_head(node)
        
        def display(self):
            """显示缓存状态"""
            items = []
            current = self.head.next
            while current != self.tail:
                items.append(f"({current.key}:{current.value})")
                current = current.next
            return " -> ".join(items)
    
    # 测试LRU缓存
    print("  LRU缓存测试:")
    lru = LRUCache(3)
    
    operations = [
        ("put", 1, 1), ("put", 2, 2), ("put", 3, 3),
        ("get", 2, None), ("put", 4, 4), ("get", 1, None),
        ("get", 3, None), ("get", 4, None)
    ]
    
    for op in operations:
        if op[0] == "put":
            lru.put(op[1], op[2])
            print(f"    put({op[1]}, {op[2]}) -> {lru.display()}")
        else:
            result = lru.get(op[1])
            print(f"    get({op[1]}) -> {result}, cache: {lru.display()}")
    
    print("\nQ2: 实现LFU缓存")
    
    class LFUCache:
        """最少使用频率缓存实现"""
        
        def __init__(self, capacity: int):
            self.capacity = capacity
            self.cache = {}  # key -> (value, frequency)
            self.frequencies = defaultdict(OrderedDict)  # frequency -> {key: value}
            self.min_frequency = 0
        
        def get(self, key: int) -> int:
            """获取值"""
            if key not in self.cache:
                return -1
            
            value, freq = self.cache[key]
            
            # 移除旧频率记录
            del self.frequencies[freq][key]
            if not self.frequencies[freq] and self.min_frequency == freq:
                self.min_frequency += 1
            
            # 增加频率
            new_freq = freq + 1
            self.cache[key] = (value, new_freq)
            self.frequencies[new_freq][key] = value
            
            return value
        
        def put(self, key: int, value: int) -> None:
            """设置值"""
            if self.capacity <= 0:
                return
            
            if key in self.cache:
                # 更新现有键
                old_value, freq = self.cache[key]
                self.cache[key] = (value, freq)
                self.frequencies[freq][key] = value
                self.get(key)  # 更新频率
                return
            
            # 容量检查
            if len(self.cache) >= self.capacity:
                # 移除最少使用的键
                lfu_key, _ = self.frequencies[self.min_frequency].popitem(last=False)
                del self.cache[lfu_key]
            
            # 添加新键
            self.cache[key] = (value, 1)
            self.frequencies[1][key] = value
            self.min_frequency = 1
        
        def display(self):
            """显示缓存状态"""
            items = []
            for key, (value, freq) in self.cache.items():
                items.append(f"{key}:{value}(f{freq})")
            return "{" + ", ".join(items) + "}"
    
    # 测试LFU缓存
    print("  LFU缓存测试:")
    lfu = LFUCache(2)
    
    operations = [
        ("put", 1, 1), ("put", 2, 2), ("get", 1, None),
        ("put", 3, 3), ("get", 2, None), ("get", 3, None),
        ("put", 4, 4), ("get", 1, None), ("get", 3, None), ("get", 4, None)
    ]
    
    for op in operations:
        if op[0] == "put":
            lfu.put(op[1], op[2])
            print(f"    put({op[1]}, {op[2]}) -> {lfu.display()}")
        else:
            result = lfu.get(op[1])
            print(f"    get({op[1]}) -> {result}, cache: {lfu.display()}")

# 运行缓存实现
cache_implementations()

# ============================================================================
# 2. 限流器实现
# ============================================================================
print("\n\n🚦 2. 限流器实现")
print("-" * 50)

def rate_limiter_implementations():
    """各种限流器的实现"""
    
    print("Q3: 令牌桶限流器")
    
    class TokenBucket:
        """令牌桶限流器"""
        
        def __init__(self, capacity: int, refill_rate: float):
            self.capacity = capacity  # 桶容量
            self.tokens = capacity  # 当前令牌数
            self.refill_rate = refill_rate  # 每秒补充速率
            self.last_refill = time.time()
            self.lock = threading.Lock()
        
        def _refill(self):
            """补充令牌"""
            now = time.time()
            time_passed = now - self.last_refill
            
            # 计算应该补充的令牌数
            tokens_to_add = time_passed * self.refill_rate
            self.tokens = min(self.capacity, self.tokens + tokens_to_add)
            self.last_refill = now
        
        def consume(self, tokens: int = 1) -> bool:
            """消费令牌"""
            with self.lock:
                self._refill()
                
                if self.tokens >= tokens:
                    self.tokens -= tokens
                    return True
                return False
        
        def get_available_tokens(self) -> int:
            """获取可用令牌数"""
            with self.lock:
                self._refill()
                return int(self.tokens)
    
    # 测试令牌桶
    print("  令牌桶测试:")
    bucket = TokenBucket(capacity=5, refill_rate=2.0)  # 每秒补充2个令牌
    
    print(f"    初始令牌数: {bucket.get_available_tokens()}")
    
    # 快速消费
    for i in range(7):
        success = bucket.consume(1)
        tokens = bucket.get_available_tokens()
        print(f"    请求{i+1}: {'成功' if success else '被限流'}, 剩余令牌: {tokens}")
    
    # 等待补充
    print("    等待1秒补充令牌...")
    time.sleep(1.1)
    tokens = bucket.get_available_tokens()
    print(f"    补充后令牌数: {tokens}")
    
    print("\nQ4: 滑动窗口限流器")
    
    class SlidingWindowRateLimiter:
        """滑动窗口限流器"""
        
        def __init__(self, max_requests: int, window_size: int):
            self.max_requests = max_requests
            self.window_size = window_size  # 窗口大小（秒）
            self.requests = deque()  # 存储请求时间戳
            self.lock = threading.Lock()
        
        def allow_request(self, user_id: str = "default") -> bool:
            """检查是否允许请求"""
            with self.lock:
                now = time.time()
                
                # 移除窗口外的请求
                while self.requests and self.requests[0] <= now - self.window_size:
                    self.requests.popleft()
                
                # 检查是否超过限制
                if len(self.requests) < self.max_requests:
                    self.requests.append(now)
                    return True
                return False
        
        def get_request_count(self) -> int:
            """获取当前窗口内的请求数"""
            with self.lock:
                now = time.time()
                
                # 清理过期请求
                while self.requests and self.requests[0] <= now - self.window_size:
                    self.requests.popleft()
                
                return len(self.requests)
    
    # 测试滑动窗口
    print("  滑动窗口测试:")
    limiter = SlidingWindowRateLimiter(max_requests=3, window_size=2)
    
    for i in range(5):
        allowed = limiter.allow_request()
        count = limiter.get_request_count()
        print(f"    请求{i+1}: {'允许' if allowed else '被限流'}, 窗口内请求数: {count}")
        time.sleep(0.3)
    
    print("\nQ5: 分布式限流器")
    
    class DistributedRateLimiter:
        """分布式限流器（模拟）"""
        
        def __init__(self, max_requests: int, window_size: int):
            self.max_requests = max_requests
            self.window_size = window_size
            # 模拟Redis存储
            self.storage = {}
            self.lock = threading.Lock()
        
        def _get_window_key(self, user_id: str, timestamp: int) -> str:
            """获取窗口键"""
            window = timestamp // self.window_size
            return f"rate_limit:{user_id}:{window}"
        
        def allow_request(self, user_id: str) -> bool:
            """检查是否允许请求"""
            with self.lock:
                now = int(time.time())
                window_key = self._get_window_key(user_id, now)
                
                # 获取当前窗口的请求数
                current_count = self.storage.get(window_key, 0)
                
                if current_count < self.max_requests:
                    # 增加计数
                    self.storage[window_key] = current_count + 1
                    
                    # 清理过期的窗口（简化实现）
                    self._cleanup_expired_windows(user_id, now)
                    
                    return True
                return False
        
        def _cleanup_expired_windows(self, user_id: str, current_time: int):
            """清理过期窗口"""
            expired_keys = []
            for key in self.storage.keys():
                if key.startswith(f"rate_limit:{user_id}:"):
                    window = int(key.split(":")[-1])
                    if (current_time // self.window_size) - window > 2:
                        expired_keys.append(key)
            
            for key in expired_keys:
                del self.storage[key]
        
        def get_remaining_requests(self, user_id: str) -> int:
            """获取剩余请求数"""
            with self.lock:
                now = int(time.time())
                window_key = self._get_window_key(user_id, now)
                used = self.storage.get(window_key, 0)
                return max(0, self.max_requests - used)
    
    # 测试分布式限流器
    print("  分布式限流器测试:")
    dist_limiter = DistributedRateLimiter(max_requests=5, window_size=3)
    
    users = ["user1", "user2", "user1", "user1", "user2", "user1"]
    
    for i, user in enumerate(users):
        allowed = dist_limiter.allow_request(user)
        remaining = dist_limiter.get_remaining_requests(user)
        print(f"    请求{i+1} ({user}): {'允许' if allowed else '被限流'}, 剩余: {remaining}")

# 运行限流器实现
rate_limiter_implementations()

# ============================================================================
# 3. 分布式锁实现
# ============================================================================
print("\n\n🔒 3. 分布式锁实现")
print("-" * 50)

def distributed_lock_implementations():
    """分布式锁实现"""
    
    print("Q6: 基于Redis的分布式锁")
    
    class RedisDistributedLock:
        """模拟基于Redis的分布式锁"""
        
        def __init__(self, redis_client=None):
            # 模拟Redis客户端
            self.redis = redis_client or {}
            self.lock = threading.Lock()  # 模拟Redis的原子操作
        
        def acquire_lock(self, lock_key: str, expire_time: int = 30, timeout: int = 10) -> Optional[str]:
            """获取分布式锁"""
            import uuid
            lock_id = str(uuid.uuid4())
            end_time = time.time() + timeout
            
            while time.time() < end_time:
                with self.lock:
                    # 模拟Redis SET NX EX命令
                    if lock_key not in self.redis:
                        self.redis[lock_key] = {
                            'value': lock_id,
                            'expire_at': time.time() + expire_time
                        }
                        return lock_id
                    else:
                        # 检查是否过期
                        if time.time() > self.redis[lock_key]['expire_at']:
                            del self.redis[lock_key]
                            continue
                
                time.sleep(0.1)  # 等待重试
            
            return None
        
        def release_lock(self, lock_key: str, lock_id: str) -> bool:
            """释放分布式锁"""
            with self.lock:
                if lock_key in self.redis:
                    if self.redis[lock_key]['value'] == lock_id:
                        del self.redis[lock_key]
                        return True
                return False
        
        def renew_lock(self, lock_key: str, lock_id: str, expire_time: int = 30) -> bool:
            """续期分布式锁"""
            with self.lock:
                if lock_key in self.redis:
                    if self.redis[lock_key]['value'] == lock_id:
                        self.redis[lock_key]['expire_at'] = time.time() + expire_time
                        return True
                return False
    
    class DistributedLockContext:
        """分布式锁上下文管理器"""
        
        def __init__(self, lock_manager, lock_key: str, expire_time: int = 30, timeout: int = 10):
            self.lock_manager = lock_manager
            self.lock_key = lock_key
            self.expire_time = expire_time
            self.timeout = timeout
            self.lock_id = None
        
        def __enter__(self):
            self.lock_id = self.lock_manager.acquire_lock(
                self.lock_key, self.expire_time, self.timeout
            )
            if not self.lock_id:
                raise TimeoutError(f"无法在{self.timeout}秒内获取锁: {self.lock_key}")
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            if self.lock_id:
                self.lock_manager.release_lock(self.lock_key, self.lock_id)
    
    # 测试分布式锁
    print("  分布式锁测试:")
    
    lock_manager = RedisDistributedLock()
    
    def worker(worker_id: int, task_count: int):
        """模拟工作进程"""
        results = []
        for i in range(task_count):
            try:
                with DistributedLockContext(lock_manager, "critical_resource", expire_time=2, timeout=1):
                    # 模拟临界区操作
                    print(f"      Worker {worker_id} 获得锁，执行任务 {i+1}")
                    time.sleep(0.3)
                    results.append(f"Worker{worker_id}-Task{i+1}")
                    print(f"      Worker {worker_id} 完成任务 {i+1}")
            except TimeoutError:
                print(f"      Worker {worker_id} 获取锁超时，任务 {i+1} 跳过")
        return results
    
    # 模拟多个进程竞争锁
    import threading
    
    threads = []
    results = {}
    
    def run_worker(wid, count):
        results[wid] = worker(wid, count)
    
    for i in range(3):
        t = threading.Thread(target=run_worker, args=(i, 2))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
    
    print("    所有工作完成:")
    for worker_id, worker_results in results.items():
        print(f"      Worker {worker_id}: {worker_results}")

# 运行分布式锁实现
distributed_lock_implementations()

# ============================================================================
# 4. 消息队列实现
# ============================================================================
print("\n\n📨 4. 消息队列实现")
print("-" * 50)

def message_queue_implementations():
    """消息队列实现"""
    
    print("Q7: 内存消息队列")
    
    @dataclass
    class Message:
        id: str
        topic: str
        payload: Any
        timestamp: float
        retry_count: int = 0
        max_retries: int = 3
    
    class InMemoryMessageQueue:
        """内存消息队列"""
        
        def __init__(self):
            self.topics = defaultdict(deque)  # topic -> queue
            self.subscribers = defaultdict(list)  # topic -> [callback]
            self.dead_letter_queue = deque()
            self.lock = threading.Lock()
            self.message_counter = 0
        
        def publish(self, topic: str, payload: Any) -> str:
            """发布消息"""
            with self.lock:
                self.message_counter += 1
                message = Message(
                    id=f"msg_{self.message_counter}",
                    topic=topic,
                    payload=payload,
                    timestamp=time.time()
                )
                self.topics[topic].append(message)
                return message.id
        
        def subscribe(self, topic: str, callback: Callable):
            """订阅主题"""
            with self.lock:
                self.subscribers[topic].append(callback)
        
        def unsubscribe(self, topic: str, callback: Callable):
            """取消订阅"""
            with self.lock:
                if callback in self.subscribers[topic]:
                    self.subscribers[topic].remove(callback)
        
        def consume(self, topic: str, timeout: float = 1.0) -> Optional[Message]:
            """消费消息"""
            end_time = time.time() + timeout
            
            while time.time() < end_time:
                with self.lock:
                    if self.topics[topic]:
                        message = self.topics[topic].popleft()
                        
                        # 尝试处理消息
                        try:
                            for callback in self.subscribers[topic]:
                                callback(message)
                            return message
                        except Exception as e:
                            print(f"      消息处理失败: {e}")
                            message.retry_count += 1
                            
                            if message.retry_count < message.max_retries:
                                # 重新入队
                                self.topics[topic].appendleft(message)
                            else:
                                # 进入死信队列
                                self.dead_letter_queue.append(message)
                            return message
                
                time.sleep(0.1)
            
            return None
        
        def get_queue_stats(self) -> Dict[str, Any]:
            """获取队列统计"""
            with self.lock:
                stats = {}
                for topic, queue in self.topics.items():
                    stats[topic] = {
                        'pending_messages': len(queue),
                        'subscribers': len(self.subscribers[topic])
                    }
                stats['dead_letter_queue'] = len(self.dead_letter_queue)
                return stats
    
    # 测试消息队列
    print("  内存消息队列测试:")
    
    mq = InMemoryMessageQueue()
    
    def order_processor(message: Message):
        """订单处理器"""
        print(f"      处理订单: {message.payload}")
        if message.payload.get('amount', 0) < 0:
            raise ValueError("订单金额不能为负数")
    
    def email_sender(message: Message):
        """邮件发送器"""
        print(f"      发送邮件: {message.payload}")
    
    # 订阅主题
    mq.subscribe("orders", order_processor)
    mq.subscribe("emails", email_sender)
    
    # 发布消息
    mq.publish("orders", {"order_id": 1, "amount": 100})
    mq.publish("orders", {"order_id": 2, "amount": -50})  # 会失败
    mq.publish("emails", {"to": "user@example.com", "subject": "Welcome"})
    
    # 消费消息
    print("    开始消费消息:")
    for _ in range(5):
        message = mq.consume("orders", timeout=0.5)
        if message:
            print(f"      消费了消息: {message.id}")
        else:
            break
    
    for _ in range(2):
        message = mq.consume("emails", timeout=0.5)
        if message:
            print(f"      消费了消息: {message.id}")
        else:
            break
    
    print(f"    队列状态: {mq.get_queue_stats()}")
    
    print("\nQ8: 优先级消息队列")
    
    class PriorityMessage:
        """优先级消息"""
        
        def __init__(self, priority: int, message_id: str, payload: Any):
            self.priority = priority
            self.message_id = message_id
            self.payload = payload
            self.timestamp = time.time()
        
        def __lt__(self, other):
            # 优先级高的先处理，相同优先级按时间戳
            if self.priority != other.priority:
                return self.priority > other.priority  # 数字越大优先级越高
            return self.timestamp < other.timestamp
        
        def __repr__(self):
            return f"PriorityMessage(p={self.priority}, id={self.message_id})"
    
    class PriorityMessageQueue:
        """优先级消息队列"""
        
        def __init__(self):
            self.heap = []
            self.lock = threading.Lock()
            self.message_counter = 0
        
        def publish(self, priority: int, payload: Any) -> str:
            """发布优先级消息"""
            with self.lock:
                self.message_counter += 1
                message = PriorityMessage(
                    priority=priority,
                    message_id=f"pmsg_{self.message_counter}",
                    payload=payload
                )
                heapq.heappush(self.heap, message)
                return message.message_id
        
        def consume(self, timeout: float = 1.0) -> Optional[PriorityMessage]:
            """消费最高优先级消息"""
            end_time = time.time() + timeout
            
            while time.time() < end_time:
                with self.lock:
                    if self.heap:
                        return heapq.heappop(self.heap)
                
                time.sleep(0.1)
            
            return None
        
        def size(self) -> int:
            """队列大小"""
            with self.lock:
                return len(self.heap)
        
        def peek(self) -> Optional[PriorityMessage]:
            """查看最高优先级消息（不移除）"""
            with self.lock:
                return self.heap[0] if self.heap else None
    
    # 测试优先级消息队列
    print("  优先级消息队列测试:")
    
    pq = PriorityMessageQueue()
    
    # 发布不同优先级的消息
    pq.publish(1, "低优先级消息1")
    pq.publish(3, "高优先级消息1")
    pq.publish(2, "中优先级消息1")
    pq.publish(3, "高优先级消息2")
    pq.publish(1, "低优先级消息2")
    
    print(f"    队列大小: {pq.size()}")
    print(f"    下一个消息: {pq.peek()}")
    
    # 按优先级消费
    print("    按优先级消费:")
    while pq.size() > 0:
        message = pq.consume()
        if message:
            print(f"      消费: {message} - {message.payload}")

# 运行消息队列实现
message_queue_implementations()

# ============================================================================
# 5. 负载均衡器实现
# ============================================================================
print("\n\n⚖️ 5. 负载均衡器实现")
print("-" * 50)

def load_balancer_implementations():
    """负载均衡器实现"""
    
    print("Q9: 负载均衡算法")
    
    @dataclass
    class Server:
        id: str
        weight: int = 1
        active_connections: int = 0
        is_healthy: bool = True
        last_health_check: float = 0
        
        def __post_init__(self):
            self.last_health_check = time.time()
    
    class LoadBalancer(ABC):
        """负载均衡器抽象基类"""
        
        def __init__(self, servers: List[Server]):
            self.servers = servers
            self.lock = threading.Lock()
        
        @abstractmethod
        def select_server(self) -> Optional[Server]:
            """选择服务器"""
            pass
        
        def add_server(self, server: Server):
            """添加服务器"""
            with self.lock:
                self.servers.append(server)
        
        def remove_server(self, server_id: str):
            """移除服务器"""
            with self.lock:
                self.servers = [s for s in self.servers if s.id != server_id]
        
        def health_check(self):
            """健康检查（简化实现）"""
            now = time.time()
            for server in self.servers:
                if now - server.last_health_check > 30:  # 30秒无响应认为不健康
                    server.is_healthy = False
                server.last_health_check = now
    
    class RoundRobinLoadBalancer(LoadBalancer):
        """轮询负载均衡器"""
        
        def __init__(self, servers: List[Server]):
            super().__init__(servers)
            self.current_index = 0
        
        def select_server(self) -> Optional[Server]:
            with self.lock:
                healthy_servers = [s for s in self.servers if s.is_healthy]
                if not healthy_servers:
                    return None
                
                server = healthy_servers[self.current_index % len(healthy_servers)]
                self.current_index = (self.current_index + 1) % len(healthy_servers)
                return server
    
    class WeightedRoundRobinLoadBalancer(LoadBalancer):
        """加权轮询负载均衡器"""
        
        def __init__(self, servers: List[Server]):
            super().__init__(servers)
            self.current_weights = {s.id: 0 for s in servers}
        
        def select_server(self) -> Optional[Server]:
            with self.lock:
                healthy_servers = [s for s in self.servers if s.is_healthy]
                if not healthy_servers:
                    return None
                
                # 更新当前权重
                total_weight = sum(s.weight for s in healthy_servers)
                
                for server in healthy_servers:
                    self.current_weights[server.id] += server.weight
                
                # 选择当前权重最高的服务器
                selected_server = max(healthy_servers, 
                                    key=lambda s: self.current_weights[s.id])
                
                # 减少选中服务器的权重
                self.current_weights[selected_server.id] -= total_weight
                
                return selected_server
    
    class LeastConnectionsLoadBalancer(LoadBalancer):
        """最少连接数负载均衡器"""
        
        def select_server(self) -> Optional[Server]:
            with self.lock:
                healthy_servers = [s for s in self.servers if s.is_healthy]
                if not healthy_servers:
                    return None
                
                # 选择连接数最少的服务器
                return min(healthy_servers, key=lambda s: s.active_connections)
    
    class ConsistentHashLoadBalancer(LoadBalancer):
        """一致性哈希负载均衡器"""
        
        def __init__(self, servers: List[Server], virtual_nodes: int = 150):
            super().__init__(servers)
            self.virtual_nodes = virtual_nodes
            self.ring = {}
            self.sorted_keys = []
            self._build_ring()
        
        def _hash(self, key: str) -> int:
            return int(hashlib.md5(key.encode()).hexdigest(), 16)
        
        def _build_ring(self):
            """构建哈希环"""
            self.ring.clear()
            self.sorted_keys.clear()
            
            for server in self.servers:
                if server.is_healthy:
                    for i in range(self.virtual_nodes):
                        virtual_key = f"{server.id}:{i}"
                        hash_value = self._hash(virtual_key)
                        self.ring[hash_value] = server
                        self.sorted_keys.append(hash_value)
            
            self.sorted_keys.sort()
        
        def select_server(self, key: str = None) -> Optional[Server]:
            """根据键选择服务器"""
            if key is None:
                key = f"request_{time.time()}_{random.randint(1, 1000)}"
            
            with self.lock:
                if not self.sorted_keys:
                    self._build_ring()
                
                if not self.sorted_keys:
                    return None
                
                hash_value = self._hash(key)
                
                # 找到第一个大于等于hash_value的节点
                for ring_key in self.sorted_keys:
                    if ring_key >= hash_value:
                        return self.ring[ring_key]
                
                # 如果没找到，返回第一个节点（环形）
                return self.ring[self.sorted_keys[0]]
    
    # 测试负载均衡器
    print("  负载均衡器测试:")
    
    servers = [
        Server("server1", weight=1),
        Server("server2", weight=2), 
        Server("server3", weight=1),
        Server("server4", weight=3)
    ]
    
    # 轮询测试
    print("    轮询负载均衡:")
    rr_lb = RoundRobinLoadBalancer(servers.copy())
    for i in range(8):
        server = rr_lb.select_server()
        print(f"      请求{i+1} -> {server.id if server else 'None'}")
    
    # 加权轮询测试
    print("    加权轮询负载均衡:")
    wrr_lb = WeightedRoundRobinLoadBalancer(servers.copy())
    server_counts = defaultdict(int)
    for i in range(12):
        server = wrr_lb.select_server()
        if server:
            server_counts[server.id] += 1
    
    for server_id, count in server_counts.items():
        weight = next(s.weight for s in servers if s.id == server_id)
        print(f"      {server_id} (权重{weight}): {count}次请求")
    
    # 最少连接测试
    print("    最少连接负载均衡:")
    lc_lb = LeastConnectionsLoadBalancer(servers.copy())
    
    # 模拟不同的连接数
    servers[0].active_connections = 5
    servers[1].active_connections = 2
    servers[2].active_connections = 8
    servers[3].active_connections = 1
    
    for i in range(4):
        server = lc_lb.select_server()
        print(f"      请求{i+1} -> {server.id} (连接数: {server.active_connections})")
    
    # 一致性哈希测试
    print("    一致性哈希负载均衡:")
    ch_lb = ConsistentHashLoadBalancer(servers.copy(), virtual_nodes=50)
    
    test_keys = ["user1", "user2", "user3", "user1", "user4", "user2"]
    for key in test_keys:
        server = ch_lb.select_server(key)
        print(f"      {key} -> {server.id if server else 'None'}")

# 运行负载均衡器实现
load_balancer_implementations()

# ============================================================================
# 6. 系统设计编程技巧总结
# ============================================================================
print("\n\n🎯 6. 系统设计编程技巧总结")
print("-" * 50)

def system_design_tips():
    """系统设计编程技巧总结"""
    
    print("🏆 系统设计编程要点:")
    
    design_patterns = {
        "缓存系统": [
            "LRU/LFU算法的正确实现",
            "双向链表+哈希表的数据结构选择",
            "线程安全的考虑",
            "过期策略和内存管理"
        ],
        "限流系统": [
            "令牌桶vs滑动窗口的适用场景",
            "分布式环境下的一致性问题",
            "性能与精确度的权衡",
            "突发流量的处理策略"
        ],
        "分布式锁": [
            "锁的获取、释放和续期机制",
            "死锁和锁超时的处理",
            "主从切换时的锁一致性",
            "可重入锁的实现考虑"
        ],
        "消息队列": [
            "消息的持久化和可靠传输",
            "死信队列和重试机制",
            "优先级队列的堆数据结构",
            "消费者组和负载均衡"
        ],
        "负载均衡": [
            "不同算法的适用场景",
            "健康检查和故障转移",
            "一致性哈希的虚拟节点",
            "权重配置的动态调整"
        ]
    }
    
    for category, points in design_patterns.items():
        print(f"\n{category}:")
        for point in points:
            print(f"  • {point}")
    
    print("\n💡 编程实现技巧:")
    
    implementation_tips = [
        "🔒 线程安全：合理使用锁，避免死锁",
        "📊 数据结构：选择合适的内置数据结构",
        "⏱️ 时间处理：统一时间戳管理",
        "🧪 边界条件：处理空队列、满容量等情况",
        "🔄 状态管理：清晰的状态转换逻辑",
        "📈 性能优化：避免不必要的计算和内存分配",
        "🛡️ 异常处理：优雅的错误处理和恢复",
        "📝 代码可读性：清晰的命名和注释"
    ]
    
    for tip in implementation_tips:
        print(f"  {tip}")
    
    print("\n🔥 面试评分要点:")
    
    evaluation_criteria = [
        "算法正确性：核心逻辑是否正确",
        "代码质量：结构清晰、命名规范",
        "边界处理：考虑各种异常情况",
        "性能分析：时间空间复杂度分析",
        "扩展性：代码是否容易修改和扩展",
        "测试意识：能否给出测试用例",
        "系统思维：考虑实际部署的问题",
        "沟通能力：能否清晰解释设计思路"
    ]
    
    for i, criterion in enumerate(evaluation_criteria, 1):
        print(f"  {i}. {criterion}")
    
    print("\n⚠️  常见陷阱:")
    
    common_mistakes = [
        "忽略线程安全问题",
        "数据结构选择不当导致性能问题", 
        "边界条件处理不完整",
        "内存泄漏和资源未释放",
        "过度设计vs设计不足",
        "忽略系统的可观测性",
        "不考虑故障恢复机制",
        "代码复杂度过高难以维护"
    ]
    
    for mistake in common_mistakes:
        print(f"  ⚠️  {mistake}")

# 运行系统设计技巧总结
system_design_tips()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 系统设计编程题完成！")
    print("="*70)
    
    print("\n📊 内容覆盖:")
    coverage = [
        "✅ 缓存系统：LRU、LFU缓存的完整实现",
        "✅ 限流系统：令牌桶、滑动窗口、分布式限流器",
        "✅ 分布式锁：基于Redis的分布式锁实现",
        "✅ 消息队列：内存队列、优先级队列实现",
        "✅ 负载均衡：多种算法的完整实现",
        "✅ 编程技巧：线程安全、性能优化、代码质量"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print("\n💪 系统设计编程能力全面提升！")
