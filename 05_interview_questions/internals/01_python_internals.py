#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python内部机制深度解析 - 面试重点

本文件深入讲解Python解释器的内部实现机制，包括：
CPython解释器、字节码、内存模型、对象系统、垃圾回收等核心概念
"""

import sys
import gc
import dis
import weakref
import ctypes
import marshal
import types
from collections import defaultdict

print("="*70)
print("Python内部机制深度解析 - 面试必备知识")
print("="*70)

# ============================================================================
# 1. Python解释器和执行模型
# ============================================================================
print("\n🔍 1. Python解释器和执行模型")
print("-" * 50)

def interpreter_basics():
    """Python解释器基础知识"""
    
    print("1.1 Python实现版本:")
    implementations = {
        'CPython': 'C语言实现，官方标准实现，使用引用计数+标记清除GC',
        'Jython': 'Java实现，运行在JVM上，可调用Java库',
        'PyPy': 'Python实现，JIT编译器，执行速度快',
        'IronPython': '.NET实现，可调用.NET框架',
        'Stackless': 'CPython变种，支持微线程和协程'
    }
    
    for impl, desc in implementations.items():
        print(f"  • {impl}: {desc}")
    
    print(f"\n当前运行的Python实现: {sys.implementation.name}")
    print(f"版本信息: {sys.version}")
    print(f"解释器路径: {sys.executable}")

def bytecode_analysis():
    """字节码分析 - 面试高频考点"""
    
    print("\n1.2 Python字节码分析:")
    
    # 示例函数
    def simple_function(x, y):
        z = x + y
        if z > 10:
            return z * 2
        return z
    
    print("示例函数源码:")
    print("""
