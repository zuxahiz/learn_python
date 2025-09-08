#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python内置数据结构面试题

本文件包含Python内置数据结构相关的面试题，包括：
列表、元组、字典、集合的高级用法、性能特性、内部实现等
"""

import sys
import time
import collections
from collections import defaultdict, Counter, deque, OrderedDict, ChainMap
from typing import List, Dict, Set, Tuple, Any
import bisect
import heapq
import array

print("="*70)
print("Python内置数据结构面试题")
print("="*70)

# ============================================================================
# 1. 列表（List）深入
# ============================================================================
print("\n📋 1. 列表（List）深入")
print("-" * 50)

def list_advanced():
    """列表高级面试题"""
    
    print("Q1: 列表的内存分配和扩容机制")
    
    def demonstrate_list_growth():
        """演示列表的扩容机制"""
        lst = []
        previous_size = 0
        
        print("    列表扩容观察:")
        for i in range(20):
            lst.append(i)
            current_size = sys.getsizeof(lst)
            
            if current_size != previous_size:
                capacity = (current_size - sys.getsizeof([])) // sys.getsizeof(0) if i > 0 else 0
                print(f"      长度 {len(lst)}: 内存 {current_size} bytes, 估算容量 ~{capacity}")
                previous_size = current_size
        
        # 演示预分配的好处
        print("    预分配vs逐步添加:")
        
        # 逐步添加
        start_time = time.perf_counter()
        list1 = []
        for i in range(10000):
            list1.append(i)
        time1 = time.perf_counter() - start_time
        
        # 预分配
        start_time = time.perf_counter()
        list2 = [None] * 10000
        for i in range(10000):
            list2[i] = i
        time2 = time.perf_counter() - start_time
        
        print(f"      逐步添加: {time1:.6f}秒")
        print(f"      预分配: {time2:.6f}秒")
        print(f"      性能提升: {time1/time2:.2f}x")
    
    demonstrate_list_growth()
    
    print("\nQ2: 列表推导式vs传统循环")
    
    def compare_list_creation():
        """比较不同列表创建方式"""
        n = 100000
        
        # 传统for循环
        start_time = time.perf_counter()
        result1 = []
        for i in range(n):
            if i % 2 == 0:
                result1.append(i * 2)
        time1 = time.perf_counter() - start_time
        
        # 列表推导式
        start_time = time.perf_counter()
        result2 = [i * 2 for i in range(n) if i % 2 == 0]
        time2 = time.perf_counter() - start_time
        
        # map + filter
        start_time = time.perf_counter()
        result3 = list(map(lambda x: x * 2, filter(lambda x: x % 2 == 0, range(n))))
        time3 = time.perf_counter() - start_time
        
        print("    列表创建性能比较:")
        print(f"      传统循环: {time1:.6f}秒")
        print(f"      列表推导式: {time2:.6f}秒")
        print(f"      map+filter: {time3:.6f}秒")
        print(f"      结果一致: {result1 == result2 == result3}")
        print(f"      推导式vs循环: {time1/time2:.2f}x faster")
    
    compare_list_creation()
    
    print("\nQ3: 列表的切片操作优化")
    
    def slice_operations():
        """列表切片操作"""
        data = list(range(1000000))
        
        print("    列表切片操作:")
        
        # 基本切片
        start_time = time.perf_counter()
        subset1 = data[100000:200000]
        time1 = time.perf_counter() - start_time
        
        # 步长切片
        start_time = time.perf_counter()
        subset2 = data[::2]  # 每隔一个元素
        time2 = time.perf_counter() - start_time
        
        # 负索引切片
        start_time = time.perf_counter()
        subset3 = data[-100000:-50000]
        time3 = time.perf_counter() - start_time
        
        print(f"      基本切片[100000:200000]: {time1:.6f}秒, 长度: {len(subset1)}")
        print(f"      步长切片[::2]: {time2:.6f}秒, 长度: {len(subset2)}")
        print(f"      负索引切片[-100000:-50000]: {time3:.6f}秒, 长度: {len(subset3)}")
        
        # 切片赋值
        test_list = [1, 2, 3, 4, 5]
        print(f"      原列表: {test_list}")
        
        test_list[1:3] = [10, 20, 30]  # 替换并插入
        print(f"      切片赋值后: {test_list}")
        
        test_list[::2] = [100, 200, 300]  # 步长赋值
        print(f"      步长赋值后: {test_list}")
    
    slice_operations()
    
    print("\nQ4: 列表排序的稳定性和自定义")
    
    def sorting_advanced():
        """高级排序技巧"""
        
        # 稳定性演示
        students = [
            ('Alice', 85, 'A'),
            ('Bob', 90, 'B'), 
            ('Charlie', 85, 'A'),
            ('David', 90, 'B'),
            ('Eve', 85, 'C')
        ]
        
        print("    排序稳定性演示:")
        print(f"      原始数据: {students}")
        
        # 按分数排序（稳定排序）
        sorted_by_score = sorted(students, key=lambda x: x[1])
        print(f"      按分数排序: {sorted_by_score}")
        
        # 多键排序
        sorted_multi = sorted(students, key=lambda x: (x[1], x[2]))
        print(f"      按分数和班级排序: {sorted_multi}")
        
        # 自定义排序规则
        class Student:
            def __init__(self, name, score, grade):
                self.name = name
                self.score = score
                self.grade = grade
            
            def __lt__(self, other):
                # 先按分数降序，再按姓名升序
                if self.score != other.score:
                    return self.score > other.score
                return self.name < other.name
            
            def __repr__(self):
                return f"Student({self.name}, {self.score}, {self.grade})"
        
        student_objects = [Student(name, score, grade) for name, score, grade in students]
        sorted_objects = sorted(student_objects)
        print(f"      自定义排序: {sorted_objects}")
        
        # 就地排序vs新建排序
        test_list = [3, 1, 4, 1, 5, 9, 2, 6]
        original_id = id(test_list)
        
        # sorted()返回新列表
        new_sorted = sorted(test_list)
        print(f"      sorted()返回新列表: {id(new_sorted) != original_id}")
        
        # sort()就地修改
        test_list.sort()
        print(f"      sort()就地修改: {id(test_list) == original_id}")
        print(f"      结果: {test_list}")
    
    sorting_advanced()

# 运行列表高级概念
list_advanced()

# ============================================================================
# 2. 字典（Dict）深入
# ============================================================================
print("\n\n📖 2. 字典（Dict）深入")
print("-" * 50)

def dict_advanced():
    """字典高级面试题"""
    
    print("Q5: 字典的内部实现和哈希冲突")
    
    def dict_internals():
        """字典内部机制演示"""
        
        # 哈希函数一致性
        key1 = "hello"
        key2 = "hello"
        print(f"    字符串哈希一致性:")
        print(f"      hash('{key1}') = {hash(key1)}")
        print(f"      hash('{key2}') = {hash(key2)}")
        print(f"      哈希相等: {hash(key1) == hash(key2)}")
        
        # 不可变对象作为键
        valid_keys = {
            "string": "string_value",
            42: "int_value", 
            (1, 2): "tuple_value",
            frozenset([1, 2, 3]): "frozenset_value"
        }
        print(f"      有效键类型: {list(valid_keys.keys())}")
        
        # 字典的内存使用
        small_dict = {i: i for i in range(10)}
        large_dict = {i: i for i in range(10000)}
        
        print(f"      小字典(10项)内存: {sys.getsizeof(small_dict)} bytes")
        print(f"      大字典(10000项)内存: {sys.getsizeof(large_dict)} bytes")
        
        # 字典推导式性能
        n = 100000
        
        start_time = time.perf_counter()
        dict1 = {}
        for i in range(n):
            dict1[i] = i * 2
        time1 = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        dict2 = {i: i * 2 for i in range(n)}
        time2 = time.perf_counter() - start_time
        
        print(f"      传统循环创建字典: {time1:.6f}秒")
        print(f"      字典推导式: {time2:.6f}秒")
        print(f"      性能提升: {time1/time2:.2f}x")
    
    dict_internals()
    
    print("\nQ6: 字典的高级操作")
    
    def dict_operations():
        """字典高级操作"""
        
        # 字典合并的不同方式
        dict1 = {'a': 1, 'b': 2}
        dict2 = {'b': 3, 'c': 4}
        dict3 = {'c': 5, 'd': 6}
        
        print("    字典合并方式:")
        print(f"      dict1: {dict1}")
        print(f"      dict2: {dict2}")
        print(f"      dict3: {dict3}")
        
        # 方式1: update()
        merged1 = dict1.copy()
        merged1.update(dict2)
        print(f"      update()合并: {merged1}")
        
        # 方式2: **解包
        merged2 = {**dict1, **dict2, **dict3}
        print(f"      **解包合并: {merged2}")
        
        # 方式3: 字典推导式合并
        all_dicts = [dict1, dict2, dict3]
        merged3 = {k: v for d in all_dicts for k, v in d.items()}
        print(f"      推导式合并: {merged3}")
        
        # 方式4: ChainMap (不创建新字典)
        from collections import ChainMap
        chained = ChainMap(dict3, dict2, dict1)  # 优先级从左到右
        print(f"      ChainMap: {dict(chained)}")
        
        # 字典的视图对象
        print("    字典视图对象:")
        sample_dict = {'x': 1, 'y': 2, 'z': 3}
        
        keys_view = sample_dict.keys()
        values_view = sample_dict.values()
        items_view = sample_dict.items()
        
        print(f"      原字典: {sample_dict}")
        print(f"      keys(): {list(keys_view)}")
        print(f"      values(): {list(values_view)}")
        print(f"      items(): {list(items_view)}")
        
        # 修改字典后视图自动更新
        sample_dict['w'] = 4
        print(f"      添加元素后keys(): {list(keys_view)}")
        
        # 视图对象支持集合操作
        dict_a = {'a': 1, 'b': 2, 'c': 3}
        dict_b = {'b': 2, 'c': 4, 'd': 5}
        
        keys_intersection = dict_a.keys() & dict_b.keys()
        keys_union = dict_a.keys() | dict_b.keys()
        keys_difference = dict_a.keys() - dict_b.keys()
        
        print(f"      字典A键: {set(dict_a.keys())}")
        print(f"      字典B键: {set(dict_b.keys())}")
        print(f"      键交集: {keys_intersection}")
        print(f"      键并集: {keys_union}")
        print(f"      键差集: {keys_difference}")
    
    dict_operations()
    
    print("\nQ7: 特殊字典类型")
    
    def special_dicts():
        """特殊字典类型"""
        
        # defaultdict
        print("    defaultdict用法:")
        
        # 普通字典处理缺失键
        normal_dict = {}
        try:
            value = normal_dict['missing_key']
        except KeyError:
            print("      普通字典访问不存在的键会抛出KeyError")
        
        # defaultdict自动创建默认值
        dd_list = defaultdict(list)
        dd_int = defaultdict(int)
        dd_set = defaultdict(set)
        
        dd_list['fruits'].append('apple')
        dd_list['fruits'].append('banana')
        dd_int['count'] += 1
        dd_set['tags'].add('python')
        dd_set['tags'].add('programming')
        
        print(f"      defaultdict(list): {dict(dd_list)}")
        print(f"      defaultdict(int): {dict(dd_int)}")
        print(f"      defaultdict(set): {dict(dd_set)}")
        
        # Counter
        print("    Counter用法:")
        
        text = "hello world hello python world"
        word_count = Counter(text.split())
        char_count = Counter(text.replace(' ', ''))
        
        print(f"      单词计数: {word_count}")
        print(f"      字符计数: {char_count}")
        print(f"      最常见的3个字符: {char_count.most_common(3)}")
        
        # Counter运算
        counter1 = Counter(['a', 'b', 'c', 'a'])
        counter2 = Counter(['a', 'b', 'b', 'd'])
        
        print(f"      Counter1: {counter1}")
        print(f"      Counter2: {counter2}")
        print(f"      相加: {counter1 + counter2}")
        print(f"      相减: {counter1 - counter2}")
        print(f"      交集: {counter1 & counter2}")
        print(f"      并集: {counter1 | counter2}")
        
        # OrderedDict (Python 3.7+普通dict也保序，但OrderedDict有额外方法)
        print("    OrderedDict用法:")
        
        od = OrderedDict()
        od['first'] = 1
        od['second'] = 2
        od['third'] = 3
        
        print(f"      有序字典: {od}")
        
        # move_to_end方法
        od.move_to_end('first')
        print(f"      移动'first'到末尾: {od}")
        
        od.move_to_end('second', last=False)
        print(f"      移动'second'到开头: {od}")
        
        # popitem支持LIFO和FIFO
        last_item = od.popitem()  # LIFO
        first_item = od.popitem(last=False)  # FIFO
        print(f"      LIFO弹出: {last_item}")
        print(f"      FIFO弹出: {first_item}")
        print(f"      剩余: {od}")
    
    special_dicts()

# 运行字典高级概念
dict_advanced()

# ============================================================================
# 3. 集合（Set）深入
# ============================================================================
print("\n\n🔗 3. 集合（Set）深入")
print("-" * 50)

def set_advanced():
    """集合高级面试题"""
    
    print("Q8: 集合操作和性能优势")
    
    def set_operations():
        """集合操作演示"""
        
        # 集合创建
        set1 = {1, 2, 3, 4, 5}
        set2 = set([3, 4, 5, 6, 7])
        set3 = {4, 5, 6, 7, 8}
        
        print("    集合基本操作:")
        print(f"      set1: {set1}")
        print(f"      set2: {set2}")
        print(f"      set3: {set3}")
        
        # 基本集合运算
        print(f"      并集 (|): {set1 | set2}")
        print(f"      交集 (&): {set1 & set2}")
        print(f"      差集 (-): {set1 - set2}")
        print(f"      对称差集 (^): {set1 ^ set2}")
        
        # 方法形式的集合运算
        print(f"      union(): {set1.union(set2, set3)}")
        print(f"      intersection(): {set1.intersection(set2, set3)}")
        print(f"      difference(): {set1.difference(set2)}")
        print(f"      symmetric_difference(): {set1.symmetric_difference(set2)}")
        
        # 关系判断
        subset = {2, 3}
        superset = {1, 2, 3, 4, 5, 6}
        
        print(f"      {subset} 是 {set1} 的子集: {subset.issubset(set1)}")
        print(f"      {superset} 是 {set1} 的父集: {superset.issuperset(set1)}")
        print(f"      {set1} 和 {set2} 不相交: {set1.isdisjoint(set2)}")
        
        # 性能比较：集合vs列表查找
        large_list = list(range(10000))
        large_set = set(large_list)
        search_items = [100, 5000, 9999, 15000]  # 最后一个不存在
        
        print("    查找性能比较:")
        
        start_time = time.perf_counter()
        list_results = [item in large_list for item in search_items]
        list_time = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        set_results = [item in large_set for item in search_items]
        set_time = time.perf_counter() - start_time
        
        print(f"      列表查找: {list_time:.6f}秒")
        print(f"      集合查找: {set_time:.6f}秒")
        print(f"      性能提升: {list_time/set_time:.0f}x")
        print(f"      结果一致: {list_results == set_results}")
    
    set_operations()
    
    print("\nQ9: 冻结集合和集合推导式")
    
    def frozenset_comprehension():
        """frozenset和集合推导式"""
        
        # frozenset的不可变性
        print("    frozenset特性:")
        
        mutable_set = {1, 2, 3}
        immutable_set = frozenset([1, 2, 3])
        
        print(f"      可变集合: {mutable_set}")
        print(f"      不可变集合: {immutable_set}")
        
        # frozenset可以作为字典键
        nested_dict = {
            frozenset([1, 2]): "group1",
            frozenset([3, 4]): "group2"
        }
        print(f"      frozenset作为字典键: {nested_dict}")
        
        # frozenset可以是集合的元素
        set_of_sets = {
            frozenset([1, 2]),
            frozenset([3, 4]),
            frozenset([1, 2])  # 重复会被去除
        }
        print(f"      frozenset作为集合元素: {set_of_sets}")
        
        # 集合推导式
        print("    集合推导式:")
        
        numbers = range(20)
        
        # 基本集合推导式
        even_squares = {x**2 for x in numbers if x % 2 == 0}
        print(f"      偶数的平方: {even_squares}")
        
        # 嵌套推导式
        words = ['hello', 'world', 'python', 'programming']
        unique_chars = {char for word in words for char in word}
        print(f"      所有单词的唯一字符: {sorted(unique_chars)}")
        
        # 条件推导式
        text = "Hello World Python Programming"
        vowels = {char.lower() for char in text if char.lower() in 'aeiou'}
        consonants = {char.lower() for char in text 
                     if char.isalpha() and char.lower() not in 'aeiou'}
        
        print(f"      元音字母: {vowels}")
        print(f"      辅音字母: {consonants}")
        
        # 性能：集合推导式vs循环
        n = 100000
        
        start_time = time.perf_counter()
        result1 = set()
        for i in range(n):
            if i % 3 == 0:
                result1.add(i)
        time1 = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        result2 = {i for i in range(n) if i % 3 == 0}
        time2 = time.perf_counter() - start_time
        
        print(f"      传统循环: {time1:.6f}秒")
        print(f"      集合推导式: {time2:.6f}秒")
        print(f"      结果一致: {result1 == result2}")
        print(f"      性能提升: {time1/time2:.2f}x")
    
    frozenset_comprehension()

# 运行集合高级概念
set_advanced()

# ============================================================================
# 4. 元组（Tuple）和命名元组
# ============================================================================
print("\n\n📦 4. 元组（Tuple）和命名元组")
print("-" * 50)

def tuple_advanced():
    """元组高级面试题"""
    
    print("Q10: 元组的不可变性和性能优势")
    
    def tuple_characteristics():
        """元组特性演示"""
        
        # 元组的不可变性
        print("    元组不可变性:")
        
        simple_tuple = (1, 2, 3)
        nested_tuple = ([1, 2], [3, 4])
        
        print(f"      简单元组: {simple_tuple}")
        print(f"      嵌套元组: {nested_tuple}")
        
        # 元组本身不可变，但内容可能可变
        try:
            nested_tuple[0].append(99)
            print(f"      修改嵌套列表后: {nested_tuple}")
        except Exception as e:
            print(f"      修改失败: {e}")
        
        # 元组vs列表性能
        n = 1000000
        
        # 创建性能
        start_time = time.perf_counter()
        tuple_data = tuple(range(n))
        tuple_create_time = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        list_data = list(range(n))
        list_create_time = time.perf_counter() - start_time
        
        # 访问性能
        start_time = time.perf_counter()
        for i in range(1000):
            _ = tuple_data[i * 1000]
        tuple_access_time = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        for i in range(1000):
            _ = list_data[i * 1000]
        list_access_time = time.perf_counter() - start_time
        
        print(f"      元组创建: {tuple_create_time:.6f}秒")
        print(f"      列表创建: {list_create_time:.6f}秒")
        print(f"      元组访问: {tuple_access_time:.6f}秒")
        print(f"      列表访问: {list_access_time:.6f}秒")
        
        # 内存使用
        tuple_size = sys.getsizeof(tuple_data)
        list_size = sys.getsizeof(list_data)
        
        print(f"      元组内存: {tuple_size} bytes")
        print(f"      列表内存: {list_size} bytes")
        print(f"      内存节省: {(list_size-tuple_size)/list_size*100:.1f}%")
    
    tuple_characteristics()
    
    print("\nQ11: 元组解包和参数传递")
    
    def tuple_unpacking():
        """元组解包技巧"""
        
        # 基本解包
        point = (3, 4)
        x, y = point
        print(f"    基本解包: x={x}, y={y}")
        
        # 多重解包
        data = (1, 2, 3, 4, 5)
        first, second, *middle, last = data
        print(f"    多重解包: first={first}, second={second}, middle={middle}, last={last}")
        
        # 嵌套解包
        nested_data = ((1, 2), (3, 4), (5, 6))
        (a, b), (c, d), (e, f) = nested_data
        print(f"    嵌套解包: a={a}, b={b}, c={c}, d={d}, e={e}, f={f}")
        
        # 交换变量
        x, y = 10, 20
        print(f"    交换前: x={x}, y={y}")
        x, y = y, x
        print(f"    交换后: x={x}, y={y}")
        
        # 函数返回多值
        def get_name_age():
            return "Alice", 25
        
        name, age = get_name_age()
        print(f"    函数返回多值: name={name}, age={age}")
        
        # enumerate和zip的元组解包
        items = ['apple', 'banana', 'cherry']
        prices = [1.0, 0.5, 2.0]
        
        print("    enumerate解包:")
        for i, item in enumerate(items):
            print(f"      {i}: {item}")
        
        print("    zip解包:")
        for item, price in zip(items, prices):
            print(f"      {item}: ${price}")
        
        # 参数解包
        def multiply(x, y, z):
            return x * y * z
        
        args = (2, 3, 4)
        result = multiply(*args)
        print(f"    参数解包: multiply{args} = {result}")
        
        def create_profile(name, age, **kwargs):
            profile = {'name': name, 'age': age}
            profile.update(kwargs)
            return profile
        
        info = ('Bob', 30)
        extra = {'city': 'New York', 'job': 'Engineer'}
        profile = create_profile(*info, **extra)
        print(f"    混合解包: {profile}")
    
    tuple_unpacking()
    
    print("\nQ12: 命名元组（namedtuple）")
    
    def named_tuple_demo():
        """命名元组演示"""
        
        from collections import namedtuple
        
        # 创建命名元组类
        Point = namedtuple('Point', ['x', 'y'])
        Person = namedtuple('Person', 'name age city', defaults=['Unknown'])
        
        # 创建实例
        p1 = Point(3, 4)
        p2 = Point(x=1, y=2)
        
        person1 = Person('Alice', 25, 'New York')
        person2 = Person('Bob', 30)  # 使用默认值
        
        print(f"    Point实例: {p1}, {p2}")
        print(f"    Person实例: {person1}, {person2}")
        
        # 访问方式
        print(f"    索引访问: p1[0]={p1[0]}, p1[1]={p1[1]}")
        print(f"    属性访问: p1.x={p1.x}, p1.y={p1.y}")
        
        # 命名元组方法
        print(f"    _asdict(): {person1._asdict()}")
        print(f"    _fields: {Person._fields}")
        print(f"    _field_defaults: {Person._field_defaults}")
        
        # _replace方法（返回新实例）
        new_person = person1._replace(age=26, city='Boston')
        print(f"    _replace(): {new_person}")
        
        # _make方法（从可迭代对象创建）
        data = [5, 6]
        p3 = Point._make(data)
        print(f"    _make(): {p3}")
        
        # 性能比较：命名元组vs字典vs类
        n = 100000
        
        # 字典
        start_time = time.perf_counter()
        dicts = [{'x': i, 'y': i*2} for i in range(n)]
        dict_time = time.perf_counter() - start_time
        
        # 命名元组
        start_time = time.perf_counter()
        points = [Point(i, i*2) for i in range(n)]
        namedtuple_time = time.perf_counter() - start_time
        
        # 普通类
        class SimplePoint:
            def __init__(self, x, y):
                self.x = x
                self.y = y
        
        start_time = time.perf_counter()
        objects = [SimplePoint(i, i*2) for i in range(n)]
        class_time = time.perf_counter() - start_time
        
        print(f"    性能比较 (创建{n}个对象):")
        print(f"      字典: {dict_time:.6f}秒")
        print(f"      命名元组: {namedtuple_time:.6f}秒")  
        print(f"      普通类: {class_time:.6f}秒")
        
        # 内存使用比较
        dict_size = sys.getsizeof(dicts[0])
        namedtuple_size = sys.getsizeof(points[0])
        object_size = sys.getsizeof(objects[0]) + sys.getsizeof(objects[0].__dict__)
        
        print(f"    内存使用比较:")
        print(f"      字典: {dict_size} bytes")
        print(f"      命名元组: {namedtuple_size} bytes")
        print(f"      普通类: {object_size} bytes")
    
    named_tuple_demo()

# 运行元组高级概念
tuple_advanced()

# ============================================================================
# 5. 特殊容器和数据结构
# ============================================================================
print("\n\n🛠️ 5. 特殊容器和数据结构")
print("-" * 50)

def special_containers():
    """特殊容器面试题"""
    
    print("Q13: deque双端队列")
    
    def deque_operations():
        """双端队列操作"""
        
        from collections import deque
        
        # 创建双端队列
        dq = deque([1, 2, 3, 4, 5])
        print(f"    初始deque: {dq}")
        
        # 两端操作
        dq.appendleft(0)
        dq.append(6)
        print(f"    两端添加后: {dq}")
        
        left_item = dq.popleft()
        right_item = dq.pop()
        print(f"    两端删除: left={left_item}, right={right_item}")
        print(f"    删除后: {dq}")
        
        # 旋转操作
        dq.rotate(2)
        print(f"    右旋转2位: {dq}")
        
        dq.rotate(-3)
        print(f"    左旋转3位: {dq}")
        
        # 性能比较：deque vs list
        n = 100000
        
        # 列表左侧插入（低效）
        test_list = []
        start_time = time.perf_counter()
        for i in range(1000):  # 减少测试量避免太慢
            test_list.insert(0, i)
        list_time = time.perf_counter() - start_time
        
        # deque左侧插入（高效）
        test_deque = deque()
        start_time = time.perf_counter()
        for i in range(1000):
            test_deque.appendleft(i)
        deque_time = time.perf_counter() - start_time
        
        print(f"    性能比较 (1000次左侧插入):")
        print(f"      列表: {list_time:.6f}秒")
        print(f"      deque: {deque_time:.6f}秒")
        print(f"      性能提升: {list_time/deque_time:.0f}x")
        
        # 限长deque
        limited_dq = deque(maxlen=3)
        for i in range(6):
            limited_dq.append(i)
            print(f"      添加{i}后: {limited_dq}")
    
    deque_operations()
    
    print("\nQ14: array数组")
    
    def array_operations():
        """array数组操作"""
        
        import array
        
        # 创建不同类型的数组
        int_array = array.array('i', [1, 2, 3, 4, 5])  # 有符号整数
        float_array = array.array('f', [1.1, 2.2, 3.3])  # 单精度浮点
        
        print(f"    整数数组: {int_array}")
        print(f"    浮点数组: {float_array}")
        
        # 数组操作
        int_array.append(6)
        int_array.extend([7, 8, 9])
        print(f"    添加元素后: {int_array}")
        
        # 内存效率比较
        n = 100000
        
        # Python列表
        py_list = list(range(n))
        list_memory = sys.getsizeof(py_list) + sum(sys.getsizeof(x) for x in py_list[:100])
        
        # array数组
        arr = array.array('i', range(n))
        array_memory = sys.getsizeof(arr)
        
        print(f"    内存使用比较 ({n}个整数):")
        print(f"      Python列表: ~{list_memory} bytes")
        print(f"      array数组: {array_memory} bytes")
        print(f"      内存节省: ~{(list_memory-array_memory)/list_memory*100:.1f}%")
        
        # 数组的缓冲区协议
        print(f"    数组缓冲区信息:")
        print(f"      类型码: {arr.typecode}")
        print(f"      字节表示: {arr.tobytes()[:20]}...")  # 只显示前20字节
    
    array_operations()
    
    print("\nQ15: bisect有序列表")
    
    def bisect_operations():
        """二分查找模块"""
        
        import bisect
        
        # 维护有序列表
        sorted_list = [1, 3, 5, 7, 9, 11, 13, 15]
        print(f"    有序列表: {sorted_list}")
        
        # 查找插入位置
        pos = bisect.bisect_left(sorted_list, 6)
        print(f"    6的插入位置: {pos}")
        
        # 插入元素保持有序
        bisect.insort(sorted_list, 6)
        print(f"    插入6后: {sorted_list}")
        
        bisect.insort(sorted_list, 12)
        print(f"    插入12后: {sorted_list}")
        
        # 批量查找
        search_values = [2, 6, 10, 16]
        for value in search_values:
            left_pos = bisect.bisect_left(sorted_list, value)
            right_pos = bisect.bisect_right(sorted_list, value)
            exists = left_pos < len(sorted_list) and sorted_list[left_pos] == value
            print(f"      值{value}: 左位置={left_pos}, 右位置={right_pos}, 存在={exists}")
        
        # 成绩等级划分示例
        def get_grade(score, breakpoints=[60, 70, 80, 90], grades='FDCBA'):
            i = bisect.bisect(breakpoints, score)
            return grades[i]
        
        scores = [85, 92, 58, 76, 95, 45, 88]
        print(f"    成绩等级:")
        for score in scores:
            grade = get_grade(score)
            print(f"      {score}分: {grade}等")
    
    bisect_operations()
    
    print("\nQ16: heapq堆队列")
    
    def heapq_operations():
        """堆队列操作"""
        
        import heapq
        
        # 创建最小堆
        numbers = [3, 7, 4, 1, 8, 5, 2, 9, 6]
        heapq.heapify(numbers)
        print(f"    堆化后: {numbers}")
        
        # 堆操作
        smallest = heapq.heappop(numbers)
        print(f"    弹出最小值: {smallest}, 剩余: {numbers}")
        
        heapq.heappush(numbers, 0.5)
        print(f"    推入0.5后: {numbers}")
        
        # 获取最大/最小的k个元素
        data = [1, 8, 2, 7, 3, 6, 4, 5, 9]
        largest_3 = heapq.nlargest(3, data)
        smallest_3 = heapq.nsmallest(3, data)
        
        print(f"    原数据: {data}")
        print(f"    最大的3个: {largest_3}")
        print(f"    最小的3个: {smallest_3}")
        
        # 复杂对象的堆操作
        students = [
            ('Alice', 85),
            ('Bob', 90),
            ('Charlie', 78),
            ('David', 92),
            ('Eve', 88)
        ]
        
        # 按分数找最高分的3个
        top_students = heapq.nlargest(3, students, key=lambda x: x[1])
        print(f"    成绩前3名: {top_students}")
        
        # 合并多个已排序的迭代器
        sorted1 = [1, 3, 5, 7, 9]
        sorted2 = [2, 4, 6, 8, 10]
        sorted3 = [0, 11, 12]
        
        merged = list(heapq.merge(sorted1, sorted2, sorted3))
        print(f"    合并有序序列: {merged}")
        
        # 堆排序实现
        def heap_sort(iterable):
            h = list(iterable)
            heapq.heapify(h)
            return [heapq.heappop(h) for _ in range(len(h))]
        
        unsorted = [3, 7, 4, 1, 8, 5, 2, 9, 6]
        sorted_result = heap_sort(unsorted)
        print(f"    堆排序结果: {sorted_result}")
    
    heapq_operations()

# 运行特殊容器
special_containers()

# ============================================================================
# 6. 数据结构选择和性能总结
# ============================================================================
print("\n\n📊 6. 数据结构选择和性能总结")
print("-" * 50)

def data_structure_summary():
    """数据结构总结"""
    
    print("🏆 内置数据结构特性对比:")
    
    comparison_table = {
        "列表 (list)": {
            "可变性": "可变",
            "有序性": "有序",
            "重复元素": "允许",
            "索引访问": "O(1)",
            "搜索": "O(n)",
            "插入/删除": "末尾O(1), 中间O(n)",
            "适用场景": "动态数组、栈、队列"
        },
        "元组 (tuple)": {
            "可变性": "不可变",
            "有序性": "有序", 
            "重复元素": "允许",
            "索引访问": "O(1)",
            "搜索": "O(n)",
            "插入/删除": "不支持",
            "适用场景": "不变数据、字典键、函数返回多值"
        },
        "字典 (dict)": {
            "可变性": "可变",
            "有序性": "有序(3.7+)",
            "重复元素": "键唯一",
            "索引访问": "O(1)平均",
            "搜索": "O(1)平均",
            "插入/删除": "O(1)平均",
            "适用场景": "映射关系、缓存、计数"
        },
        "集合 (set)": {
            "可变性": "可变",
            "有序性": "无序",
            "重复元素": "不允许",
            "索引访问": "不支持",
            "搜索": "O(1)平均",
            "插入/删除": "O(1)平均",
            "适用场景": "去重、成员测试、集合运算"
        }
    }
    
    for data_type, features in comparison_table.items():
        print(f"\n{data_type}:")
        for feature, value in features.items():
            print(f"  {feature}: {value}")
    
    print("\n💡 选择建议:")
    
    selection_guide = [
        "📋 需要有序且可变的序列 → list",
        "📦 需要不可变的有序数据 → tuple", 
        "📖 需要键值映射关系 → dict",
        "🔗 需要去重和快速查找 → set",
        "🚀 需要高效两端操作 → deque",
        "📊 需要有序插入和查找 → bisect + list",
        "🏔️ 需要优先队列 → heapq",
        "💾 需要紧凑的数值存储 → array",
        "❄️ 需要不可变集合 → frozenset",
        "🏷️ 需要带名称的元组 → namedtuple"
    ]
    
    for guide in selection_guide:
        print(f"  {guide}")
    
    print("\n🔥 面试高频考点:")
    
    interview_points = [
        "列表和元组的区别及使用场景",
        "字典的实现原理和哈希冲突处理", 
        "集合运算的时间复杂度",
        "不同数据结构的内存使用对比",
        "推导式vs传统循环的性能差异",
        "什么时候使用defaultdict和Counter",
        "deque相比list在两端操作的优势",
        "命名元组相比普通类的优劣势"
    ]
    
    for i, point in enumerate(interview_points, 1):
        print(f"  {i}. {point}")

# 运行数据结构总结
data_structure_summary()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 Python内置数据结构面试题完成！")
    print("="*70)
    
    print("\n📊 内容覆盖:")
    coverage = [
        "✅ 列表深入：内存机制、推导式、切片、排序",
        "✅ 字典深入：哈希实现、高级操作、特殊字典类型",
        "✅ 集合深入：集合运算、性能优势、frozenset",
        "✅ 元组深入：不可变性、解包技巧、命名元组",
        "✅ 特殊容器：deque、array、bisect、heapq",
        "✅ 选择指南：性能对比、使用场景、面试要点"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print("\n💪 数据结构精通，面试游刃有余！")
