#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 函数

本文件介绍Python中的函数定义、参数传递、返回值、作用域、
装饰器、Lambda函数等高级特性
"""

print("="*50)
print("Python3 函数教程")
print("="*50)

# 1. 基本函数定义
print("\n1. 基本函数定义")
print("-" * 30)

def greet():
    """简单的问候函数"""
    print("你好，欢迎学习Python！")

# 调用函数
greet()

def greet_with_name(name):
    """带参数的问候函数"""
    print(f"你好，{name}！")

greet_with_name("小明")

# 2. 函数参数
print("\n2. 函数参数")
print("-" * 30)

# 位置参数
def add(a, b):
    """两数相加"""
    return a + b

result = add(3, 5)
print(f"add(3, 5) = {result}")

# 默认参数
def greet_with_title(name, title="同学"):
    """带默认参数的问候函数"""
    return f"你好，{title} {name}！"

print(greet_with_title("张三"))
print(greet_with_title("李老师", "老师"))

# 关键字参数
def introduce(name, age, city="北京"):
    """自我介绍函数"""
    return f"我叫{name}，今年{age}岁，来自{city}"

print(introduce("王五", 25))
print(introduce(age=22, name="小红", city="上海"))

# 可变位置参数 (*args)
def sum_all(*numbers):
    """计算所有数字的和"""
    total = 0
    for num in numbers:
        total += num
    return total

print(f"sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")
print(f"sum_all(10, 20) = {sum_all(10, 20)}")

# 可变关键字参数 (**kwargs)
def print_info(**info):
    """打印信息字典"""
    for key, value in info.items():
        print(f"{key}: {value}")

print("\n个人信息:")
print_info(姓名="赵六", 年龄=28, 职业="程序员", 爱好="编程")

# 混合参数
def complex_function(required, default="默认值", *args, **kwargs):
    """演示混合参数的函数"""
    print(f"必需参数: {required}")
    print(f"默认参数: {default}")
    print(f"可变位置参数: {args}")
    print(f"可变关键字参数: {kwargs}")

print("\n混合参数示例:")
complex_function("必须的", "自定义默认值", 1, 2, 3, name="测试", value=100)

# 3. 返回值
print("\n3. 返回值")
print("-" * 30)

# 单个返回值
def square(x):
    """计算平方"""
    return x ** 2

print(f"square(4) = {square(4)}")

# 多个返回值
def divide_with_remainder(a, b):
    """除法运算，返回商和余数"""
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide_with_remainder(17, 5)
print(f"17 ÷ 5 = {q} 余 {r}")

# 返回元组可以用解包方式接收
result_tuple = divide_with_remainder(20, 3)
print(f"20 ÷ 3 的结果: {result_tuple}")

# 没有显式return语句的函数返回None
def no_return():
    """没有返回值的函数"""
    print("这个函数没有返回值")

result = no_return()
print(f"no_return()的返回值: {result}")

# 4. 作用域和LEGB规则
print("\n4. 作用域和LEGB规则")
print("-" * 30)

# 全局变量
global_var = "我是全局变量"

def scope_demo():
    """作用域演示"""
    # 局部变量
    local_var = "我是局部变量"
    
    # 访问全局变量
    print(f"函数内访问全局变量: {global_var}")
    print(f"局部变量: {local_var}")
    
    # 内嵌函数演示
    def inner_function():
        # 嵌套作用域变量
        nonlocal local_var  # 使用nonlocal修改外层函数的局部变量
        local_var = "被内嵌函数修改的局部变量"
        
        # 内嵌函数的局部变量
        inner_var = "我是内嵌函数的局部变量"
        print(f"内嵌函数: {inner_var}")
    
    inner_function()
    print(f"外层函数，修改后的局部变量: {local_var}")

scope_demo()

# 使用global关键字修改全局变量
original_global = global_var
def modify_global():
    global global_var
    global_var = "全局变量被函数修改了"

print(f"修改前的全局变量: {original_global}")
modify_global()
print(f"修改后的全局变量: {global_var}")

# 5. 高阶函数
print("\n5. 高阶函数")
print("-" * 30)

# 函数作为参数
def apply_operation(x, y, operation):
    """将操作函数应用到两个数上"""
    return operation(x, y)

def multiply(a, b):
    return a * b

def subtract(a, b):
    return a - b

print(f"apply_operation(10, 3, multiply) = {apply_operation(10, 3, multiply)}")
print(f"apply_operation(10, 3, subtract) = {apply_operation(10, 3, subtract)}")

# 函数作为返回值
def create_multiplier(factor):
    """创建一个乘法器函数"""
    def multiplier(x):
        return x * factor
    return multiplier

double = create_multiplier(2)
triple = create_multiplier(3)

print(f"double(5) = {double(5)}")
print(f"triple(4) = {triple(4)}")

# 6. Lambda函数（匿名函数）
print("\n6. Lambda函数")
print("-" * 30)

# 基本lambda函数
square_lambda = lambda x: x ** 2
print(f"lambda平方函数: square_lambda(6) = {square_lambda(6)}")

# lambda用于高阶函数
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(f"使用lambda和map: {numbers} -> {squared_numbers}")

# filter与lambda
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"过滤偶数: {even_numbers}")

# sorted与lambda
students = [("张三", 85), ("李四", 92), ("王五", 78)]
sorted_by_score = sorted(students, key=lambda student: student[1])
print(f"按成绩排序: {sorted_by_score}")

# 7. 装饰器基础
print("\n7. 装饰器基础")
print("-" * 30)

# 简单装饰器
def timer_decorator(func):
    """计时装饰器"""
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"函数 {func.__name__} 执行时间: {end_time - start_time:.4f}秒")
        return result
    return wrapper

@timer_decorator
def slow_function():
    """一个慢函数演示"""
    import time
    time.sleep(0.1)  # 模拟耗时操作
    return "任务完成"

result = slow_function()
print(f"函数返回值: {result}")

# 带参数的装饰器
def repeat(times):
    """重复执行装饰器"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(times):
                print(f"第{i+1}次执行:")
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hello(name):
    print(f"你好, {name}!")