def simple_function(x, y):
    z = x + y
    if z > 10:
        return z * 2
    return z
    """)
    
    print("对应的字节码:")
    dis.dis(simple_function)
    
    # 字节码指令解析
    print("\n🔍 常见字节码指令解析:")
    bytecode_instructions = {
        'LOAD_FAST': '从局部变量表加载变量到栈顶',
        'STORE_FAST': '将栈顶值存储到局部变量表',
        'LOAD_CONST': '加载常量到栈顶',
        'BINARY_ADD': '执行二元加法操作',
        'COMPARE_OP': '比较操作',
        'POP_JUMP_IF_FALSE': '如果栈顶为False则跳转',
        'BINARY_MULTIPLY': '执行二元乘法操作',
        'RETURN_VALUE': '返回栈顶值'
    }
    
    for instruction, desc in bytecode_instructions.items():
        print(f"  • {instruction}: {desc}")

def execution_model():
    """Python执行模型详解"""
    
    print("\n1.3 Python执行模型:")
    
    print("🔄 代码执行流程:")
    execution_steps = [
        "1. 词法分析 (Lexical Analysis) - 源码转换为token",
        "2. 语法分析 (Parsing) - tokens构建AST抽象语法树",
        "3. 编译 (Compilation) - AST编译为字节码",
        "4. 解释执行 (Interpretation) - Python虚拟机执行字节码"
    ]
    
    for step in execution_steps:
        print(f"  {step}")
    
    # AST示例
    import ast
    
    code = "x = 1 + 2"
    tree = ast.parse(code)
    print(f"\n代码 '{code}' 的AST结构:")
    print(ast.dump(tree, indent=2))

# 运行解释器基础知识
interpreter_basics()
bytecode_analysis()
execution_model()

# ============================================================================
# 2. Python对象系统
# ============================================================================
print("\n\n🧬 2. Python对象系统深度解析")
print("-" * 50)

def object_system_internals():
    """Python对象系统内部机制"""
    
    print("2.1 一切皆对象的实现:")
    
    # 对象头部结构 (简化版)
    class PyObject:
        """模拟Python对象头部结构"""
        def __init__(self, type_obj, ref_count=1):
            self.ob_refcnt = ref_count  # 引用计数
            self.ob_type = type_obj     # 类型指针
    
    # 演示对象身份
    a = 1000
    b = 1000
    c = a
    
    print(f"a = {a}, id(a) = {id(a)}")
    print(f"b = {b}, id(b) = {id(b)}")
    print(f"c = a, id(c) = {id(c)}")
    print(f"a is b: {a is b}")
    print(f"a is c: {a is c}")
    
    # 小整数缓存
    small_a = 100
    small_b = 100
    print(f"\n小整数缓存机制:")
    print(f"small_a = {small_a}, small_b = {small_b}")
    print(f"small_a is small_b: {small_a is small_b}")
    print("Python缓存-5到256的整数对象")

def reference_counting():
    """引用计数机制详解"""
    
    print("\n2.2 引用计数机制:")
    
    import sys
    
    class RefCountDemo:
        def __init__(self, name):
            self.name = name
        
        def __del__(self):
            print(f"对象 {self.name} 被销毁")
    
    # 创建对象
    obj = RefCountDemo("demo")
    print(f"创建对象后引用计数: {sys.getrefcount(obj) - 1}")  # -1因为getrefcount会临时增加引用
    
    # 增加引用
    obj_ref = obj
    print(f"增加引用后计数: {sys.getrefcount(obj) - 1}")
    
    # 减少引用
    del obj_ref
    print(f"删除引用后计数: {sys.getrefcount(obj) - 1}")
    
    # 循环引用问题
    print("\n🔄 循环引用问题:")
    
    class Node:
        def __init__(self, value):
            self.value = value
            self.parent = None
            self.children = []
    
    parent = Node("parent")
    child = Node("child")
    
    # 创建循环引用
    parent.children.append(child)
    child.parent = parent
    
    print("创建了循环引用，仅靠引用计数无法回收")
    print("这就是为什么Python需要标记-清除垃圾回收器")

def type_system():
    """类型系统深度解析"""
    
    print("\n2.3 Python类型系统:")
    
    # type和object的关系
    print("🔗 type和object的关系:")
    print(f"type(object): {type(object)}")
    print(f"object.__class__: {object.__class__}")
    print(f"type.__bases__: {type.__bases__}")
    print(f"object.__bases__: {object.__bases__}")
    print("结论: type是所有类型的类型，object是所有类的基类")
    
    # 元类机制
    print("\n🏗️ 元类机制演示:")
    
    class MetaClass(type):
        def __new__(mcs, name, bases, attrs):
            print(f"创建类 {name}")
            attrs['class_id'] = f"{name}_{id(attrs)}"
            return super().__new__(mcs, name, bases, attrs)
        
        def __call__(cls, *args, **kwargs):
            print(f"实例化类 {cls.__name__}")
            return super().__call__(*args, **kwargs)
    
    class MyClass(metaclass=MetaClass):
        def __init__(self, value):
            self.value = value
    
    print("创建类实例:")
    instance = MyClass(42)
    print(f"类ID: {instance.class_id}")

# 运行对象系统分析
object_system_internals()
reference_counting()
type_system()

# ============================================================================
# 3. 内存管理机制
# ============================================================================
print("\n\n💾 3. 内存管理机制深度解析")
print("-" * 50)

def memory_management():
    """内存管理机制详解"""
    
    print("3.1 Python内存管理层次:")
    
    memory_layers = [
        "操作系统内存管理 (OS Memory Manager)",
        "Python内存分配器 (PyMalloc)",
        "对象特定分配器 (Object-specific allocators)", 
        "Python对象管理器 (Python Object Manager)"
    ]
    
    for i, layer in enumerate(memory_layers, 1):
        print(f"  {i}. {layer}")
    
    print("\n🔧 PyMalloc分配器特点:")
    pymalloc_features = [
        "针对小对象(<512字节)优化",
        "使用内存池(pool)减少碎片",
        "LIFO策略提高局部性",
        "预分配机制减少系统调用"
    ]
    
    for feature in pymalloc_features:
        print(f"  • {feature}")

def memory_optimization():
    """内存优化技术"""
    
    print("\n3.2 内存优化技术:")
    
    # 对象池化
    print("🏊 对象池化:")
    
    class ObjectPool:
        def __init__(self, create_func, max_size=10):
            self._create_func = create_func
            self._pool = []
            self._max_size = max_size
        
        def acquire(self):
            if self._pool:
                return self._pool.pop()
            return self._create_func()
        
        def release(self, obj):
            if len(self._pool) < self._max_size:
                # 重置对象状态
                if hasattr(obj, 'reset'):
                    obj.reset()
                self._pool.append(obj)
    
    class ExpensiveObject:
        def __init__(self):
            self.data = [0] * 1000  # 模拟昂贵的初始化
        
        def reset(self):
            self.data = [0] * 1000
    
    pool = ObjectPool(ExpensiveObject)
    obj1 = pool.acquire()
    pool.release(obj1)
    obj2 = pool.acquire()  # 复用obj1
    print(f"对象复用: {obj1 is obj2}")
    
    # __slots__优化
    print("\n🎯 __slots__优化:")
    
    class WithoutSlots:
        def __init__(self, x, y):
            self.x = x
            self.y = y
    
    class WithSlots:
        __slots__ = ['x', 'y']
        
        def __init__(self, x, y):
            self.x = x
            self.y = y
    
    import sys
    
    obj_without = WithoutSlots(1, 2)
    obj_with = WithSlots(1, 2)
    
    print(f"不使用__slots__的对象大小: {sys.getsizeof(obj_without)} bytes")
    print(f"使用__slots__的对象大小: {sys.getsizeof(obj_with)} bytes")
    print("__slots__可以显著减少内存使用")

def garbage_collection():
    """垃圾回收机制详解"""
    
    print("\n3.3 垃圾回收机制:")
    
    print("🗑️ Python垃圾回收策略:")
    gc_strategies = [
        "引用计数 (Reference Counting) - 主要回收机制",
        "标记-清除 (Mark-Sweep) - 处理循环引用",
        "分代回收 (Generational GC) - 基于对象年龄优化"
    ]
    
    for strategy in gc_strategies:
        print(f"  • {strategy}")
    
    # GC统计信息
    print(f"\n📊 当前GC统计:")
    print(f"GC计数: {gc.get_count()}")
    print(f"GC阈值: {gc.get_threshold()}")
    print(f"GC状态: {'启用' if gc.isenabled() else '禁用'}")
    
    # 演示垃圾回收
    print("\n🔄 循环引用回收演示:")
    
    class CyclicNode:
        def __init__(self, name):
            self.name = name
            self.ref = None
        
        def __del__(self):
            print(f"CyclicNode {self.name} 被回收")
    
    def create_cycle():
        node1 = CyclicNode("A")
        node2 = CyclicNode("B")
        node1.ref = node2
        node2.ref = node1
        return node1, node2
    
    # 创建循环引用
    before_objects = len(gc.get_objects())
    nodes = create_cycle()
    after_create = len(gc.get_objects())
    
    print(f"创建前对象数: {before_objects}")
    print(f"创建后对象数: {after_create}")
    
    # 删除引用
    del nodes
    
    # 手动触发垃圾回收
    collected = gc.collect()
    after_gc = len(gc.get_objects())
    
    print(f"GC回收了 {collected} 个对象")
    print(f"GC后对象数: {after_gc}")

# 运行内存管理分析
memory_management()
memory_optimization()
garbage_collection()

# ============================================================================
# 4. 属性访问机制
# ============================================================================
print("\n\n🔍 4. 属性访问机制深度解析")
print("-" * 50)

def attribute_access():
    """属性访问机制详解"""
    
    print("4.1 属性访问流程:")
    
    # 属性访问顺序
    access_order = [
        "1. 检查实例的__dict__",
        "2. 检查类的__dict__", 
        "3. 沿着MRO查找基类",
        "4. 调用__getattribute__",
        "5. 如果失败，调用__getattr__"
    ]
    
    for step in access_order:
        print(f"  {step}")
    
    # 演示属性访问
    print("\n🔍 属性访问演示:")
    
    class AttributeDemo:
        class_attr = "我是类属性"
        
        def __init__(self):
            self.instance_attr = "我是实例属性"
        
        def __getattribute__(self, name):
            print(f"__getattribute__ 被调用: {name}")
            return super().__getattribute__(name)
        
        def __getattr__(self, name):
            print(f"__getattr__ 被调用: {name}")
            return f"默认值for {name}"
    
    obj = AttributeDemo()
    print("访问实例属性:")
    print(obj.instance_attr)
    
    print("\n访问类属性:")
    print(obj.class_attr)
    
    print("\n访问不存在的属性:")
    print(obj.nonexistent_attr)

def descriptor_protocol():
    """描述符协议详解"""
    
    print("\n4.2 描述符协议:")
    
    class Descriptor:
        def __init__(self, name):
            self.name = name
            self.value = None
        
        def __get__(self, obj, owner):
            print(f"获取 {self.name}, obj={obj}, owner={owner}")
            return self.value
        
        def __set__(self, obj, value):
            print(f"设置 {self.name} = {value}")
            self.value = value
        
        def __delete__(self, obj):
            print(f"删除 {self.name}")
            self.value = None
    
    class MyClass:
        attr = Descriptor("attr")
    
    obj = MyClass()
    print("设置属性:")
    obj.attr = "test value"
    
    print("\n获取属性:")
    print(obj.attr)
    
    print("\n删除属性:")
    del obj.attr

def property_implementation():
    """property实现原理"""
    
    print("\n4.3 property实现原理:")
    
    # 手动实现property
    class MyProperty:
        def __init__(self, fget=None, fset=None, fdel=None, doc=None):
            self.fget = fget
            self.fset = fset
            self.fdel = fdel
            self.doc = doc
        
        def __get__(self, obj, owner):
            if obj is None:
                return self
            if self.fget is None:
                raise AttributeError("unreadable attribute")
            return self.fget(obj)
        
        def __set__(self, obj, value):
            if self.fset is None:
                raise AttributeError("can't set attribute")
            self.fset(obj, value)
        
        def __delete__(self, obj):
            if self.fdel is None:
                raise AttributeError("can't delete attribute")
            self.fdel(obj)
    
    class Temperature:
        def __init__(self):
            self._celsius = 0
        
        def get_fahrenheit(self):
            return self._celsius * 9/5 + 32
        
        def set_fahrenheit(self, value):
            self._celsius = (value - 32) * 5/9
        
        fahrenheit = MyProperty(get_fahrenheit, set_fahrenheit)
    
    temp = Temperature()
    temp.fahrenheit = 100
    print(f"100°F = {temp._celsius:.1f}°C")

# 运行属性访问分析
attribute_access()
descriptor_protocol()
property_implementation()

# ============================================================================
# 5. 高级面试问题
# ============================================================================
print("\n\n🎯 5. 高级面试问题解析")
print("-" * 50)

def advanced_interview_questions():
    """高级面试问题和答案"""
    
    questions_and_answers = [
        {
            "question": "Q: 解释Python中的GIL(全局解释器锁)是什么？为什么存在？",
            "answer": """
