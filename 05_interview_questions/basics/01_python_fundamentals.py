#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python基础面试题集合

本文件涵盖Python语言基础的常见面试问题，包括：
语法特性、数据类型、控制流、函数、异常处理等核心概念
"""

import sys
import copy
import itertools
from collections import defaultdict, Counter
from functools import partial, reduce

print("="*70)
print("Python基础面试题集合")
print("="*70)

# ============================================================================
# 1. Python语言特性面试题
# ============================================================================
print("\n🐍 1. Python语言特性面试题")
print("-" * 50)

def python_features():
    """Python语言特性相关面试题"""
    
    print("Q1: Python是解释型还是编译型语言？")
    print("A1: Python是解释型语言，但存在编译步骤：")
    print("   1. 源码(.py) → 字节码(.pyc)")
    print("   2. Python虚拟机解释执行字节码")
    print("   3. 这种混合模式兼顾了开发效率和执行效率")
    
    import py_compile
    import dis
    
    # 演示字节码编译
    print("\n字节码编译演示:")
    code = """
def add(x, y):
    return x + y
    """
    compiled_code = compile(code, '<string>', 'exec')
    print("编译成功，生成字节码对象")
    
    print("\nQ2: Python的动态特性体现在哪里？")
    print("A2: Python的动态特性包括：")
    
    # 动态类型
    var = 42
    print(f"   动态类型: var = {var} (type: {type(var)})")
    var = "hello"
    print(f"   类型改变: var = {var} (type: {type(var)})")
    
    # 动态添加属性
    class DynamicClass:
        pass
    
    obj = DynamicClass()
    obj.new_attr = "动态添加的属性"
    print(f"   动态属性: {obj.new_attr}")
    
    # 动态添加方法
    def new_method(self):
        return "动态添加的方法"
    
    DynamicClass.new_method = new_method
    print(f"   动态方法: {obj.new_method()}")

def python_philosophy():
    """Python设计哲学"""
    
    print("\nQ3: Python的设计哲学是什么？")
    print("A3: Python之禅 (The Zen of Python):")
    
    import this
    # this模块会自动打印Python之禅
    
    print("\n核心设计原则解释:")
    principles = [
        "美丽优于丑陋 - 代码应该优雅美观",
        "明了优于晦涩 - 代码应该容易理解",
        "简单优于复杂 - 优先选择简单的解决方案",
        "复杂优于凌乱 - 如果必须复杂，也要保持整洁",
        "可读性很重要 - 代码更多时候是给人读的",
        "特例不足以打破规则 - 保持一致性",
        "实用性击败完美主义 - 解决问题比追求完美更重要"
    ]
    
    for principle in principles:
        print(f"   • {principle}")

# 运行语言特性题目
python_features()
python_philosophy()

# ============================================================================
# 2. 数据类型面试题
# ============================================================================
print("\n\n📊 2. 数据类型面试题")
print("-" * 50)

def data_types_questions():
    """数据类型相关面试题"""
    
    print("Q4: 解释Python中可变和不可变数据类型的区别")
    print("A4: ")
    
    # 不可变类型
    immutable_types = ["int", "float", "str", "tuple", "frozenset", "bytes"]
    mutable_types = ["list", "dict", "set", "bytearray"]
    
    print(f"   不可变类型: {', '.join(immutable_types)}")
    print(f"   可变类型: {', '.join(mutable_types)}")
    
    # 演示不可变性
    print("\n   不可变性演示:")
    a = "hello"
    original_id = id(a)
    a += " world"
    new_id = id(a)
    print(f"   字符串修改前ID: {original_id}")
    print(f"   字符串修改后ID: {new_id}")
    print(f"   ID是否相同: {original_id == new_id}")
    print("   结论: 字符串'修改'实际上创建了新对象")
    
    # 可变性演示
    print("\n   可变性演示:")
    lst = [1, 2, 3]
    original_id = id(lst)
    lst.append(4)
    new_id = id(lst)
    print(f"   列表修改前ID: {original_id}")
    print(f"   列表修改后ID: {new_id}")
    print(f"   ID是否相同: {original_id == new_id}")
    print("   结论: 列表修改没有创建新对象")

def list_vs_tuple():
    """列表和元组的区别"""
    
    print("\nQ5: 列表和元组有什么区别？何时使用哪个？")
    print("A5: ")
    
    differences = [
        ("可变性", "列表可变", "元组不可变"),
        ("语法", "[]", "()"),
        ("性能", "略慢", "略快"),
        ("内存", "占用更多", "占用更少"),
        ("使用场景", "需要修改数据", "固定数据，用作字典键")
    ]
    
    print("   区别对比:")
    print(f"   {'特性':<10} {'列表':<15} {'元组':<15}")
    print("   " + "-" * 40)
    for feature, list_val, tuple_val in differences:
        print(f"   {feature:<10} {list_val:<15} {tuple_val:<15}")
    
    # 性能对比
    import timeit
    
    list_time = timeit.timeit("x = [1, 2, 3, 4, 5]", number=1000000)
    tuple_time = timeit.timeit("x = (1, 2, 3, 4, 5)", number=1000000)
    
    print(f"\n   性能测试(100万次创建):")
    print(f"   列表创建时间: {list_time:.6f}秒")
    print(f"   元组创建时间: {tuple_time:.6f}秒")
    print(f"   元组快 {list_time/tuple_time:.2f} 倍")

def dict_vs_set():
    """字典和集合的内部实现"""
    
    print("\nQ6: 字典和集合的内部实现原理是什么？")
    print("A6: 都基于哈希表实现：")
    
    print("   字典(dict):")
    print("   • 键值对存储，键必须可哈希")
    print("   • 使用开放地址法解决哈希冲突")
    print("   • Python 3.7+保持插入顺序")
    print("   • 平均O(1)查找、插入、删除")
    
    print("\n   集合(set):")
    print("   • 只存储键，值为空")
    print("   • 自动去重，元素必须可哈希")
    print("   • 支持集合运算(并集、交集、差集)")
    
    # 哈希演示
    print("\n   哈希演示:")
    hashable_types = [42, "string", (1, 2, 3)]
    non_hashable_types = [[1, 2], {"key": "value"}]
    
    print("   可哈希类型:")
    for item in hashable_types:
        print(f"     {item} -> hash({hash(item)})")
    
    print("   不可哈希类型:")
    for item in non_hashable_types:
        try:
            hash(item)
        except TypeError as e:
            print(f"     {item} -> {e}")

# 运行数据类型题目
data_types_questions()
list_vs_tuple()
dict_vs_set()

# ============================================================================
# 3. 函数和作用域面试题
# ============================================================================
print("\n\n🔧 3. 函数和作用域面试题")
print("-" * 50)

def scope_questions():
    """作用域相关面试题"""
    
    print("Q7: 解释Python的LEGB规则")
    print("A7: LEGB是Python变量查找顺序：")
    
    legb_rules = [
        "L (Local) - 本地作用域",
        "E (Enclosing) - 闭包作用域", 
        "G (Global) - 全局作用域",
        "B (Built-in) - 内置作用域"
    ]
    
    for rule in legb_rules:
        print(f"   • {rule}")
    
    # LEGB演示
    print("\n   LEGB演示:")
    
    x = "global"  # Global
    
    def outer_func():
        x = "enclosing"  # Enclosing
        
        def inner_func():
            x = "local"  # Local
            print(f"     内部函数中的x: {x}")
            
            # 使用内置函数
            print(f"     len函数来自: {len.__module__ or 'built-in'}")
        
        inner_func()
        print(f"     外部函数中的x: {x}")
    
    outer_func()
    print(f"     全局作用域中的x: {x}")

def closure_questions():
    """闭包相关面试题"""
    
    print("\nQ8: 什么是闭包？有什么用途？")
    print("A8: 闭包是能够访问外部函数变量的内部函数")
    
    # 闭包示例
    def create_multiplier(factor):
        """创建乘法器的工厂函数"""
        def multiplier(x):
            return x * factor  # 访问外部变量factor
        return multiplier
    
    double = create_multiplier(2)
    triple = create_multiplier(3)
    
    print(f"   double(5) = {double(5)}")
    print(f"   triple(5) = {triple(5)}")
    
    # 检查闭包
    print(f"   double的自由变量: {double.__code__.co_freevars}")
    print(f"   double的闭包: {double.__closure__}")
    print(f"   闭包中的值: {double.__closure__[0].cell_contents}")
    
    # 闭包的常见陷阱
    print("\n   闭包常见陷阱:")
    
    # 错误的实现
    functions = []
    for i in range(3):
        functions.append(lambda x: x * i)  # 陷阱：i是后期绑定
    
    print("   错误实现的结果:")
    for j, func in enumerate(functions):
        print(f"     functions[{j}](10) = {func(10)}")  # 都是20
    
    # 正确的实现
    functions_correct = []
    for i in range(3):
        functions_correct.append(lambda x, i=i: x * i)  # 默认参数提前绑定
    
    print("   正确实现的结果:")
    for j, func in enumerate(functions_correct):
        print(f"     functions[{j}](10) = {func(10)}")

def decorator_questions():
    """装饰器相关面试题"""
    
    print("\nQ9: 装饰器的工作原理是什么？如何实现带参数的装饰器？")
    print("A9: 装饰器是修改函数行为的函数")
    
    # 基础装饰器
    def timing_decorator(func):
        """计时装饰器"""
        import time
        import functools
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()
            print(f"     {func.__name__} 执行时间: {end - start:.6f}秒")
            return result
        return wrapper
    
    @timing_decorator
    def slow_function():
        import time
        time.sleep(0.1)
        return "完成"
    
    print("   基础装饰器演示:")
    result = slow_function()
    
    # 带参数的装饰器
    def repeat(times):
        """重复执行装饰器工厂"""
        def decorator(func):
            import functools
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                results = []
                for _ in range(times):
                    results.append(func(*args, **kwargs))
                return results
            return wrapper
        return decorator
    
    @repeat(3)
    def greet(name):
        return f"Hello, {name}!"
    
    print("\n   带参数装饰器演示:")
    results = greet("Python")
    for i, result in enumerate(results, 1):
        print(f"     第{i}次: {result}")
    
    # 类装饰器
    class CountCalls:
        """计数装饰器类"""
        def __init__(self, func):
            self.func = func
            self.count = 0
        
        def __call__(self, *args, **kwargs):
            self.count += 1
            print(f"     {self.func.__name__} 被调用第 {self.count} 次")
            return self.func(*args, **kwargs)
    
    @CountCalls
    def say_hello():
        return "Hello!"
    
    print("\n   类装饰器演示:")
    say_hello()
    say_hello()

# 运行函数和作用域题目
scope_questions()
closure_questions()
decorator_questions()

# ============================================================================
# 4. 迭代器和生成器面试题
# ============================================================================
print("\n\n🔄 4. 迭代器和生成器面试题")
print("-" * 50)

def iterator_questions():
    """迭代器相关面试题"""
    
    print("Q10: 迭代器协议是什么？如何实现自定义迭代器？")
    print("A10: 迭代器协议包含__iter__()和__next__()方法")
    
    # 自定义迭代器
    class CountDown:
        """倒计时迭代器"""
        def __init__(self, start):
            self.start = start
        
        def __iter__(self):
            return self
        
        def __next__(self):
            if self.start <= 0:
                raise StopIteration
            self.start -= 1
            return self.start + 1
    
    print("   自定义迭代器演示:")
    countdown = CountDown(5)
    print("     ", end="")
    for num in countdown:
        print(num, end=" ")
    print()
    
    # 可迭代对象 vs 迭代器
    print("\n   可迭代对象 vs 迭代器:")
    print("   • 可迭代对象: 实现__iter__()方法")
    print("   • 迭代器: 实现__iter__()和__next__()方法")
    
    my_list = [1, 2, 3]
    my_iter = iter(my_list)
    
    print(f"   列表是可迭代的: {hasattr(my_list, '__iter__')}")
    print(f"   列表是迭代器: {hasattr(my_list, '__next__')}")
    print(f"   iter(list)是迭代器: {hasattr(my_iter, '__next__')}")

def generator_questions():
    """生成器相关面试题"""
    
    print("\nQ11: 生成器和普通函数有什么区别？有什么优势？")
    print("A11: 生成器使用yield关键字，具有惰性求值特性")
    
    # 普通函数 vs 生成器
    def normal_function(n):
        """普通函数返回列表"""
        result = []
        for i in range(n):
            result.append(i ** 2)
        return result
    
    def generator_function(n):
        """生成器函数"""
        for i in range(n):
            yield i ** 2
    
    print("   内存使用对比:")
    import sys
    
    normal_result = normal_function(1000)
    generator_result = generator_function(1000)
    
    print(f"   普通函数结果大小: {sys.getsizeof(normal_result)} bytes")
    print(f"   生成器对象大小: {sys.getsizeof(generator_result)} bytes")
    
    # 生成器表达式
    print("\n   生成器表达式:")
    squares_gen = (x**2 for x in range(5))
    squares_list = [x**2 for x in range(5)]
    
    print(f"   生成器表达式: {squares_gen}")
    print(f"   列表推导式: {squares_list}")
    print(f"   生成器大小: {sys.getsizeof(squares_gen)} bytes")
    print(f"   列表大小: {sys.getsizeof(squares_list)} bytes")
    
    # 协程式生成器
    print("\n   协程式生成器:")
    
    def coroutine_example():
        """协程式生成器示例"""
        print("     协程启动")
        while True:
            value = yield
            if value is None:
                break
            print(f"     接收到: {value}")
        print("     协程结束")
    
    coro = coroutine_example()
    next(coro)  # 启动协程
    coro.send("Hello")
    coro.send("World")
    coro.send(None)  # 结束协程

def itertools_questions():
    """itertools模块面试题"""
    
    print("\nQ12: itertools模块有哪些常用函数？")
    print("A12: itertools提供了高效的迭代器工具")
    
    # 无限迭代器
    print("   无限迭代器:")
    count_iter = itertools.count(10, 2)
    print(f"   count(10, 2)的前5个: {list(itertools.islice(count_iter, 5))}")
    
    cycle_iter = itertools.cycle(['A', 'B', 'C'])
    print(f"   cycle(['A','B','C'])的前7个: {list(itertools.islice(cycle_iter, 7))}")
    
    # 组合迭代器
    print("\n   组合迭代器:")
    data = ['A', 'B', 'C']
    print(f"   原数据: {data}")
    print(f"   排列: {list(itertools.permutations(data, 2))}")
    print(f"   组合: {list(itertools.combinations(data, 2))}")
    print(f"   笛卡尔积: {list(itertools.product(data, repeat=2))}")
    
    # 筛选迭代器
    print("\n   筛选迭代器:")
    numbers = range(10)
    
    def is_even(x):
        return x % 2 == 0
    
    print(f"   原数据: {list(numbers)}")
    print(f"   filter(偶数): {list(filter(is_even, numbers))}")
    print(f"   itertools.filterfalse(奇数): {list(itertools.filterfalse(is_even, numbers))}")
    print(f"   itertools.takewhile(<5): {list(itertools.takewhile(lambda x: x < 5, numbers))}")

# 运行迭代器和生成器题目
iterator_questions()
generator_questions()
itertools_questions()

# ============================================================================
# 5. 异常处理面试题
# ============================================================================
print("\n\n⚠️  5. 异常处理面试题")
print("-" * 50)

def exception_questions():
    """异常处理相关面试题"""
    
    print("Q13: Python异常处理的最佳实践是什么？")
    print("A13: 异常处理应该具体、准确、有意义")
    
    # 异常处理最佳实践
    print("   最佳实践示例:")
    
    def good_exception_handling(filename):
        """良好的异常处理示例"""
        try:
            with open(filename, 'r') as file:
                content = file.read()
                return content.strip()
        except FileNotFoundError:
            print(f"     错误: 文件 {filename} 不存在")
            return None
        except PermissionError:
            print(f"     错误: 没有权限读取文件 {filename}")
            return None
        except UnicodeDecodeError:
            print(f"     错误: 文件 {filename} 编码格式不支持")
            return None
        except Exception as e:
            print(f"     未知错误: {e}")
            return None
    
    # 测试异常处理
    result = good_exception_handling("nonexistent_file.txt")
    
    # 异常链
    print("\n   异常链 (Exception Chaining):")
    
    def divide_by_zero_handler(x, y):
        try:
            return x / y
        except ZeroDivisionError as e:
            raise ValueError("除法运算参数无效") from e
    
    try:
        divide_by_zero_handler(10, 0)
    except ValueError as e:
        print(f"     捕获的异常: {e}")
        print(f"     原始异常: {e.__cause__}")

def custom_exceptions():
    """自定义异常"""
    
    print("\nQ14: 如何创建和使用自定义异常？")
    print("A14: 继承Exception类或其子类")
    
    # 自定义异常层次
    class BusinessError(Exception):
        """业务异常基类"""
        pass
    
    class ValidationError(BusinessError):
        """验证错误"""
        def __init__(self, field, message):
            self.field = field
            self.message = message
            super().__init__(f"验证失败 - {field}: {message}")
    
    class AuthenticationError(BusinessError):
        """认证错误"""
        pass
    
    class AuthorizationError(BusinessError):
        """授权错误"""
        pass
    
    # 使用自定义异常
    def validate_email(email):
        if '@' not in email:
            raise ValidationError('email', '邮箱格式不正确')
        return True
    
    def authenticate_user(username, password):
        if username != 'admin' or password != 'secret':
            raise AuthenticationError('用户名或密码错误')
        return True
    
    print("   自定义异常演示:")
    
    try:
        validate_email('invalid-email')
    except ValidationError as e:
        print(f"     验证错误: {e}")
        print(f"     错误字段: {e.field}")
        print(f"     错误消息: {e.message}")
    
    try:
        authenticate_user('user', 'wrong')
    except AuthenticationError as e:
        print(f"     认证错误: {e}")

def context_manager_exceptions():
    """上下文管理器中的异常处理"""
    
    print("\nQ15: 上下文管理器如何处理异常？")
    print("A15: __exit__方法的返回值决定是否抑制异常")
    
    class ExceptionHandler:
        """异常处理上下文管理器"""
        
        def __init__(self, suppress_exceptions=False):
            self.suppress_exceptions = suppress_exceptions
        
        def __enter__(self):
            print("     进入上下文")
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            if exc_type is not None:
                print(f"     捕获异常: {exc_type.__name__}: {exc_val}")
                if self.suppress_exceptions:
                    print("     抑制异常")
                    return True  # 抑制异常
                else:
                    print("     传播异常")
                    return False  # 传播异常
            print("     正常退出上下文")
            return False
    
    print("   不抑制异常:")
    try:
        with ExceptionHandler(suppress_exceptions=False):
            raise ValueError("测试异常")
    except ValueError as e:
        print(f"     外部捕获: {e}")
    
    print("\n   抑制异常:")
    with ExceptionHandler(suppress_exceptions=True):
        raise ValueError("被抑制的异常")
    print("     程序继续执行")

# 运行异常处理题目
exception_questions()
custom_exceptions()
context_manager_exceptions()

# ============================================================================
# 6. 深拷贝和浅拷贝面试题
# ============================================================================
print("\n\n📋 6. 深拷贝和浅拷贝面试题")
print("-" * 50)

def copy_questions():
    """拷贝相关面试题"""
    
    print("Q16: 解释深拷贝和浅拷贝的区别")
    print("A16: 浅拷贝只复制引用，深拷贝递归复制所有嵌套对象")
    
    # 原始数据
    original = [[1, 2, 3], [4, 5, 6]]
    
    # 浅拷贝
    shallow_copy = copy.copy(original)
    # 也可以使用: shallow_copy = original.copy() 或 shallow_copy = original[:]
    
    # 深拷贝
    deep_copy = copy.deepcopy(original)
    
    print("   原始数据修改前:")
    print(f"     original: {original}")
    print(f"     shallow_copy: {shallow_copy}")
    print(f"     deep_copy: {deep_copy}")
    
    # 修改嵌套对象
    original[0][0] = 999
    
    print("\n   修改original[0][0] = 999后:")
    print(f"     original: {original}")
    print(f"     shallow_copy: {shallow_copy}")  # 受影响
    print(f"     deep_copy: {deep_copy}")       # 不受影响
    
    # ID比较
    print("\n   对象ID比较:")
    print(f"     original is shallow_copy: {original is shallow_copy}")
    print(f"     original[0] is shallow_copy[0]: {original[0] is shallow_copy[0]}")
    print(f"     original[0] is deep_copy[0]: {original[0] is deep_copy[0]}")

def copy_with_mutable_default():
    """可变默认参数陷阱"""
    
    print("\nQ17: 可变默认参数有什么问题？如何避免？")
    print("A17: 可变对象作为默认参数会在函数调用间共享")
    
    # 错误的实现
    def bad_function(item, target_list=[]):
        target_list.append(item)
        return target_list
    
    print("   错误实现的行为:")
    result1 = bad_function("first")
    result2 = bad_function("second")
    print(f"     第一次调用: {result1}")
    print(f"     第二次调用: {result2}")
    print(f"     两次结果相同: {result1 is result2}")
    
    # 正确的实现
    def good_function(item, target_list=None):
        if target_list is None:
            target_list = []
        target_list.append(item)
        return target_list
    
    print("\n   正确实现的行为:")
    result3 = good_function("first")
    result4 = good_function("second")
    print(f"     第一次调用: {result3}")
    print(f"     第二次调用: {result4}")
    print(f"     两次结果相同: {result3 is result4}")
    
    # 检查默认参数
    print("\n   默认参数对象检查:")
    print(f"     bad_function默认参数: {bad_function.__defaults__}")
    print(f"     good_function默认参数: {good_function.__defaults__}")

# 运行拷贝相关题目
copy_questions()
copy_with_mutable_default()

# ============================================================================
# 7. 综合编程题
# ============================================================================
print("\n\n💻 7. 综合编程题")
print("-" * 50)

def coding_challenges():
    """编程挑战题"""
    
    print("Q18: 实现一个LRU缓存")
    print("A18: 使用有序字典实现LRU(最近最少使用)缓存")
    
    from collections import OrderedDict
    
    class LRUCache:
        """LRU缓存实现"""
        
        def __init__(self, capacity):
            self.capacity = capacity
            self.cache = OrderedDict()
        
        def get(self, key):
            if key in self.cache:
                # 移动到末尾(最近使用)
                self.cache.move_to_end(key)
                return self.cache[key]
            return -1
        
        def put(self, key, value):
            if key in self.cache:
                # 更新值并移动到末尾
                self.cache[key] = value
                self.cache.move_to_end(key)
            else:
                # 新增项
                if len(self.cache) >= self.capacity:
                    # 删除最久未使用的项(头部)
                    self.cache.popitem(last=False)
                self.cache[key] = value
        
        def __str__(self):
            return str(dict(self.cache))
    
    # 测试LRU缓存
    print("   LRU缓存测试:")
    lru = LRUCache(3)
    
    operations = [
        ("put", 1, "A"),
        ("put", 2, "B"),
        ("put", 3, "C"),
        ("get", 2, None),
        ("put", 4, "D"),  # 应该移除键1
        ("get", 1, None),
        ("get", 3, None),
        ("get", 4, None)
    ]
    
    for operation in operations:
        if operation[0] == "put":
            lru.put(operation[1], operation[2])
            print(f"     put({operation[1]}, {operation[2]}) -> {lru}")
        else:
            result = lru.get(operation[1])
            print(f"     get({operation[1]}) -> {result}, cache: {lru}")

def functional_programming():
    """函数式编程题目"""
    
    print("\nQ19: 使用函数式编程计算阶乘和斐波那契数列")
    print("A19: 使用递归、reduce、生成器等方法")
    
    # 阶乘实现
    def factorial_recursive(n):
        """递归实现阶乘"""
        return 1 if n <= 1 else n * factorial_recursive(n - 1)
    
    def factorial_reduce(n):
        """使用reduce实现阶乘"""
        from functools import reduce
        import operator
        return reduce(operator.mul, range(1, n + 1), 1)
    
    # 斐波那契实现
    def fibonacci_generator():
        """生成器实现斐波那契数列"""
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b
    
    def fibonacci_memoized(n, memo={}):
        """记忆化斐波那契"""
        if n in memo:
            return memo[n]
        if n <= 1:
            return n
        memo[n] = fibonacci_memoized(n-1, memo) + fibonacci_memoized(n-2, memo)
        return memo[n]
    
    print("   阶乘计算:")
    n = 5
    print(f"     {n}! (递归) = {factorial_recursive(n)}")
    print(f"     {n}! (reduce) = {factorial_reduce(n)}")
    
    print("\n   斐波那契数列:")
    fib_gen = fibonacci_generator()
    fib_sequence = [next(fib_gen) for _ in range(10)]
    print(f"     前10项 (生成器): {fib_sequence}")
    print(f"     第20项 (记忆化): {fibonacci_memoized(20)}")

def design_pattern_singleton():
    """单例模式实现"""
    
    print("\nQ20: 实现线程安全的单例模式")
    print("A20: 使用多种方法实现单例模式")
    
    # 方法1: 装饰器实现
    def singleton(cls):
        instances = {}
        def get_instance(*args, **kwargs):
            if cls not in instances:
                instances[cls] = cls(*args, **kwargs)
            return instances[cls]
        return get_instance
    
    @singleton
    class DecoratorSingleton:
        def __init__(self, value):
            self.value = value
    
    # 方法2: 元类实现
    class SingletonMeta(type):
        _instances = {}
        
        def __call__(cls, *args, **kwargs):
            if cls not in cls._instances:
                cls._instances[cls] = super().__call__(*args, **kwargs)
            return cls._instances[cls]
    
    class MetaclassSingleton(metaclass=SingletonMeta):
        def __init__(self, value):
            self.value = value
    
    # 方法3: __new__方法实现
    class NewSingleton:
        _instance = None
        
        def __new__(cls, *args, **kwargs):
            if not cls._instance:
                cls._instance = super().__new__(cls)
            return cls._instance
        
        def __init__(self, value):
            if not hasattr(self, 'initialized'):
                self.value = value
                self.initialized = True
    
    print("   单例模式测试:")
    
    # 测试装饰器单例
    s1 = DecoratorSingleton("test1")
    s2 = DecoratorSingleton("test2")
    print(f"     装饰器单例: {s1 is s2}, 值: {s1.value}")
    
    # 测试元类单例
    m1 = MetaclassSingleton("test1")
    m2 = MetaclassSingleton("test2") 
    print(f"     元类单例: {m1 is m2}, 值: {m1.value}")
    
    # 测试__new__单例
    n1 = NewSingleton("test1")
    n2 = NewSingleton("test2")
    print(f"     __new__单例: {n1 is n2}, 值: {n1.value}")

# 运行综合编程题
coding_challenges()
functional_programming()
design_pattern_singleton()

# ============================================================================
# 8. 面试技巧总结
# ============================================================================
print("\n\n🎯 8. Python基础面试技巧总结")
print("-" * 50)

def interview_tips():
    """面试技巧和建议"""
    
    print("🏆 Python基础面试要点:")
    
    key_topics = [
        "数据类型的特性和使用场景",
        "函数和作用域的深入理解",
        "迭代器和生成器的原理和应用",
        "异常处理的最佳实践",
        "深拷贝和浅拷贝的区别",
        "装饰器和闭包的实现原理",
        "常见算法和数据结构的实现",
        "设计模式的Python实现"
    ]
    
    for topic in key_topics:
        print(f"  ✓ {topic}")
    
    print("\n💡 回答技巧:")
    
    answer_tips = [
        "先给出简洁的答案，再详细解释",
        "提供具体的代码示例",
        "讨论优缺点和适用场景",
        "展示对性能和内存的关注",
        "准备相关的扩展问题",
        "承认知识边界，表达学习意愿"
    ]
    
    for tip in answer_tips:
        print(f"  💡 {tip}")
    
    print("\n🔥 高频基础考点:")
    
    hot_topics = [
        "列表、元组、字典的区别和选择",
        "可变和不可变类型的影响",
        "装饰器的多种实现方式",
        "生成器相比列表的优势",
        "异常处理的层次和策略",
        "作用域和变量查找规则",
        "深拷贝浅拷贝的应用场景",
        "函数式编程特性的使用"
    ]
    
    for topic in hot_topics:
        print(f"  🔥 {topic}")

# 运行面试技巧总结
interview_tips()

print("\n" + "="*70)
print("🎉 Python基础面试题集合完成！")
print("="*70)

print("\n🎯 学习建议:")
learning_tips = [
    "多写代码，理论结合实践",
    "阅读优秀的开源代码",
    "关注Python社区和PEP文档",
    "练习解释复杂概念的能力",
    "准备不同难度的代码示例",
    "了解面试官可能的追问方向"
]

for tip in learning_tips:
    print(f"  🎯 {tip}")

print("\n💪 准备充分，面试必胜！")