say_hello("Python")

# 8. 递归函数
print("\n8. 递归函数")
print("-" * 30)

def factorial(n):
    """计算阶乘的递归函数"""
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"5的阶乘: {factorial(5)}")

def fibonacci(n):
    """斐波那契数列递归实现"""
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print("斐波那契数列前8项:")
for i in range(8):
    print(f"fib({i}) = {fibonacci(i)}")

# 9. 生成器函数
print("\n9. 生成器函数")
print("-" * 30)

def number_generator(max_num):
    """数字生成器"""
    num = 0
    while num < max_num:
        yield num
        num += 1

# 使用生成器
print("生成器示例:")
for num in number_generator(5):
    print(f"生成的数字: {num}")

# 生成器表达式
squares_gen = (x**2 for x in range(5))
print(f"生成器表达式结果: {list(squares_gen)}")

# 10. 函数注解（类型提示）
print("\n10. 函数注解")
print("-" * 30)

def annotated_function(name: str, age: int, height: float = 170.0) -> str:
    """带类型注解的函数"""
    return f"{name}今年{age}岁，身高{height}cm"

result = annotated_function("小明", 20, 175.5)
print(f"注解函数结果: {result}")

# 查看函数注解
print(f"函数注解信息: {annotated_function.__annotations__}")

# 11. 实践练习
print("\n11. 实践练习")
print("-" * 40)

# 练习1: 计算器函数
def calculator(a, b, operation='+'):
    """简单计算器"""
    operations = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else "除数不能为零"
    }
    
    if operation in operations:
        return operations[operation](a, b)
    else:
        return "不支持的运算符"

print("计算器测试:")
print(f"10 + 5 = {calculator(10, 5, '+')}")
print(f"10 - 5 = {calculator(10, 5, '-')}")
print(f"10 * 5 = {calculator(10, 5, '*')}")
print(f"10 / 5 = {calculator(10, 5, '/')}")

# 练习2: 文本分析函数
def analyze_text(text):
    """分析文本的各种统计信息"""
    words = text.split()
    
    return {
        '字符数': len(text),
        '单词数': len(words),
        '最长单词': max(words, key=len) if words else '',
        '最短单词': min(words, key=len) if words else '',
        '平均单词长度': sum(len(word) for word in words) / len(words) if words else 0
    }

text_sample = "Python is a powerful programming language"
analysis = analyze_text(text_sample)
print(f"\n文本分析结果 ('{text_sample}'):")
for key, value in analysis.items():
    print(f"{key}: {value}")

# 练习3: 缓存装饰器（记忆化）
def memoize(func):
    """缓存装饰器，避免重复计算"""
    cache = {}
    
    def wrapper(*args):
        if args in cache:
            print(f"从缓存获取 {func.__name__}{args}")
            return cache[args]
        
        result = func(*args)
        cache[args] = result
        print(f"计算并缓存 {func.__name__}{args} = {result}")
        return result
    
    return wrapper

@memoize
def expensive_fibonacci(n):
    """使用缓存的斐波那契函数"""
    if n <= 1:
        return n
    return expensive_fibonacci(n - 1) + expensive_fibonacci(n - 2)

print(f"\n缓存斐波那契测试:")
print(f"fib(10) = {expensive_fibonacci(10)}")
print(f"fib(10) = {expensive_fibonacci(10)}")  # 第二次调用会使用缓存

# 练习4: 函数工厂
def create_validator(min_val, max_val):
    """创建数值验证器"""
    def validator(value):
        return min_val <= value <= max_val
    
    validator.min_val = min_val
    validator.max_val = max_val
    return validator

age_validator = create_validator(0, 150)
score_validator = create_validator(0, 100)

print(f"\n验证器测试:")
print(f"年龄25是否有效: {age_validator(25)}")
print(f"年龄200是否有效: {age_validator(200)}")
print(f"分数85是否有效: {score_validator(85)}")
print(f"分数120是否有效: {score_validator(120)}")

print("\n" + "="*50)
print("函数教程完成！")
print("="*50)