A: GIL是CPython解释器中的互斥锁，确保同时只有一个线程执行Python字节码。

存在原因:
1. 简化内存管理 - 避免引用计数的竞态条件
2. 简化C扩展编写 - 不需要考虑线程安全
3. 历史原因 - 早期Python设计决策

影响:
- CPU密集型任务无法利用多核
- I/O密集型任务影响较小(会释放GIL)
- 需要使用multiprocessing或异步编程绕过限制
            """
        },
        {
            "question": "Q: Python的内存管理机制是如何工作的？",
            "answer": """
A: Python内存管理包含多个层次:

1. 引用计数 - 主要回收机制，对象引用为0时立即回收
2. 标记-清除 - 处理循环引用，分为标记和清除两个阶段
3. 分代回收 - 基于假设新对象更容易死亡，分0、1、2三代
4. PyMalloc - 针对小对象的专用分配器，减少内存碎片

优化策略:
- 对象池化复用昂贵对象
- 使用__slots__减少实例内存
- 及时断开循环引用
            """
        },
        {
            "question": "Q: 解释Python中的MRO(方法解析顺序)？",
            "answer": """
A: MRO决定了在多重继承中方法查找的顺序，Python使用C3线性化算法。

C3算法特点:
1. 保持本地优先级 - 子类在父类前面
2. 保持单调性 - 一个类在所有子类中的相对顺序保持一致
3. 扩展性 - 可以安全地扩展类层次结构

