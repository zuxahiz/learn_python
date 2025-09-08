#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python高级特性面试题

本文件涵盖Python的高级特性面试题，包括：
装饰器、生成器、上下文管理器、元类、描述符等高级概念
"""

import functools
import threading
import asyncio
import time
import inspect
import weakref
from typing import Any, Callable, Generator, Iterator
from contextlib import contextmanager
from collections.abc import Iterable

print("="*70)
print("Python高级特性面试题")
print("="*70)

# ============================================================================
# 1. 装饰器深度解析
# ============================================================================
print("\n🎭 1. 装饰器深度解析")
print("-" * 50)

def decorator_questions():
    """装饰器相关高级面试题"""
    
    print("Q1: 实现一个通用的缓存装饰器")
    
    def memoize(maxsize=128):
        """通用缓存装饰器"""
        def decorator(func):
            cache = {}
            access_order = []
            lock = threading.RLock()
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # 创建缓存键
                key = str(args) + str(sorted(kwargs.items()))
                
                with lock:
                    if key in cache:
                        # 更新访问顺序
                        access_order.remove(key)
                        access_order.append(key)
                        return cache[key]
                    
                    # 计算结果
                    result = func(*args, **kwargs)
                    
                    # 检查缓存大小
                    if len(cache) >= maxsize:
                        # 移除最久未使用的项
                        oldest_key = access_order.pop(0)
                        del cache[oldest_key]
                    
                    # 添加到缓存
                    cache[key] = result
                    access_order.append(key)
                    
                    return result
            
            # 添加缓存操作方法
            wrapper.cache_info = lambda: {
                'hits': len([k for k in access_order]),
                'misses': wrapper.calls - len(cache),
                'maxsize': maxsize,
                'currsize': len(cache)
            }
            wrapper.cache_clear = lambda: (cache.clear(), access_order.clear())
            wrapper.calls = 0
            
            # 装饰原始wrapper以计数调用
            original_wrapper = wrapper
            def counting_wrapper(*args, **kwargs):
                wrapper.calls += 1
                return original_wrapper(*args, **kwargs)
            
            counting_wrapper.cache_info = wrapper.cache_info
            counting_wrapper.cache_clear = wrapper.cache_clear
            counting_wrapper.calls = 0
            counting_wrapper.__wrapped__ = func
            
            return counting_wrapper
        
        return decorator
    
    @memoize(maxsize=3)
    def fibonacci(n):
        """斐波那契数列 - 测试缓存"""
        if n <= 1:
            return n
        return fibonacci(n-1) + fibonacci(n-2)
    
    # 测试缓存装饰器
    print("缓存装饰器测试:")
    for i in [10, 5, 10, 15, 5]:
        result = fibonacci(i)
        print(f"  fibonacci({i}) = {result}")
    
    print(f"  缓存信息: {fibonacci.cache_info()}")
    
    print("\nQ2: 实现一个限流装饰器")
    
    def rate_limit(max_calls=5, time_window=60):
        """限流装饰器"""
        def decorator(func):
            calls = []
            lock = threading.Lock()
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                with lock:
                    now = time.time()
                    
                    # 清理过期的调用记录
                    calls[:] = [call_time for call_time in calls 
                              if now - call_time < time_window]
                    
                    # 检查是否超过限制
                    if len(calls) >= max_calls:
                        raise Exception(f"Rate limit exceeded: {max_calls} calls per {time_window}s")
                    
                    # 记录本次调用
                    calls.append(now)
                    
                    return func(*args, **kwargs)
            
            wrapper.get_calls_count = lambda: len(calls)
            wrapper.reset_calls = lambda: calls.clear()
            
            return wrapper
        
        return decorator
    
    @rate_limit(max_calls=3, time_window=5)
    def api_call(data):
        return f"Processing: {data}"
    
    print("\n限流装饰器测试:")
    try:
        for i in range(5):
            result = api_call(f"data_{i}")
            print(f"  调用 {i+1}: {result}")
            if i < 4:  # 避免最后一次调用时sleep
                time.sleep(0.5)
    except Exception as e:
        print(f"  错误: {e}")
    
    print("\nQ3: 实现类装饰器")
    
    class TimingDecorator:
        """计时类装饰器"""
        
        def __init__(self, func):
            self.func = func
            self.call_count = 0
            self.total_time = 0
            functools.update_wrapper(self, func)
        
        def __call__(self, *args, **kwargs):
            start_time = time.time()
            try:
                result = self.func(*args, **kwargs)
                return result
            finally:
                end_time = time.time()
                duration = end_time - start_time
                self.call_count += 1
                self.total_time += duration
                print(f"    {self.func.__name__} 调用 #{self.call_count}: {duration:.6f}秒")
        
        def get_stats(self):
            """获取统计信息"""
            if self.call_count == 0:
                return {"calls": 0, "total_time": 0, "avg_time": 0}
            return {
                "calls": self.call_count,
                "total_time": self.total_time,
                "avg_time": self.total_time / self.call_count
            }
    
    @TimingDecorator
    def slow_function(duration):
        time.sleep(duration)
        return f"Slept for {duration} seconds"
    
    print("\n类装饰器测试:")
    slow_function(0.1)
    slow_function(0.05)
    stats = slow_function.get_stats()
    print(f"  统计: {stats}")

# 运行装饰器问题
decorator_questions()

# ============================================================================
# 2. 生成器和迭代器高级应用
# ============================================================================
print("\n\n🔄 2. 生成器和迭代器高级应用")
print("-" * 50)

def generator_advanced_questions():
    """生成器高级面试题"""
    
    print("Q4: 实现一个管道式数据处理系统")
    
    def data_source(n):
        """数据源生成器"""
        for i in range(n):
            yield f"data_{i}"
    
    def filter_data(source, condition):
        """过滤生成器"""
        for item in source:
            if condition(item):
                yield item
    
    def transform_data(source, transformer):
        """变换生成器"""
        for item in source:
            yield transformer(item)
    
    def batch_data(source, batch_size):
        """批处理生成器"""
        batch = []
        for item in source:
            batch.append(item)
            if len(batch) == batch_size:
                yield batch
                batch = []
        if batch:  # 处理剩余数据
            yield batch
    
    # 构建处理管道
    print("管道式数据处理:")
    
    pipeline = data_source(10)
    pipeline = filter_data(pipeline, lambda x: int(x.split('_')[1]) % 2 == 0)
    pipeline = transform_data(pipeline, lambda x: x.upper())
    pipeline = batch_data(pipeline, 3)
    
    for i, batch in enumerate(pipeline, 1):
        print(f"  批次 {i}: {batch}")
    
    print("\nQ5: 实现协程式生成器")
    
    def coroutine_processor():
        """协程式数据处理器"""
        print("    协程启动，等待数据...")
        total = 0
        count = 0
        
        try:
            while True:
                value = yield  # 接收数据
                if value is None:
                    break
                
                total += value
                count += 1
                avg = total / count
                print(f"    接收: {value}, 总和: {total}, 平均: {avg:.2f}")
        
        except GeneratorExit:
            print("    协程正常关闭")
        
        return total, count
    
    def enhanced_coroutine():
        """增强的协程 - 支持发送和接收"""
        print("    增强协程启动...")
        result = None
        
        while True:
            try:
                value = yield result
                if value is None:
                    break
                
                # 处理数据
                result = value ** 2
                print(f"    处理 {value} -> {result}")
                
            except GeneratorExit:
                print("    增强协程关闭")
                break
    
    # 测试协程
    print("\n协程式生成器测试:")
    
    # 测试基础协程
    processor = coroutine_processor()
    next(processor)  # 启动协程
    
    for value in [10, 20, 15, 25]:
        processor.send(value)
    
    try:
        processor.send(None)  # 结束协程
    except StopIteration as e:
        print(f"    协程返回结果: {e.value}")
    
    # 测试增强协程
    print("\n增强协程测试:")
    enhanced = enhanced_coroutine()
    next(enhanced)  # 启动
    
    for value in [2, 3, 4, 5]:
        result = enhanced.send(value)
        print(f"    结果: {result}")
    
    enhanced.close()
    
    print("\nQ6: 实现无限序列生成器")
    
    def fibonacci_infinite():
        """无限斐波那契序列"""
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b
    
    def prime_sieve():
        """埃拉托斯特尼筛法生成质数"""
        def is_prime(n, primes):
            return all(n % p != 0 for p in primes if p * p <= n)
        
        yield 2
        primes = [2]
        candidate = 3
        
        while True:
            if is_prime(candidate, primes):
                primes.append(candidate)
                yield candidate
            candidate += 2
    
    def geometric_sequence(first_term, ratio):
        """无限几何序列"""
        current = first_term
        while True:
            yield current
            current *= ratio
    
    # 测试无限序列
    print("\n无限序列生成器测试:")
    
    # 斐波那契前10项
    fib_gen = fibonacci_infinite()
    fib_sequence = [next(fib_gen) for _ in range(10)]
    print(f"  斐波那契前10项: {fib_sequence}")
    
    # 前10个质数
    prime_gen = prime_sieve()
    prime_sequence = [next(prime_gen) for _ in range(10)]
    print(f"  前10个质数: {prime_sequence}")
    
    # 几何序列
    geo_gen = geometric_sequence(2, 3)
    geo_sequence = [next(geo_gen) for _ in range(6)]
    print(f"  几何序列(2,3): {geo_sequence}")

# 运行生成器高级问题
generator_advanced_questions()

# ============================================================================
# 3. 上下文管理器
# ============================================================================
print("\n\n🎯 3. 上下文管理器深度应用")
print("-" * 50)

def context_manager_questions():
    """上下文管理器面试题"""
    
    print("Q7: 实现数据库连接上下文管理器")
    
    class DatabaseConnection:
        """模拟数据库连接"""
        
        def __init__(self, db_name):
            self.db_name = db_name
            self.connection = None
            self.transaction_active = False
        
        def __enter__(self):
            print(f"    连接到数据库: {self.db_name}")
            self.connection = f"connection_to_{self.db_name}"
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            if exc_type is not None:
                print(f"    发生异常: {exc_type.__name__}: {exc_val}")
                if self.transaction_active:
                    print("    回滚事务")
                    self.rollback()
            else:
                if self.transaction_active:
                    print("    提交事务")
                    self.commit()
            
            print(f"    关闭数据库连接: {self.db_name}")
            self.connection = None
            return False  # 不抑制异常
        
        def begin_transaction(self):
            print("    开始事务")
            self.transaction_active = True
        
        def commit(self):
            print("    事务提交")
            self.transaction_active = False
        
        def rollback(self):
            print("    事务回滚")
            self.transaction_active = False
        
        def execute(self, query):
            if not self.connection:
                raise RuntimeError("数据库未连接")
            print(f"    执行查询: {query}")
            return f"result_of_{query}"
    
    # 测试数据库连接管理器
    print("数据库连接管理器测试:")
    
    # 正常情况
    print("  正常操作:")
    with DatabaseConnection("mydb") as db:
        db.begin_transaction()
        db.execute("SELECT * FROM users")
        db.execute("UPDATE users SET status = 'active'")
    
    # 异常情况
    print("\n  异常处理:")
    try:
        with DatabaseConnection("mydb") as db:
            db.begin_transaction()
            db.execute("SELECT * FROM users")
            raise ValueError("模拟业务错误")
    except ValueError as e:
        print(f"    外部捕获异常: {e}")
    
    print("\nQ8: 实现资源池管理器")
    
    class ResourcePool:
        """资源池上下文管理器"""
        
        def __init__(self, resource_factory, max_size=5):
            self.resource_factory = resource_factory
            self.max_size = max_size
            self.available = []
            self.in_use = set()
            self.lock = threading.Lock()
        
        def acquire(self):
            """获取资源"""
            with self.lock:
                if self.available:
                    resource = self.available.pop()
                elif len(self.in_use) < self.max_size:
                    resource = self.resource_factory()
                else:
                    raise RuntimeError("资源池已满，无法获取新资源")
                
                self.in_use.add(resource)
                return resource
        
        def release(self, resource):
            """释放资源"""
            with self.lock:
                if resource in self.in_use:
                    self.in_use.remove(resource)
                    self.available.append(resource)
        
        def __enter__(self):
            return self.acquire()
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            # 注意：这里需要知道是哪个资源，实际实现会更复杂
            pass
    
    class ManagedResource:
        """支持上下文管理的资源"""
        
        def __init__(self, pool, resource):
            self.pool = pool
            self.resource = resource
        
        def __enter__(self):
            return self.resource
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            self.pool.release(self.resource)
    
    # 改进的资源池
    class ImprovedResourcePool:
        def __init__(self, resource_factory, max_size=5):
            self.resource_factory = resource_factory
            self.max_size = max_size
            self.available = []
            self.in_use = set()
            self.lock = threading.Lock()
        
        def get_resource(self):
            """获取资源的上下文管理器"""
            resource = self.acquire()
            return ManagedResource(self, resource)
        
        def acquire(self):
            with self.lock:
                if self.available:
                    resource = self.available.pop()
                elif len(self.in_use) < self.max_size:
                    resource = self.resource_factory()
                else:
                    raise RuntimeError("资源池已满")
                
                self.in_use.add(resource)
                print(f"    获取资源: {resource}")
                return resource
        
        def release(self, resource):
            with self.lock:
                if resource in self.in_use:
                    self.in_use.remove(resource)
                    self.available.append(resource)
                    print(f"    释放资源: {resource}")
        
        def status(self):
            return {
                "available": len(self.available),
                "in_use": len(self.in_use),
                "total": len(self.available) + len(self.in_use)
            }
    
    # 测试资源池
    print("\n资源池管理器测试:")
    
    def create_connection():
        import uuid
        return f"connection_{uuid.uuid4().hex[:8]}"
    
    pool = ImprovedResourcePool(create_connection, max_size=3)
    
    print("  获取和释放资源:")
    with pool.get_resource() as conn1:
        print(f"    使用资源: {conn1}")
        print(f"    池状态: {pool.status()}")
        
        with pool.get_resource() as conn2:
            print(f"    使用资源: {conn2}")
            print(f"    池状态: {pool.status()}")
    
    print(f"    最终池状态: {pool.status()}")
    
    print("\nQ9: 使用contextlib创建上下文管理器")
    
    @contextmanager
    def timing_context(operation_name):
        """计时上下文管理器"""
        print(f"    开始 {operation_name}")
        start_time = time.time()
        try:
            yield start_time
        except Exception as e:
            print(f"    {operation_name} 出错: {e}")
            raise
        finally:
            end_time = time.time()
            duration = end_time - start_time
            print(f"    {operation_name} 完成，耗时: {duration:.4f}秒")
    
    @contextmanager
    def temporary_attribute(obj, attr_name, temp_value):
        """临时修改对象属性"""
        original_value = getattr(obj, attr_name, None)
        setattr(obj, attr_name, temp_value)
        print(f"    临时设置 {attr_name} = {temp_value}")
        try:
            yield obj
        finally:
            if original_value is not None:
                setattr(obj, attr_name, original_value)
                print(f"    恢复 {attr_name} = {original_value}")
            else:
                delattr(obj, attr_name)
                print(f"    删除临时属性 {attr_name}")
    
    # 测试contextlib管理器
    print("\ncontextlib上下文管理器测试:")
    
    print("  计时管理器:")
    with timing_context("数据处理") as start:
        time.sleep(0.1)
        print(f"    处理开始时间: {start}")
    
    print("\n  临时属性管理器:")
    class TestObject:
        def __init__(self):
            self.name = "original"
    
    obj = TestObject()
    print(f"    原始值: {obj.name}")
    
    with temporary_attribute(obj, "name", "temporary") as temp_obj:
        print(f"    临时值: {temp_obj.name}")
    
    print(f"    恢复后: {obj.name}")

# 运行上下文管理器问题
context_manager_questions()

# ============================================================================
# 4. 元类编程
# ============================================================================
print("\n\n🏗️ 4. 元类编程")
print("-" * 50)

def metaclass_questions():
    """元类相关面试题"""
    
    print("Q10: 实现单例元类")
    
    class SingletonMeta(type):
        """单例元类"""
        _instances = {}
        _lock = threading.Lock()
        
        def __call__(cls, *args, **kwargs):
            if cls not in cls._instances:
                with cls._lock:
                    if cls not in cls._instances:
                        instance = super().__call__(*args, **kwargs)
                        cls._instances[cls] = instance
            return cls._instances[cls]
        
        def clear_instances(cls):
            """清理实例 - 用于测试"""
            cls._instances.clear()
    
    class Database(metaclass=SingletonMeta):
        def __init__(self, connection_string="default"):
            if hasattr(self, '_initialized'):
                return
            self.connection_string = connection_string
            self._initialized = True
            print(f"    创建数据库连接: {connection_string}")
        
        def query(self, sql):
            return f"执行查询: {sql}"
    
    # 测试单例元类
    print("单例元类测试:")
    
    db1 = Database("mysql://localhost")
    db2 = Database("postgresql://localhost")  # 应该返回同一个实例
    
    print(f"  db1 is db2: {db1 is db2}")
    print(f"  db1连接: {db1.connection_string}")
    print(f"  db2连接: {db2.connection_string}")
    
    # 清理以便后续测试
    SingletonMeta.clear_instances()
    
    print("\nQ11: 实现ORM风格的模型元类")
    
    class Field:
        """字段描述符"""
        def __init__(self, field_type, default=None, primary_key=False):
            self.field_type = field_type
            self.default = default
            self.primary_key = primary_key
            self.name = None
        
        def __set_name__(self, owner, name):
            self.name = name
        
        def __get__(self, obj, owner):
            if obj is None:
                return self
            return obj.__dict__.get(self.name, self.default)
        
        def __set__(self, obj, value):
            if not isinstance(value, self.field_type) and value is not None:
                raise TypeError(f"{self.name} must be {self.field_type.__name__}")
            obj.__dict__[self.name] = value
    
    class ModelMeta(type):
        """ORM模型元类"""
        
        def __new__(mcs, name, bases, attrs):
            # 收集字段
            fields = {}
            for key, value in attrs.items():
                if isinstance(value, Field):
                    fields[key] = value
            
            # 添加字段信息到类
            attrs['_fields'] = fields
            attrs['_table_name'] = attrs.get('_table_name', name.lower())
            
            cls = super().__new__(mcs, name, bases, attrs)
            
            # 注册模型
            if not hasattr(mcs, '_models'):
                mcs._models = {}
            mcs._models[name] = cls
            
            return cls
        
        def __call__(cls, **kwargs):
            instance = super().__call__()
            
            # 设置字段默认值
            for field_name, field in cls._fields.items():
                if field_name in kwargs:
                    setattr(instance, field_name, kwargs[field_name])
                elif field.default is not None:
                    setattr(instance, field_name, field.default)
            
            return instance
    
    class Model(metaclass=ModelMeta):
        """基础模型类"""
        
        def save(self):
            """保存到数据库（模拟）"""
            fields_data = {}
            for field_name in self._fields:
                value = getattr(self, field_name, None)
                if value is not None:
                    fields_data[field_name] = value
            
            print(f"    保存到表 {self._table_name}: {fields_data}")
            return self
        
        def __repr__(self):
            field_values = []
            for field_name in self._fields:
                value = getattr(self, field_name, None)
                if value is not None:
                    field_values.append(f"{field_name}={value}")
            return f"{self.__class__.__name__}({', '.join(field_values)})"
    
    # 定义模型
    class User(Model):
        _table_name = 'users'
        
        id = Field(int, primary_key=True)
        name = Field(str)
        email = Field(str)
        age = Field(int, default=18)
    
    class Post(Model):
        id = Field(int, primary_key=True)
        title = Field(str)
        content = Field(str)
        user_id = Field(int)
    
    # 测试ORM元类
    print("\nORM模型元类测试:")
    
    # 创建用户
    user = User(name="Alice", email="alice@example.com", age=25)
    print(f"  创建用户: {user}")
    user.save()
    
    # 创建文章
    post = Post(title="Python元类", content="元类是创建类的类", user_id=1)
    print(f"  创建文章: {post}")
    post.save()
    
    # 显示所有模型
    print(f"  注册的模型: {list(ModelMeta._models.keys())}")
    
    print("\nQ12: 实现属性验证元类")
    
    class ValidationMeta(type):
        """属性验证元类"""
        
        def __new__(mcs, name, bases, attrs):
            # 收集验证规则
            validations = {}
            
            for key, value in list(attrs.items()):
                if key.startswith('validate_'):
                    field_name = key[9:]  # 移除 'validate_' 前缀
                    validations[field_name] = value
                    del attrs[key]  # 从类属性中移除
            
            attrs['_validations'] = validations
            
            return super().__new__(mcs, name, bases, attrs)
        
        def __call__(cls, *args, **kwargs):
            instance = super().__call__(*args, **kwargs)
            
            # 运行验证
            for field_name, validator in cls._validations.items():
                if hasattr(instance, field_name):
                    value = getattr(instance, field_name)
                    if not validator(instance, value):
                        raise ValueError(f"验证失败: {field_name} = {value}")
            
            return instance
    
    class Person(metaclass=ValidationMeta):
        def __init__(self, name, age, email):
            self.name = name
            self.age = age
            self.email = email
        
        def validate_name(self, value):
            """姓名验证"""
            return isinstance(value, str) and len(value) > 0
        
        def validate_age(self, value):
            """年龄验证"""
            return isinstance(value, int) and 0 <= value <= 150
        
        def validate_email(self, value):
            """邮箱验证"""
            return isinstance(value, str) and '@' in value
        
        def __repr__(self):
            return f"Person(name='{self.name}', age={self.age}, email='{self.email}')"
    
    # 测试验证元类
    print("\n属性验证元类测试:")
    
    try:
        person1 = Person("Bob", 30, "bob@example.com")
        print(f"  有效对象: {person1}")
    except ValueError as e:
        print(f"  验证错误: {e}")
    
    try:
        person2 = Person("", 25, "alice@example.com")  # 无效姓名
        print(f"  对象: {person2}")
    except ValueError as e:
        print(f"  验证错误: {e}")
    
    try:
        person3 = Person("Charlie", -5, "charlie@example.com")  # 无效年龄
        print(f"  对象: {person3}")
    except ValueError as e:
        print(f"  验证错误: {e}")

# 运行元类问题
metaclass_questions()

# ============================================================================
# 5. 描述符协议
# ============================================================================
print("\n\n🔍 5. 描述符协议深度应用")
print("-" * 50)

def descriptor_questions():
    """描述符相关面试题"""
    
    print("Q13: 实现类型检查描述符")
    
    class TypedAttribute:
        """类型检查描述符"""
        
        def __init__(self, expected_type, default=None):
            self.expected_type = expected_type
            self.default = default
            self.name = None
        
        def __set_name__(self, owner, name):
            self.name = name
            self.private_name = f'_{name}'
        
        def __get__(self, obj, owner):
            if obj is None:
                return self
            return getattr(obj, self.private_name, self.default)
        
        def __set__(self, obj, value):
            if not isinstance(value, self.expected_type):
                raise TypeError(
                    f"{self.name} must be {self.expected_type.__name__}, "
                    f"got {type(value).__name__}"
                )
            setattr(obj, self.private_name, value)
        
        def __delete__(self, obj):
            try:
                delattr(obj, self.private_name)
            except AttributeError:
                raise AttributeError(f"'{obj.__class__.__name__}' object has no attribute '{self.name}'")
    
    class RangeAttribute(TypedAttribute):
        """范围检查描述符"""
        
        def __init__(self, expected_type, min_value=None, max_value=None, default=None):
            super().__init__(expected_type, default)
            self.min_value = min_value
            self.max_value = max_value
        
        def __set__(self, obj, value):
            super().__set__(obj, value)  # 先进行类型检查
            
            if self.min_value is not None and value < self.min_value:
                raise ValueError(f"{self.name} must be >= {self.min_value}")
            
            if self.max_value is not None and value > self.max_value:
                raise ValueError(f"{self.name} must be <= {self.max_value}")
    
    # 使用描述符的类
    class Student:
        name = TypedAttribute(str)
        age = RangeAttribute(int, min_value=0, max_value=150)
        grade = RangeAttribute(float, min_value=0.0, max_value=100.0)
        
        def __init__(self, name, age, grade):
            self.name = name
            self.age = age
            self.grade = grade
        
        def __repr__(self):
            return f"Student(name='{self.name}', age={self.age}, grade={self.grade})"
    
    # 测试类型检查描述符
    print("类型检查描述符测试:")
    
    try:
        student1 = Student("Alice", 20, 85.5)
        print(f"  有效学生: {student1}")
    except (TypeError, ValueError) as e:
        print(f"  创建失败: {e}")
    
    try:
        student2 = Student(123, 20, 85.5)  # 无效姓名类型
    except (TypeError, ValueError) as e:
        print(f"  类型错误: {e}")
    
    try:
        student3 = Student("Bob", -5, 85.5)  # 无效年龄范围
    except (TypeError, ValueError) as e:
        print(f"  范围错误: {e}")
    
    print("\nQ14: 实现惰性属性描述符")
    
    class LazyProperty:
        """惰性属性描述符"""
        
        def __init__(self, func):
            self.func = func
            self.name = func.__name__
            self.__doc__ = func.__doc__
        
        def __get__(self, obj, owner):
            if obj is None:
                return self
            
            # 检查是否已经计算过
            if self.name not in obj.__dict__:
                print(f"    计算惰性属性: {self.name}")
                # 计算并缓存结果
                obj.__dict__[self.name] = self.func(obj)
            else:
                print(f"    使用缓存的: {self.name}")
            
            return obj.__dict__[self.name]
        
        def __set__(self, obj, value):
            obj.__dict__[self.name] = value
        
        def __delete__(self, obj):
            try:
                del obj.__dict__[self.name]
            except KeyError:
                raise AttributeError(f"'{obj.__class__.__name__}' object has no attribute '{self.name}'")
    
    class DataProcessor:
        def __init__(self, data):
            self.data = data
        
        @LazyProperty
        def processed_data(self):
            """处理数据 - 昂贵的操作"""
            print("    执行复杂的数据处理...")
            time.sleep(0.1)  # 模拟耗时操作
            return [x * 2 for x in self.data]
        
        @LazyProperty
        def statistics(self):
            """计算统计信息"""
            print("    计算统计信息...")
            processed = self.processed_data  # 依赖其他惰性属性
            return {
                'mean': sum(processed) / len(processed),
                'max': max(processed),
                'min': min(processed)
            }
    
    # 测试惰性属性
    print("\n惰性属性描述符测试:")
    
    processor = DataProcessor([1, 2, 3, 4, 5])
    
    print("  第一次访问 processed_data:")
    print(f"    结果: {processor.processed_data}")
    
    print("  第二次访问 processed_data:")
    print(f"    结果: {processor.processed_data}")
    
    print("  访问 statistics:")
    print(f"    结果: {processor.statistics}")
    
    print("\nQ15: 实现弱引用描述符")
    
    class WeakAttribute:
        """弱引用描述符"""
        
        def __init__(self):
            self.data = weakref.WeakKeyDictionary()
        
        def __get__(self, obj, owner):
            if obj is None:
                return self
            return self.data.get(obj)
        
        def __set__(self, obj, value):
            self.data[obj] = value
        
        def __delete__(self, obj):
            try:
                del self.data[obj]
            except KeyError:
                raise AttributeError("attribute not found")
    
    class Node:
        """树节点，使用弱引用避免循环引用"""
        parent = WeakAttribute()
        
        def __init__(self, value):
            self.value = value
            self.children = []
        
        def add_child(self, child):
            child.parent = self
            self.children.append(child)
        
        def __repr__(self):
            parent_value = self.parent.value if self.parent else None
            return f"Node({self.value}, parent={parent_value})"
    
    # 测试弱引用描述符
    print("\n弱引用描述符测试:")
    
    root = Node("root")
    child1 = Node("child1")
    child2 = Node("child2")
    
    root.add_child(child1)
    root.add_child(child2)
    
    print(f"  根节点: {root}")
    print(f"  子节点1: {child1}")
    print(f"  子节点2: {child2}")
    
    # 删除根节点引用
    del root
    
    print("  删除根节点后:")
    print(f"  子节点1: {child1}")  # parent应该变为None
    print(f"  子节点2: {child2}")

# 运行描述符问题
descriptor_questions()

# ============================================================================
# 6. 面试技巧总结
# ============================================================================
print("\n\n🎯 6. Python高级特性面试技巧总结")
print("-" * 50)

def advanced_interview_tips():
    """高级特性面试技巧"""
    
    print("🏆 Python高级特性面试要点:")
    
    key_concepts = [
        "装饰器的多种实现方式和应用场景",
        "生成器的原理和协程式编程",
        "上下文管理器的实现和资源管理",
        "元类的作用机制和使用场景",
        "描述符协议的工作原理",
        "弱引用和内存管理优化",
        "异步编程和事件循环",
        "函数式编程特性的运用"
    ]
    
    for concept in key_concepts:
        print(f"  ✓ {concept}")
    
    print("\n💡 回答策略:")
    
    answer_strategies = [
        "从基础概念开始，逐步深入实现细节",
        "提供多种实现方案，讨论优缺点",
        "结合实际应用场景说明用途",
        "展示对性能和内存影响的理解",
        "准备手写代码实现核心功能",
        "了解相关的设计模式和最佳实践"
    ]
    
    for strategy in answer_strategies:
        print(f"  💡 {strategy}")
    
    print("\n🔥 高频考点:")
    
    hot_topics = [
        "装饰器工厂和参数化装饰器",
        "生成器的send()方法和协程",
        "自定义上下文管理器的实现",
        "单例模式的元类实现",
        "描述符在ORM中的应用",
        "weakref解决循环引用问题",
        "functools模块的高级用法",
        "collections.abc抽象基类"
    ]
    
    for topic in hot_topics:
        print(f"  🔥 {topic}")
    
    print("\n⚠️ 常见误区:")
    
    common_mistakes = [
        "装饰器丢失函数元信息 - 使用functools.wraps",
        "生成器在异常时的状态管理",
        "上下文管理器的异常处理逻辑",
        "元类的继承和多重继承问题",
        "描述符的绑定和非绑定行为",
        "弱引用的生命周期管理",
        "闭包中的变量绑定时机",
        "异步代码中的资源竞争"
    ]
    
    for mistake in common_mistakes:
        print(f"  ⚠️ {mistake}")

# 运行高级特性面试技巧
advanced_interview_tips()

print("\n" + "="*70)
print("🎉 Python高级特性面试题完成！")
print("="*70)

print("\n🎯 深入学习建议:")
advanced_learning_tips = [
    "阅读Python标准库源码，特别是functools、contextlib",
    "实践设计模式的Python实现",
    "研究流行框架的高级特性使用",
    "参与开源项目，学习最佳实践",
    "关注PEP文档，了解语言演进",
    "练习实现自己的装饰器库和工具",
    "深入理解CPython的实现机制"
]

for tip in advanced_learning_tips:
    print(f"  🚀 {tip}")

print("\n💪 掌握高级特性，成为Python专家！")
