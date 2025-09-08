#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
哈希表与散列数据结构详解

本文件深入讲解哈希表的原理和实现，包括：
哈希函数设计、冲突解决方案、负载因子、动态扩容、哈希表应用等
"""

import hashlib
import random
import time
from typing import Any, List, Optional, Tuple, Iterator

print("="*70)
print("哈希表与散列数据结构详解")
print("="*70)

# ============================================================================
# 1. 哈希表基础概念
# ============================================================================
print("\n📚 1. 哈希表基础概念")
print("-" * 50)

def hash_table_concepts():
    """哈希表基础概念介绍"""
    
    print("💡 哈希表核心概念:")
    concepts = [
        "哈希函数：将键映射到数组索引的函数",
        "哈希冲突：不同键映射到相同索引的情况",
        "负载因子：已存储元素数量与表大小的比值",
        "动态扩容：当负载因子过高时自动增大表空间"
    ]
    
    for concept in concepts:
        print(f"  • {concept}")
    
    print("\n⚡ 哈希表优势:")
    advantages = [
        "平均O(1)的查找、插入、删除时间复杂度",
        "空间效率相对较高",
        "支持动态大小调整",
        "适合实现关联数据结构"
    ]
    
    for advantage in advantages:
        print(f"  ✓ {advantage}")
    
    print("\n⚠️ 哈希表劣势:")
    disadvantages = [
        "最坏情况下时间复杂度退化为O(n)",
        "不保持元素的插入顺序",
        "需要处理哈希冲突",
        "空间利用率不是100%"
    ]
    
    for disadvantage in disadvantages:
        print(f"  ⚠️ {disadvantage}")
    
    print("\n🎯 应用场景:")
    applications = [
        "字典/映射数据结构",
        "集合数据结构",
        "缓存系统（LRU、LFU）",
        "数据库索引",
        "编译器符号表",
        "路由表"
    ]
    
    for app in applications:
        print(f"  • {app}")

# 运行基础概念介绍
hash_table_concepts()

# ============================================================================
# 2. 哈希函数设计
# ============================================================================
print("\n\n🔢 2. 哈希函数设计")
print("-" * 50)

class HashFunction:
    """哈希函数实现类"""
    
    @staticmethod
    def division_method(key: int, table_size: int) -> int:
        """除法散列法"""
        return key % table_size
    
    @staticmethod
    def multiplication_method(key: int, table_size: int, A: float = 0.6180339887) -> int:
        """乘法散列法"""
        return int(table_size * ((key * A) % 1))
    
    @staticmethod
    def universal_hash(key: int, table_size: int, a: int, b: int, p: int) -> int:
        """通用散列法"""
        return ((a * key + b) % p) % table_size
    
    @staticmethod
    def string_hash_djb2(string: str) -> int:
        """DJB2字符串散列算法"""
        hash_value = 5381
        for char in string:
            hash_value = ((hash_value << 5) + hash_value) + ord(char)
        return hash_value & 0xFFFFFFFF  # 确保是32位无符号整数
    
    @staticmethod
    def string_hash_sdbm(string: str) -> int:
        """SDBM字符串散列算法"""
        hash_value = 0
        for char in string:
            hash_value = ord(char) + (hash_value << 6) + (hash_value << 16) - hash_value
        return hash_value & 0xFFFFFFFF
    
    @staticmethod
    def string_hash_fnv1a(string: str) -> int:
        """FNV-1a字符串散列算法"""
        FNV_OFFSET_BASIS = 2166136261
        FNV_PRIME = 16777619
        
        hash_value = FNV_OFFSET_BASIS
        for char in string:
            hash_value ^= ord(char)
            hash_value *= FNV_PRIME
            hash_value &= 0xFFFFFFFF
        
        return hash_value
    
    @staticmethod
    def polynomial_rolling_hash(string: str, base: int = 31, mod: int = 10**9 + 7) -> int:
        """多项式滚动哈希"""
        hash_value = 0
        power = 1
        
        for char in string:
            hash_value = (hash_value + (ord(char) - ord('a') + 1) * power) % mod
            power = (power * base) % mod
        
        return hash_value

def hash_function_demo():
    """哈希函数演示"""
    
    print("🔢 哈希函数测试:")
    
    # 测试数值哈希
    test_keys = [123, 456, 789, 1011, 1213]
    table_size = 7
    
    print(f"\n数值哈希测试 (表大小: {table_size}):")
    print(f"{'键':<6} {'除法':<6} {'乘法':<6} {'通用':<6}")
    print("-" * 30)
    
    # 通用散列的参数
    p = 17  # 质数
    a = random.randint(1, p-1)
    b = random.randint(0, p-1)
    
    for key in test_keys:
        div_hash = HashFunction.division_method(key, table_size)
        mult_hash = HashFunction.multiplication_method(key, table_size)
        univ_hash = HashFunction.universal_hash(key, table_size, a, b, p)
        
        print(f"{key:<6} {div_hash:<6} {mult_hash:<6} {univ_hash:<6}")
    
    # 测试字符串哈希
    test_strings = ["hello", "world", "python", "hash", "table"]
    
    print(f"\n字符串哈希测试:")
    print(f"{'字符串':<8} {'DJB2':<12} {'SDBM':<12} {'FNV-1a':<12} {'多项式':<12}")
    print("-" * 60)
    
    for string in test_strings:
        djb2_hash = HashFunction.string_hash_djb2(string) % table_size
        sdbm_hash = HashFunction.string_hash_sdbm(string) % table_size
        fnv1a_hash = HashFunction.string_hash_fnv1a(string) % table_size
        poly_hash = HashFunction.polynomial_rolling_hash(string) % table_size
        
        print(f"{string:<8} {djb2_hash:<12} {sdbm_hash:<12} {fnv1a_hash:<12} {poly_hash:<12}")
    
    # 哈希函数质量测试
    print(f"\n哈希函数分布均匀性测试:")
    
    def test_hash_distribution(hash_func, test_data, table_size):
        """测试哈希函数的分布均匀性"""
        buckets = [0] * table_size
        
        for data in test_data:
            if isinstance(data, str):
                hash_val = hash_func(data) % table_size
            else:
                hash_val = hash_func(data, table_size)
            buckets[hash_val] += 1
        
        # 计算标准差（衡量均匀性）
        mean = len(test_data) / table_size
        variance = sum((count - mean) ** 2 for count in buckets) / table_size
        std_dev = variance ** 0.5
        
        return buckets, std_dev
    
    # 生成测试数据
    random.seed(42)
    test_integers = [random.randint(1, 10000) for _ in range(1000)]
    test_strings_large = [f"string_{i}" for i in range(1000)]
    
    # 测试除法散列
    buckets, std_dev = test_hash_distribution(HashFunction.division_method, test_integers, table_size)
    print(f"  除法散列 - 标准差: {std_dev:.3f}, 分布: {buckets}")
    
    # 测试字符串DJB2散列
    buckets, std_dev = test_hash_distribution(HashFunction.string_hash_djb2, test_strings_large, table_size)
    print(f"  DJB2散列 - 标准差: {std_dev:.3f}, 分布: {buckets}")

# 运行哈希函数演示
hash_function_demo()

# ============================================================================
# 3. 冲突解决方案
# ============================================================================
print("\n\n💥 3. 冲突解决方案")
print("-" * 50)

class HashTableChaining:
    """链地址法解决冲突的哈希表"""
    
    def __init__(self, initial_size: int = 16):
        self.size = initial_size
        self.count = 0
        self.buckets = [[] for _ in range(self.size)]
    
    def _hash(self, key) -> int:
        """计算哈希值"""
        if isinstance(key, str):
            return HashFunction.string_hash_djb2(key) % self.size
        else:
            return hash(key) % self.size
    
    def put(self, key, value):
        """插入键值对"""
        index = self._hash(key)
        bucket = self.buckets[index]
        
        # 检查键是否已存在
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # 更新值
                return
        
        # 添加新的键值对
        bucket.append((key, value))
        self.count += 1
        
        # 检查是否需要扩容
        if self.load_factor() > 0.75:
            self._resize()
    
    def get(self, key):
        """获取值"""
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for k, v in bucket:
            if k == key:
                return v
        
        raise KeyError(f"Key '{key}' not found")
    
    def delete(self, key):
        """删除键值对"""
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                return v
        
        raise KeyError(f"Key '{key}' not found")
    
    def contains(self, key) -> bool:
        """检查键是否存在"""
        try:
            self.get(key)
            return True
        except KeyError:
            return False
    
    def load_factor(self) -> float:
        """计算负载因子"""
        return self.count / self.size
    
    def _resize(self):
        """扩容哈希表"""
        old_buckets = self.buckets
        self.size *= 2
        self.count = 0
        self.buckets = [[] for _ in range(self.size)]
        
        # 重新插入所有元素
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)
    
    def statistics(self) -> dict:
        """获取统计信息"""
        bucket_lengths = [len(bucket) for bucket in self.buckets]
        max_chain_length = max(bucket_lengths)
        avg_chain_length = sum(bucket_lengths) / len(bucket_lengths)
        empty_buckets = bucket_lengths.count(0)
        
        return {
            'size': self.size,
            'count': self.count,
            'load_factor': self.load_factor(),
            'max_chain_length': max_chain_length,
            'avg_chain_length': avg_chain_length,
            'empty_buckets': empty_buckets,
            'bucket_distribution': bucket_lengths
        }
    
    def __str__(self):
        return f"HashTable(size={self.size}, count={self.count}, load_factor={self.load_factor():.3f})"

class HashTableOpenAddressing:
    """开放地址法解决冲突的哈希表"""
    
    def __init__(self, initial_size: int = 16):
        self.size = initial_size
        self.count = 0
        self.keys = [None] * self.size
        self.values = [None] * self.size
        self.deleted = [False] * self.size  # 标记删除的位置
    
    def _hash(self, key) -> int:
        """计算哈希值"""
        if isinstance(key, str):
            return HashFunction.string_hash_djb2(key) % self.size
        else:
            return hash(key) % self.size
    
    def _linear_probe(self, key) -> int:
        """线性探测"""
        index = self._hash(key)
        original_index = index
        
        while (self.keys[index] is not None and self.keys[index] != key and 
               not self.deleted[index]):
            index = (index + 1) % self.size
            if index == original_index:
                raise RuntimeError("Hash table is full")
        
        return index
    
    def _quadratic_probe(self, key) -> int:
        """二次探测"""
        index = self._hash(key)
        original_index = index
        i = 0
        
        while (self.keys[index] is not None and self.keys[index] != key and 
               not self.deleted[index]):
            i += 1
            index = (original_index + i * i) % self.size
            if i >= self.size:
                raise RuntimeError("Hash table is full")
        
        return index
    
    def _double_hash(self, key) -> int:
        """双重散列"""
        hash1 = self._hash(key)
        hash2 = 7 - (hash(key) % 7)  # 第二个哈希函数
        
        index = hash1
        i = 0
        
        while (self.keys[index] is not None and self.keys[index] != key and 
               not self.deleted[index]):
            i += 1
            index = (hash1 + i * hash2) % self.size
            if i >= self.size:
                raise RuntimeError("Hash table is full")
        
        return index
    
    def put(self, key, value, method='linear'):
        """插入键值对"""
        if self.load_factor() > 0.5:
            self._resize()
        
        if method == 'linear':
            index = self._linear_probe(key)
        elif method == 'quadratic':
            index = self._quadratic_probe(key)
        elif method == 'double':
            index = self._double_hash(key)
        else:
            raise ValueError("Unknown probing method")
        
        if self.keys[index] is None or self.deleted[index]:
            self.count += 1
        
        self.keys[index] = key
        self.values[index] = value
        self.deleted[index] = False
    
    def get(self, key, method='linear'):
        """获取值"""
        if method == 'linear':
            index = self._linear_probe(key)
        elif method == 'quadratic':
            index = self._quadratic_probe(key)
        elif method == 'double':
            index = self._double_hash(key)
        else:
            raise ValueError("Unknown probing method")
        
        if self.keys[index] == key and not self.deleted[index]:
            return self.values[index]
        
        raise KeyError(f"Key '{key}' not found")
    
    def delete(self, key, method='linear'):
        """删除键值对"""
        if method == 'linear':
            index = self._linear_probe(key)
        elif method == 'quadratic':
            index = self._quadratic_probe(key)
        elif method == 'double':
            index = self._double_hash(key)
        else:
            raise ValueError("Unknown probing method")
        
        if self.keys[index] == key and not self.deleted[index]:
            self.deleted[index] = True
            self.count -= 1
            return self.values[index]
        
        raise KeyError(f"Key '{key}' not found")
    
    def load_factor(self) -> float:
        """计算负载因子"""
        return self.count / self.size
    
    def _resize(self):
        """扩容哈希表"""
        old_keys = self.keys.copy()
        old_values = self.values.copy()
        old_deleted = self.deleted.copy()
        
        self.size *= 2
        self.count = 0
        self.keys = [None] * self.size
        self.values = [None] * self.size
        self.deleted = [False] * self.size
        
        # 重新插入所有未删除的元素
        for i, key in enumerate(old_keys):
            if key is not None and not old_deleted[i]:
                self.put(key, old_values[i])

def collision_resolution_demo():
    """冲突解决演示"""
    
    print("💥 冲突解决方案演示:")
    
    # 链地址法测试
    print("\n1. 链地址法 (Chaining):")
    
    hash_table_chain = HashTableChaining(7)  # 小尺寸容易产生冲突
    
    # 插入数据
    test_data = [("apple", 1), ("banana", 2), ("cherry", 3), ("date", 4), 
                 ("elderberry", 5), ("fig", 6), ("grape", 7)]
    
    for key, value in test_data:
        hash_table_chain.put(key, value)
        print(f"  插入 {key}: {value}")
    
    print(f"  统计信息: {hash_table_chain.statistics()}")
    
    # 查找测试
    print(f"  查找 'cherry': {hash_table_chain.get('cherry')}")
    print(f"  查找 'grape': {hash_table_chain.get('grape')}")
    
    # 开放地址法测试
    print("\n2. 开放地址法 (Open Addressing):")
    
    hash_table_open = HashTableOpenAddressing(7)
    
    for key, value in test_data[:5]:  # 插入少一些避免满表
        hash_table_open.put(key, value, method='linear')
        print(f"  线性探测插入 {key}: {value}")
    
    print(f"  负载因子: {hash_table_open.load_factor():.3f}")
    
    # 不同探测方法比较
    print("\n3. 探测方法比较:")
    
    def test_probing_method(method_name, method):
        """测试探测方法性能"""
        ht = HashTableOpenAddressing(11)
        collision_count = 0
        
        test_keys = [f"key_{i}" for i in range(8)]
        
        for key in test_keys:
            try:
                ht.put(key, key, method=method)
            except:
                collision_count += 1
        
        return ht.load_factor(), collision_count
    
    methods = [('线性探测', 'linear'), ('二次探测', 'quadratic'), ('双重散列', 'double')]
    
    for name, method in methods:
        load_factor, collisions = test_probing_method(name, method)
        print(f"  {name}: 负载因子 {load_factor:.3f}, 冲突数 {collisions}")

# 运行冲突解决演示
collision_resolution_demo()

# ============================================================================
# 4. 动态扩容和负载因子
# ============================================================================
print("\n\n📈 4. 动态扩容和负载因子")
print("-" * 50)

class ResizableHashTable:
    """支持动态扩容和缩容的哈希表"""
    
    def __init__(self, initial_size: int = 16):
        self.size = initial_size
        self.count = 0
        self.buckets = [[] for _ in range(self.size)]
        
        # 扩容和缩容阈值
        self.max_load_factor = 0.75
        self.min_load_factor = 0.25
        
        # 统计信息
        self.resize_count = 0
        self.collision_count = 0
    
    def _hash(self, key) -> int:
        """计算哈希值"""
        return HashFunction.string_hash_djb2(str(key)) % self.size
    
    def put(self, key, value):
        """插入键值对"""
        index = self._hash(key)
        bucket = self.buckets[index]
        
        # 检查是否产生冲突
        if bucket:
            self.collision_count += 1
        
        # 查找键是否已存在
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        # 添加新键值对
        bucket.append((key, value))
        self.count += 1
        
        # 检查是否需要扩容
        if self.load_factor() > self.max_load_factor:
            self._resize(self.size * 2)
    
    def get(self, key):
        """获取值"""
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for k, v in bucket:
            if k == key:
                return v
        
        raise KeyError(f"Key '{key}' not found")
    
    def delete(self, key):
        """删除键值对"""
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                
                # 检查是否需要缩容
                if (self.size > 16 and 
                    self.load_factor() < self.min_load_factor):
                    self._resize(self.size // 2)
                
                return v
        
        raise KeyError(f"Key '{key}' not found")
    
    def load_factor(self) -> float:
        """计算负载因子"""
        return self.count / self.size if self.size > 0 else 0
    
    def _resize(self, new_size: int):
        """调整哈希表大小"""
        old_buckets = self.buckets
        old_size = self.size
        
        self.size = new_size
        self.count = 0
        self.buckets = [[] for _ in range(self.size)]
        self.resize_count += 1
        
        print(f"    哈希表扩容: {old_size} -> {new_size}")
        
        # 重新插入所有元素
        for bucket in old_buckets:
            for key, value in bucket:
                index = self._hash(key)
                self.buckets[index].append((key, value))
                self.count += 1
    
    def statistics(self) -> dict:
        """获取详细统计信息"""
        bucket_lengths = [len(bucket) for bucket in self.buckets]
        
        return {
            'size': self.size,
            'count': self.count,
            'load_factor': self.load_factor(),
            'resize_count': self.resize_count,
            'collision_count': self.collision_count,
            'max_chain_length': max(bucket_lengths) if bucket_lengths else 0,
            'avg_chain_length': sum(bucket_lengths) / len(bucket_lengths) if bucket_lengths else 0,
            'empty_buckets': bucket_lengths.count(0),
            'utilization': (len(bucket_lengths) - bucket_lengths.count(0)) / len(bucket_lengths) * 100
        }

def dynamic_resizing_demo():
    """动态扩容演示"""
    
    print("📈 动态扩容和负载因子演示:")
    
    hash_table = ResizableHashTable(4)  # 从小尺寸开始
    
    print(f"\n初始状态: {hash_table.statistics()}")
    
    # 测试扩容
    print("\n插入元素触发扩容:")
    
    for i in range(15):
        key = f"item_{i}"
        hash_table.put(key, i)
        
        stats = hash_table.statistics()
        print(f"  插入 {key}: 大小={stats['size']}, 元素={stats['count']}, "
              f"负载因子={stats['load_factor']:.3f}")
        
        if i % 5 == 4:  # 每5次插入显示详细统计
            print(f"    详细统计: {stats}")
    
    print(f"\n最终统计: {hash_table.statistics()}")
    
    # 测试缩容
    print("\n删除元素触发缩容:")
    
    for i in range(10):
        key = f"item_{i}"
        try:
            hash_table.delete(key)
            stats = hash_table.statistics()
            print(f"  删除 {key}: 大小={stats['size']}, 元素={stats['count']}, "
                  f"负载因子={stats['load_factor']:.3f}")
        except KeyError:
            pass
    
    print(f"\n删除后统计: {hash_table.statistics()}")

# 运行动态扩容演示
dynamic_resizing_demo()

# ============================================================================
# 5. 哈希表变种实现
# ============================================================================
print("\n\n🎭 5. 哈希表变种实现")
print("-" * 50)

class RobinHoodHashTable:
    """Robin Hood哈希表 - 最小化最大探测距离"""
    
    def __init__(self, size: int = 16):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
        self.distances = [0] * size  # 探测距离
    
    def _hash(self, key) -> int:
        return HashFunction.string_hash_djb2(str(key)) % self.size
    
    def _desired_position(self, key) -> int:
        return self._hash(key)
    
    def _probe_distance(self, key, position) -> int:
        return (position - self._desired_position(key)) % self.size
    
    def put(self, key, value):
        """Robin Hood插入"""
        position = self._desired_position(key)
        distance = 0
        
        while True:
            # 如果位置为空，直接插入
            if self.keys[position] is None:
                self.keys[position] = key
                self.values[position] = value
                self.distances[position] = distance
                return
            
            # 如果键已存在，更新值
            if self.keys[position] == key:
                self.values[position] = value
                return
            
            # Robin Hood策略：如果当前元素的距离小于新元素的距离，交换
            if self.distances[position] < distance:
                # 交换元素
                self.keys[position], key = key, self.keys[position]
                self.values[position], value = value, self.values[position]
                self.distances[position], distance = distance, self.distances[position]
            
            position = (position + 1) % self.size
            distance += 1
    
    def get(self, key):
        """查找元素"""
        position = self._desired_position(key)
        distance = 0
        
        while self.keys[position] is not None:
            if self.keys[position] == key:
                return self.values[position]
            
            # 如果当前位置的距离小于查找距离，说明元素不存在
            if self.distances[position] < distance:
                break
            
            position = (position + 1) % self.size
            distance += 1
        
        raise KeyError(f"Key '{key}' not found")
    
    def statistics(self) -> dict:
        """获取统计信息"""
        occupied = sum(1 for k in self.keys if k is not None)
        if occupied == 0:
            return {'occupied': 0, 'max_distance': 0, 'avg_distance': 0}
        
        distances = [d for i, d in enumerate(self.distances) if self.keys[i] is not None]
        
        return {
            'occupied': occupied,
            'max_distance': max(distances),
            'avg_distance': sum(distances) / len(distances)
        }

class CuckooHashTable:
    """布谷鸟哈希表 - 保证O(1)查找时间"""
    
    def __init__(self, size: int = 16):
        self.size = size
        self.table1 = [None] * size
        self.table2 = [None] * size
        self.max_iterations = 10  # 最大迭代次数
    
    def _hash1(self, key) -> int:
        return HashFunction.string_hash_djb2(str(key)) % self.size
    
    def _hash2(self, key) -> int:
        return HashFunction.string_hash_sdbm(str(key)) % self.size
    
    def put(self, key, value):
        """布谷鸟插入"""
        item = (key, value)
        
        for iteration in range(self.max_iterations):
            # 尝试放入第一个表
            pos1 = self._hash1(key)
            if self.table1[pos1] is None:
                self.table1[pos1] = item
                return
            
            # 第一个表有冲突，踢出原有元素
            old_item = self.table1[pos1]
            self.table1[pos1] = item
            item = old_item
            key = item[0]
            
            # 尝试放入第二个表
            pos2 = self._hash2(key)
            if self.table2[pos2] is None:
                self.table2[pos2] = item
                return
            
            # 第二个表也有冲突，踢出原有元素
            old_item = self.table2[pos2]
            self.table2[pos2] = item
            item = old_item
            key = item[0]
        
        # 如果达到最大迭代次数，需要重新散列
        raise RuntimeError("Cuckoo hashing failed - need rehashing")
    
    def get(self, key):
        """O(1)查找"""
        pos1 = self._hash1(key)
        if self.table1[pos1] and self.table1[pos1][0] == key:
            return self.table1[pos1][1]
        
        pos2 = self._hash2(key)
        if self.table2[pos2] and self.table2[pos2][0] == key:
            return self.table2[pos2][1]
        
        raise KeyError(f"Key '{key}' not found")
    
    def delete(self, key):
        """删除元素"""
        pos1 = self._hash1(key)
        if self.table1[pos1] and self.table1[pos1][0] == key:
            value = self.table1[pos1][1]
            self.table1[pos1] = None
            return value
        
        pos2 = self._hash2(key)
        if self.table2[pos2] and self.table2[pos2][0] == key:
            value = self.table2[pos2][1]
            self.table2[pos2] = None
            return value
        
        raise KeyError(f"Key '{key}' not found")

class ConsistentHashRing:
    """一致性哈希环"""
    
    def __init__(self, replicas: int = 150):
        self.replicas = replicas
        self.ring = {}
        self.sorted_keys = []
    
    def _hash(self, key: str) -> int:
        """计算哈希值"""
        return int(hashlib.md5(key.encode()).hexdigest(), 16)
    
    def add_node(self, node: str):
        """添加节点"""
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            self.ring[key] = node
        self._update_sorted_keys()
    
    def remove_node(self, node: str):
        """删除节点"""
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            if key in self.ring:
                del self.ring[key]
        self._update_sorted_keys()
    
    def _update_sorted_keys(self):
        """更新排序的键列表"""
        self.sorted_keys = sorted(self.ring.keys())
    
    def get_node(self, key: str) -> str:
        """获取键对应的节点"""
        if not self.ring:
            return None
        
        hash_key = self._hash(key)
        
        # 找到第一个大于等于hash_key的节点
        for ring_key in self.sorted_keys:
            if ring_key >= hash_key:
                return self.ring[ring_key]
        
        # 如果没找到，返回第一个节点（环形）
        return self.ring[self.sorted_keys[0]]
    
    def get_nodes(self, key: str, count: int = 3) -> List[str]:
        """获取键对应的多个节点（用于复制）"""
        if not self.ring or count <= 0:
            return []
        
        hash_key = self._hash(key)
        nodes = []
        
        # 找到起始位置
        start_index = 0
        for i, ring_key in enumerate(self.sorted_keys):
            if ring_key >= hash_key:
                start_index = i
                break
        
        # 收集节点，避免重复
        seen_nodes = set()
        index = start_index
        
        while len(nodes) < count and len(seen_nodes) < len(set(self.ring.values())):
            node = self.ring[self.sorted_keys[index]]
            if node not in seen_nodes:
                nodes.append(node)
                seen_nodes.add(node)
            index = (index + 1) % len(self.sorted_keys)
        
        return nodes

def hash_variants_demo():
    """哈希表变种演示"""
    
    print("🎭 哈希表变种实现演示:")
    
    # Robin Hood哈希表测试
    print("\n1. Robin Hood哈希表:")
    
    rh_table = RobinHoodHashTable(8)
    test_keys = ["apple", "banana", "cherry", "date", "elderberry"]
    
    for key in test_keys:
        rh_table.put(key, len(key))
        print(f"  插入 '{key}': {rh_table.statistics()}")
    
    # 布谷鸟哈希表测试
    print("\n2. 布谷鸟哈希表:")
    
    cuckoo_table = CuckooHashTable(8)
    
    for key in test_keys[:4]:  # 插入少一些避免循环
        try:
            cuckoo_table.put(key, len(key))
            print(f"  插入 '{key}' 成功")
        except RuntimeError as e:
            print(f"  插入 '{key}' 失败: {e}")
    
    # 测试O(1)查找
    try:
        result = cuckoo_table.get("apple")
        print(f"  查找 'apple': {result}")
    except KeyError:
        print(f"  查找 'apple': 未找到")
    
    # 一致性哈希环测试
    print("\n3. 一致性哈希环:")
    
    hash_ring = ConsistentHashRing(replicas=100)
    
    # 添加节点
    nodes = ["server1", "server2", "server3", "server4"]
    for node in nodes:
        hash_ring.add_node(node)
        print(f"  添加节点: {node}")
    
    # 测试键分布
    test_keys = [f"user_{i}" for i in range(20)]
    distribution = {}
    
    for key in test_keys:
        node = hash_ring.get_node(key)
        distribution[node] = distribution.get(node, 0) + 1
    
    print(f"  键分布: {distribution}")
    
    # 删除一个节点，观察重新分布
    hash_ring.remove_node("server2")
    print(f"  删除 server2 后:")
    
    new_distribution = {}
    for key in test_keys:
        node = hash_ring.get_node(key)
        new_distribution[node] = new_distribution.get(node, 0) + 1
    
    print(f"  新分布: {new_distribution}")

# 运行哈希表变种演示
hash_variants_demo()

# ============================================================================
# 6. 哈希表应用实例
# ============================================================================
print("\n\n🎯 6. 哈希表应用实例")
print("-" * 50)

class LRUCache:
    """LRU缓存实现"""
    
    class Node:
        def __init__(self, key=None, value=None):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # 哈希表存储键到节点的映射
        
        # 创建虚拟头尾节点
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
        """移除尾部节点"""
        last_node = self.tail.prev
        self._remove_node(last_node)
        return last_node
    
    def get(self, key: int) -> int:
        """获取值"""
        node = self.cache.get(key)
        
        if node:
            # 移动到头部
            self._move_to_head(node)
            return node.value
        
        return -1
    
    def put(self, key: int, value: int):
        """设置值"""
        node = self.cache.get(key)
        
        if node:
            # 更新值并移动到头部
            node.value = value
            self._move_to_head(node)
        else:
            new_node = self.Node(key, value)
            
            if len(self.cache) >= self.capacity:
                # 移除尾部节点
                tail = self._pop_tail()
                del self.cache[tail.key]
            
            self.cache[key] = new_node
            self._add_node(new_node)
    
    def current_state(self) -> List[Tuple[int, int]]:
        """获取当前状态（用于测试）"""
        result = []
        current = self.head.next
        while current != self.tail:
            result.append((current.key, current.value))
            current = current.next
        return result

class BloomFilter:
    """布隆过滤器实现"""
    
    def __init__(self, capacity: int, error_rate: float = 0.1):
        self.capacity = capacity
        self.error_rate = error_rate
        
        # 计算所需的位数组大小和哈希函数数量
        import math
        self.size = int(-capacity * math.log(error_rate) / (math.log(2) ** 2))
        self.hash_count = int(self.size * math.log(2) / capacity)
        
        self.bit_array = [0] * self.size
        self.item_count = 0
    
    def _hash(self, item: str, seed: int) -> int:
        """生成多个哈希值"""
        hash_value = 0
        for char in item:
            hash_value = hash_value * seed + ord(char)
        return hash_value % self.size
    
    def add(self, item: str):
        """添加元素"""
        for i in range(self.hash_count):
            index = self._hash(item, i + 1)
            self.bit_array[index] = 1
        self.item_count += 1
    
    def contains(self, item: str) -> bool:
        """检查元素是否可能存在"""
        for i in range(self.hash_count):
            index = self._hash(item, i + 1)
            if self.bit_array[index] == 0:
                return False
        return True
    
    def false_positive_probability(self) -> float:
        """计算当前假阳性概率"""
        import math
        return (1 - math.exp(-self.hash_count * self.item_count / self.size)) ** self.hash_count

class CountingBloomFilter(BloomFilter):
    """计数布隆过滤器 - 支持删除操作"""
    
    def __init__(self, capacity: int, error_rate: float = 0.1):
        super().__init__(capacity, error_rate)
        self.counters = [0] * self.size  # 使用计数器替代位数组
    
    def add(self, item: str):
        """添加元素"""
        for i in range(self.hash_count):
            index = self._hash(item, i + 1)
            self.counters[index] += 1
        self.item_count += 1
    
    def remove(self, item: str):
        """删除元素"""
        if not self.contains(item):
            return False
        
        for i in range(self.hash_count):
            index = self._hash(item, i + 1)
            if self.counters[index] > 0:
                self.counters[index] -= 1
        
        self.item_count -= 1
        return True
    
    def contains(self, item: str) -> bool:
        """检查元素是否可能存在"""
        for i in range(self.hash_count):
            index = self._hash(item, i + 1)
            if self.counters[index] == 0:
                return False
        return True

def hash_applications_demo():
    """哈希表应用实例演示"""
    
    print("🎯 哈希表应用实例演示:")
    
    # LRU缓存测试
    print("\n1. LRU缓存:")
    
    lru = LRUCache(3)
    
    operations = [
        ("put", 1, 10),
        ("put", 2, 20),
        ("put", 3, 30),
        ("get", 2, None),
        ("put", 4, 40),  # 应该淘汰键1
        ("get", 1, None),
        ("get", 3, None),
        ("get", 4, None)
    ]
    
    for op in operations:
        if op[0] == "put":
            lru.put(op[1], op[2])
            print(f"  put({op[1]}, {op[2]}) -> {lru.current_state()}")
        else:
            result = lru.get(op[1])
            print(f"  get({op[1]}) -> {result}, 状态: {lru.current_state()}")
    
    # 布隆过滤器测试
    print("\n2. 布隆过滤器:")
    
    bf = BloomFilter(1000, 0.01)
    
    # 添加元素
    test_items = ["apple", "banana", "cherry", "date", "elderberry"]
    for item in test_items:
        bf.add(item)
        print(f"  添加 '{item}', 假阳性概率: {bf.false_positive_probability():.6f}")
    
    # 测试查询
    query_items = ["apple", "grape", "banana", "kiwi", "cherry", "mango"]
    print(f"  查询结果:")
    
    for item in query_items:
        result = bf.contains(item)
        status = "可能存在" if result else "绝对不存在"
        actual = "存在" if item in test_items else "不存在"
        print(f"    '{item}': {status} (实际: {actual})")
    
    # 计数布隆过滤器测试
    print("\n3. 计数布隆过滤器:")
    
    cbf = CountingBloomFilter(1000, 0.01)
    
    # 添加元素
    for item in test_items:
        cbf.add(item)
        print(f"  添加 '{item}'")
    
    # 删除元素
    print(f"  删除 'banana': {cbf.remove('banana')}")
    print(f"  删除 'grape': {cbf.remove('grape')}")
    
    # 再次查询
    print(f"  删除后查询:")
    for item in ["apple", "banana", "cherry"]:
        result = cbf.contains(item)
        print(f"    '{item}': {'可能存在' if result else '绝对不存在'}")

# 运行应用实例演示
hash_applications_demo()

# ============================================================================
# 7. 哈希表性能分析
# ============================================================================
print("\n\n📊 7. 哈希表性能分析")
print("-" * 50)

def performance_analysis():
    """哈希表性能分析"""
    
    print("📊 哈希表性能分析:")
    
    def benchmark_hash_table_operations(size: int = 10000):
        """基准测试哈希表操作"""
        
        # 准备测试数据
        test_keys = [f"key_{i}" for i in range(size)]
        test_values = list(range(size))
        
        results = {}
        
        # 测试不同的哈希表实现
        implementations = [
            ("Python dict", dict),
            ("链地址法", lambda: HashTableChaining()),
            ("开放地址法", lambda: HashTableOpenAddressing())
        ]
        
        for name, constructor in implementations:
            print(f"\n  测试 {name}:")
            
            hash_table = constructor()
            
            # 插入操作基准测试
            start_time = time.time()
            for i in range(size):
                if isinstance(hash_table, dict):
                    hash_table[test_keys[i]] = test_values[i]
                else:
                    hash_table.put(test_keys[i], test_values[i])
            insert_time = time.time() - start_time
            
            # 查找操作基准测试
            start_time = time.time()
            for i in range(0, size, 10):  # 每10个查找一次
                if isinstance(hash_table, dict):
                    _ = hash_table[test_keys[i]]
                else:
                    _ = hash_table.get(test_keys[i])
            lookup_time = time.time() - start_time
            
            # 删除操作基准测试
            start_time = time.time()
            for i in range(0, min(100, size), 10):  # 删除一小部分
                if isinstance(hash_table, dict):
                    del hash_table[test_keys[i]]
                else:
                    try:
                        hash_table.delete(test_keys[i])
                    except:
                        pass
            delete_time = time.time() - start_time
            
            results[name] = {
                'insert_time': insert_time,
                'lookup_time': lookup_time,
                'delete_time': delete_time
            }
            
            print(f"    插入 {size} 个元素: {insert_time:.4f}s")
            print(f"    查找 {size//10} 个元素: {lookup_time:.4f}s")
            print(f"    删除 {min(10, size//10)} 个元素: {delete_time:.4f}s")
        
        return results
    
    def analyze_load_factor_impact():
        """分析负载因子对性能的影响"""
        print(f"\n  负载因子对性能的影响:")
        
        sizes = [16, 32, 64, 128]
        load_factors = [0.25, 0.5, 0.75, 1.0]
        
        print(f"    {'大小':<6} {'负载因子':<8} {'平均链长':<8} {'最大链长':<8} {'冲突率':<8}")
        print("    " + "-" * 50)
        
        for size in sizes:
            for lf in load_factors:
                ht = HashTableChaining(size)
                num_items = int(size * lf)
                
                collision_count = 0
                for i in range(num_items):
                    key = f"item_{i}"
                    index = ht._hash(key)
                    if len(ht.buckets[index]) > 0:
                        collision_count += 1
                    ht.put(key, i)
                
                stats = ht.statistics()
                collision_rate = collision_count / num_items if num_items > 0 else 0
                
                print(f"    {size:<6} {lf:<8.2f} {stats['avg_chain_length']:<8.2f} "
                      f"{stats['max_chain_length']:<8} {collision_rate:<8.3f}")
    
    def hash_function_quality_test():
        """测试哈希函数质量"""
        print(f"\n  哈希函数质量测试:")
        
        test_strings = [f"string_{i}" for i in range(1000)]
        table_size = 100
        
        hash_functions = [
            ("DJB2", HashFunction.string_hash_djb2),
            ("SDBM", HashFunction.string_hash_sdbm),
            ("FNV-1a", HashFunction.string_hash_fnv1a)
        ]
        
        print(f"    {'函数':<8} {'标准差':<8} {'最大链长':<8} {'空桶数':<8}")
        print("    " + "-" * 40)
        
        for name, hash_func in hash_functions:
            buckets = [0] * table_size
            
            for string in test_strings:
                index = hash_func(string) % table_size
                buckets[index] += 1
            
            # 计算统计信息
            mean = len(test_strings) / table_size
            variance = sum((count - mean) ** 2 for count in buckets) / table_size
            std_dev = variance ** 0.5
            max_chain = max(buckets)
            empty_buckets = buckets.count(0)
            
            print(f"    {name:<8} {std_dev:<8.3f} {max_chain:<8} {empty_buckets:<8}")
    
    # 运行性能分析
    benchmark_hash_table_operations(1000)
    analyze_load_factor_impact()
    hash_function_quality_test()

# 运行性能分析
performance_analysis()

# ============================================================================
# 8. 哈希表总结
# ============================================================================
print("\n\n🎓 8. 哈希表知识总结")
print("-" * 50)

def hash_table_summary():
    """哈希表知识总结"""
    
    print("🏆 哈希表知识体系:")
    
    knowledge_categories = {
        "核心概念": [
            "哈希函数设计原理",
            "冲突解决策略",
            "负载因子控制",
            "动态扩容机制"
        ],
        "冲突解决": [
            "链地址法 (Chaining)",
            "开放地址法 (Open Addressing)",
            "Robin Hood散列",
            "布谷鸟散列"
        ],
        "哈希函数": [
            "除法散列法",
            "乘法散列法",
            "通用散列法",
            "字符串散列算法"
        ],
        "高级应用": [
            "一致性哈希",
            "布隆过滤器",
            "LRU缓存",
            "分布式哈希表"
        ]
    }
    
    for category, items in knowledge_categories.items():
        print(f"\n{category}:")
        for item in items:
            print(f"  • {item}")
    
    print("\n💡 设计原则:")
    
    design_principles = [
        "🎯 选择合适的哈希函数，确保均匀分布",
        "⚖️ 控制负载因子，平衡空间和时间效率",
        "🔄 实现动态扩容，适应数据量变化",
        "🛡️ 选择合适的冲突解决策略",
        "📊 监控性能指标，及时优化",
        "🎛️ 根据应用场景调整参数"
    ]
    
    for principle in design_principles:
        print(f"  {principle}")
    
    print("\n⚡ 性能特征:")
    
    performance_table = [
        ("操作", "平均情况", "最坏情况", "空间复杂度"),
        ("查找", "O(1)", "O(n)", "O(n)"),
        ("插入", "O(1)", "O(n)", "O(n)"),
        ("删除", "O(1)", "O(n)", "O(n)"),
        ("扩容", "O(n)", "O(n)", "O(n)")
    ]
    
    for i, row in enumerate(performance_table):
        if i == 0:
            print(f"  {row[0]:<6} {row[1]:<10} {row[2]:<10} {row[3]:<12}")
            print("  " + "-" * 45)
        else:
            print(f"  {row[0]:<6} {row[1]:<10} {row[2]:<10} {row[3]:<12}")
    
    print("\n🎯 应用选择指南:")
    
    application_guide = {
        "高性能缓存": "使用Robin Hood或布谷鸟散列",
        "分布式系统": "使用一致性哈希",
        "内存受限": "使用布隆过滤器",
        "通用字典": "使用链地址法",
        "实时系统": "使用布谷鸟散列保证O(1)"
    }
    
    for use_case, recommendation in application_guide.items():
        print(f"  • {use_case}: {recommendation}")
    
    print("\n⚠️ 常见陷阱:")
    
    common_pitfalls = [
        "哈希函数设计不当导致聚集",
        "负载因子过高影响性能",
        "删除操作后未考虑墓碑标记",
        "扩容时机选择不当",
        "未考虑哈希冲突攻击",
        "字符串哈希未处理Unicode"
    ]
    
    for pitfall in common_pitfalls:
        print(f"  ⚠️ {pitfall}")

# 运行总结
hash_table_summary()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 哈希表与散列数据结构教程完成！")
    print("="*70)
    
    print("\n📊 知识点覆盖:")
    coverage = [
        "✅ 哈希表基础概念和原理",
        "✅ 多种哈希函数设计方法",
        "✅ 冲突解决方案的实现和比较",
        "✅ 动态扩容和负载因子控制",
        "✅ 高级哈希表变种(Robin Hood、布谷鸟)",
        "✅ 一致性哈希和布隆过滤器",
        "✅ LRU缓存等实际应用",
        "✅ 性能分析和优化指南"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print(f"\n🎯 学习建议:")
    learning_tips = [
        "理解哈希函数的设计原理和质量评估",
        "掌握不同冲突解决方案的优缺点",
        "学会根据应用场景选择合适的实现",
        "注重负载因子对性能的影响",
        "实践常见的哈希表应用模式",
        "关注分布式环境下的哈希技术"
    ]
    
    for tip in learning_tips:
        print(f"  📚 {tip}")
    
    print("\n💪 哈希让查找飞起来！")