查看MRO: ClassName.__mro__ 或 ClassName.mro()

钻石继承问题通过C3算法得到解决，确保方法调用的确定性。
            """
        }
    ]
    
    for i, qa in enumerate(questions_and_answers, 1):
        print(f"\n📋 面试问题 {i}:")
        print(qa["question"])
        print(qa["answer"])

def memory_debugging():
    """内存调试技巧"""
    
    print("\n5.1 内存调试和性能分析:")
    
    # 内存使用监控
    import tracemalloc
    
    print("🔍 内存跟踪示例:")
    
    tracemalloc.start()
    
    # 创建一些对象
    data = []
    for i in range(1000):
        data.append([0] * 100)
    
    # 获取内存快照
    snapshot = tracemalloc.take_snapshot()
    top_stats = snapshot.statistics('lineno')
    
    print("内存使用TOP 3:")
    for index, stat in enumerate(top_stats[:3], 1):
        print(f"{index}. {stat}")
    
    tracemalloc.stop()

def performance_profiling():
    """性能分析工具"""
    
    print("\n5.2 性能分析工具:")
    
    import cProfile
    import io
    import pstats
    
    def fibonacci(n):
        """计算斐波那契数列 - 用于性能测试"""
        if n <= 1:
            return n
        return fibonacci(n-1) + fibonacci(n-2)
    
    # 使用cProfile分析
    pr = cProfile.Profile()
    pr.enable()
    
    result = fibonacci(25)
    
    pr.disable()
    
    # 获取分析结果
    s = io.StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats('cumulative')
    ps.print_stats(10)  # 显示前10个最耗时的函数
    
    print("性能分析结果(前5行):")
    lines = s.getvalue().split('\n')
    for line in lines[:10]:
        if line.strip():
            print(line)

# 运行高级面试问题
advanced_interview_questions()
memory_debugging()
performance_profiling()

# ============================================================================
# 6. 实际编程挑战
# ============================================================================
print("\n\n💻 6. 实际编程挑战")
print("-" * 50)

def coding_challenges():
    """编程挑战题目"""
    
    print("6.1 实现一个线程安全的单例模式:")
    
    import threading
    
    class ThreadSafeSingleton:
        _instance = None
        _lock = threading.Lock()
        
        def __new__(cls):
            if cls._instance is None:
                with cls._lock:
                    if cls._instance is None:
                        cls._instance = super().__new__(cls)
            return cls._instance
        
        def __init__(self):
            if not hasattr(self, 'initialized'):
                self.initialized = True
                self.value = 0
    
    # 测试单例
    s1 = ThreadSafeSingleton()
    s2 = ThreadSafeSingleton()
    print(f"单例测试: {s1 is s2}")
    
    print("\n6.2 实现一个上下文管理器:")
    
    class TimingContext:
        def __init__(self, name):
            self.name = name
            self.start_time = None
        
        def __enter__(self):
            import time
            self.start_time = time.time()
            print(f"开始执行 {self.name}")
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            import time
            duration = time.time() - self.start_time
            print(f"{self.name} 执行完成，耗时: {duration:.4f}秒")
            return False  # 不抑制异常
    
    # 使用上下文管理器
    with TimingContext("测试任务"):
        import time
        time.sleep(0.1)  # 模拟耗时操作
    
    print("\n6.3 实现一个装饰器工厂:")
    
    def retry(max_attempts=3, delay=1):
        """重试装饰器工厂"""
        def decorator(func):
            def wrapper(*args, **kwargs):
                import time
                import random
                
                for attempt in range(max_attempts):
                    try:
                        # 模拟随机失败
                        if random.random() < 0.7:  # 70%失败率
                            raise Exception(f"模拟失败 (尝试 {attempt + 1})")
                        return func(*args, **kwargs)
                    except Exception as e:
                        if attempt == max_attempts - 1:
                            print(f"最终失败: {e}")
                            raise
                        print(f"尝试 {attempt + 1} 失败: {e}")
                        time.sleep(delay)
            return wrapper
        return decorator
    
    @retry(max_attempts=3, delay=0.1)
    def unreliable_function():
        return "成功执行"
    
    try:
        result = unreliable_function()
        print(f"结果: {result}")
    except Exception as e:
        print(f"最终失败: {e}")

# 运行编程挑战
coding_challenges()

# ============================================================================
# 7. 总结和面试技巧
# ============================================================================
print("\n\n🎯 7. 面试总结和技巧")
print("-" * 50)

def interview_tips():
    """面试技巧总结"""
    
    print("🏆 Python内部机制面试要点:")
    
    key_points = [
        "理解CPython的解释器架构和执行模型",
        "掌握Python对象系统和内存管理机制", 
        "熟悉GIL的原理、影响和解决方案",
        "了解垃圾回收的工作原理和优化策略",
        "掌握属性访问机制和描述符协议",
        "理解MRO和多重继承的解析顺序",
        "熟练使用性能分析和调试工具",
        "能够实现常见的设计模式和并发模式"
    ]
    
    for point in key_points:
        print(f"  ✓ {point}")
    
    print("\n💡 面试回答技巧:")
    
    answer_tips = [
        "先概述原理，再详细解释实现",
        "结合具体代码示例说明概念",
        "讨论优缺点和适用场景",
        "提到相关的性能影响和优化方法",
        "展示对底层实现的深入理解",
        "准备扩展问题的回答",
        "保持自信但承认知识边界"
    ]
    
    for tip in answer_tips:
        print(f"  💡 {tip}")
    
    print("\n🔥 高频考点:")
    
    hot_topics = [
        "GIL原理及其对多线程的影响",
        "Python内存管理和垃圾回收",
        "装饰器、生成器、上下文管理器的实现",
        "MRO和多重继承问题",
        "描述符协议和property的工作原理",
        "字节码和执行模型",
        "异步编程和协程机制",
        "性能优化和内存优化技巧"
    ]
    
    for topic in hot_topics:
        print(f"  🔥 {topic}")

# 运行面试技巧总结
interview_tips()

print("\n" + "="*70)
print("🎉 Python内部机制深度解析完成！")
print("="*70)

print("\n🎯 核心要点总结:")
summary_points = [
    "Python的设计哲学影响了其内部实现",
    "理解底层机制有助于写出更高效的代码",
    "面试中要能够深入浅出地解释复杂概念",
    "理论知识要结合实际编程经验",
    "持续学习和实践是掌握Python内核的关键"
]

for point in summary_points:
    print(f"  📌 {point}")

print("\n🚀 继续深入学习建议:")
learning_suggestions = [
    "阅读CPython源码 (特别是Objects和Python目录)",
    "使用dis模块分析字节码",
    "练习内存分析和性能优化",
    "实现自己的数据结构和算法",
    "参与Python开源项目",
    "关注PEP文档和Python演进"
]

for suggestion in learning_suggestions:
    print(f"  🎯 {suggestion}")

print("\n💪 祝您在Python技术面试中取得成功！")
