#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 变量和数据类型

本文件介绍Python中的变量定义、基本数据类型和类型转换
"""

print("="*50)
print("Python3 变量和数据类型教程")
print("="*50)

# 1. 变量定义
print("\n1. 变量定义")
print("-" * 20)

# Python是动态类型语言，不需要声明变量类型
name = "张三"
age = 25
height = 175.5
is_student = True

print(f"姓名: {name}")
print(f"年龄: {age}")
print(f"身高: {height}")
print(f"是否为学生: {is_student}")

# 2. 基本数据类型
print("\n2. 基本数据类型")
print("-" * 20)

# 整数 (int)
integer_var = 42
print(f"整数: {integer_var}, 类型: {type(integer_var)}")

# 浮点数 (float)
float_var = 3.14159
print(f"浮点数: {float_var}, 类型: {type(float_var)}")

# 字符串 (str)
string_var = "Hello, Python!"
print(f"字符串: {string_var}, 类型: {type(string_var)}")

# 布尔值 (bool)
bool_var = True
print(f"布尔值: {bool_var}, 类型: {type(bool_var)}")

# 空值 (NoneType)
none_var = None
print(f"空值: {none_var}, 类型: {type(none_var)}")

# 3. 字符串操作
print("\n3. 字符串操作")
print("-" * 20)

# 字符串拼接
first_name = "李"
last_name = "明"
full_name = first_name + last_name
print(f"姓名拼接: {full_name}")

# f-string格式化 (Python 3.6+新特性)
score = 95.5
print(f"成绩: {score:.1f}分")

# 字符串方法
text = "  Python编程很有趣  "
print(f"原始字符串: '{text}'")
print(f"去除空格: '{text.strip()}'")
print(f"转大写: '{text.upper()}'")
print(f"转小写: '{text.lower()}'")
print(f"替换: '{text.replace('Python', 'Java')}'")

# 4. 类型转换
print("\n4. 类型转换")
print("-" * 20)

# 数字转字符串
num = 123
str_num = str(num)
print(f"数字转字符串: {num} -> '{str_num}'")

# 字符串转数字
str_value = "456"
int_value = int(str_value)
float_value = float(str_value)
print(f"字符串转整数: '{str_value}' -> {int_value}")
print(f"字符串转浮点数: '{str_value}' -> {float_value}")

# 布尔值转换
print(f"数字转布尔: {bool(0)}, {bool(1)}, {bool(-1)}")
print(f"字符串转布尔: {bool('')}, {bool('Hello')}")

# 5. 输入和输出
print("\n5. 输入和输出")
print("-" * 20)

print("使用print()函数输出信息")
print("多个", "参数", "可以", "用逗号分隔", sep="-")
print("默认换行", end="")
print(" -> 不换行输出")

# 输入示例（注释掉，避免阻塞自动运行）
# user_input = input("请输入您的名字: ")
# print(f"您好, {user_input}!")

# 6. 变量命名规则
print("\n6. 变量命名规则")
print("-" * 20)

# 正确的命名
student_name = "王五"      # 下划线分隔
studentAge = 20           # 驼峰命名
CONSTANT_VALUE = 100      # 常量用大写

print("正确的变量命名:")
print(f"student_name: {student_name}")
print(f"studentAge: {studentAge}")
print(f"CONSTANT_VALUE: {CONSTANT_VALUE}")

# 7. Python3新特性示例
print("\n7. Python3新特性")
print("-" * 20)

# 类型注解 (Python 3.5+)
def greet(name: str, age: int) -> str:
    """带类型注解的函数"""
    return f"你好, {name}! 你今年{age}岁了。"

result = greet("小明", 18)
print(f"类型注解示例: {result}")

# 海象运算符 (Python 3.8+)
numbers = [1, 2, 3, 4, 5]
if (n := len(numbers)) > 3:
    print(f"海象运算符示例: 列表长度为 {n}")

# 8. 实践练习
print("\n8. 实践练习")
print("-" * 20)

# 练习1: 计算圆的面积
radius = 5
pi = 3.14159
area = pi * radius ** 2
print(f"半径为 {radius} 的圆的面积: {area:.2f}")

# 练习2: 温度转换
celsius = 25
fahrenheit = celsius * 9/5 + 32
print(f"摄氏度 {celsius}°C = 华氏度 {fahrenheit}°F")

# 练习3: 字符串操作综合
sentence = "Python是一门优秀的编程语言"
print(f"原句: {sentence}")
print(f"句子长度: {len(sentence)}")
print(f"单词列表: {sentence.split('是')}")
print(f"是否包含'Python': {'Python' in sentence}")

print("\n" + "="*50)
print("变量和数据类型教程完成！")
print("="*50)
