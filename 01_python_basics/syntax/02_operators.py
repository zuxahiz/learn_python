#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 运算符

本文件介绍Python中的各种运算符：算术、比较、逻辑、赋值、成员、身份运算符
"""

print("="*50)
print("Python3 运算符教程")
print("="*50)

# 1. 算术运算符
print("\n1. 算术运算符")
print("-" * 20)

a, b = 10, 3

print(f"a = {a}, b = {b}")
print(f"加法: a + b = {a + b}")
print(f"减法: a - b = {a - b}")
print(f"乘法: a * b = {a * b}")
print(f"除法: a / b = {a / b}")
print(f"整除: a // b = {a // b}")
print(f"取余: a % b = {a % b}")
print(f"幂运算: a ** b = {a ** b}")

# 2. 比较运算符
print("\n2. 比较运算符")
print("-" * 20)

x, y = 5, 8

print(f"x = {x}, y = {y}")
print(f"等于: x == y -> {x == y}")
print(f"不等于: x != y -> {x != y}")
print(f"大于: x > y -> {x > y}")
print(f"小于: x < y -> {x < y}")
print(f"大于等于: x >= y -> {x >= y}")
print(f"小于等于: x <= y -> {x <= y}")

# 3. 逻辑运算符
print("\n3. 逻辑运算符")
print("-" * 20)

p, q = True, False

print(f"p = {p}, q = {q}")
print(f"逻辑与: p and q -> {p and q}")
print(f"逻辑或: p or q -> {p or q}")
print(f"逻辑非: not p -> {not p}")

# 短路求值示例
print("\n短路求值示例:")
def func1():
    print("func1被调用")
    return True

def func2():
    print("func2被调用")
    return False

print("False and func1():", False and func1())  # func1不会被调用
print("True or func2():", True or func2())      # func2不会被调用

# 4. 赋值运算符
print("\n4. 赋值运算符")
print("-" * 20)

# 基本赋值
num = 10
print(f"基本赋值: num = {num}")

# 复合赋值运算符
num += 5    # 等价于 num = num + 5
print(f"加法赋值: num += 5 -> {num}")

num -= 3    # 等价于 num = num - 3
print(f"减法赋值: num -= 3 -> {num}")

num *= 2    # 等价于 num = num * 2
print(f"乘法赋值: num *= 2 -> {num}")

num /= 4    # 等价于 num = num / 4
print(f"除法赋值: num /= 4 -> {num}")

num //= 2   # 等价于 num = num // 2
print(f"整除赋值: num //= 2 -> {num}")

num %= 3    # 等价于 num = num % 3
print(f"取余赋值: num %= 3 -> {num}")

num **= 3   # 等价于 num = num ** 3
print(f"幂运算赋值: num **= 3 -> {num}")

# 5. 成员运算符
print("\n5. 成员运算符")
print("-" * 20)

fruits = ["苹果", "香蕉", "橙子"]
text = "Python编程"

print(f"水果列表: {fruits}")
print(f"'苹果' in fruits -> {'苹果' in fruits}")
print(f"'葡萄' in fruits -> {'葡萄' in fruits}")
print(f"'葡萄' not in fruits -> {'葡萄' not in fruits}")

print(f"\n文本: {text}")
print(f"'Python' in text -> {'Python' in text}")
print(f"'Java' not in text -> {'Java' not in text}")

# 6. 身份运算符
print("\n6. 身份运算符")
print("-" * 20)

list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1: {list1}, id: {id(list1)}")
print(f"list2: {list2}, id: {id(list2)}")
print(f"list3: {list3}, id: {id(list3)}")

print(f"list1 is list2 -> {list1 is list2}")    # False，不同对象
print(f"list1 is list3 -> {list1 is list3}")    # True，同一对象
print(f"list1 == list2 -> {list1 == list2}")    # True，内容相同
print(f"list1 is not list2 -> {list1 is not list2}")

# 小整数和字符串的特殊情况
a = 100
b = 100
print(f"\n小整数缓存: a = {a}, b = {b}")
print(f"a is b -> {a is b}")  # True，Python缓存小整数

str1 = "hello"
str2 = "hello"
print(f"字符串缓存: str1 = '{str1}', str2 = '{str2}'")
print(f"str1 is str2 -> {str1 is str2}")  # True，Python缓存字符串

# 7. 位运算符
print("\n7. 位运算符")
print("-" * 20)

x, y = 12, 7  # 二进制: 1100, 0111

print(f"x = {x} (二进制: {bin(x)})")
print(f"y = {y} (二进制: {bin(y)})")
print(f"按位与: x & y = {x & y} (二进制: {bin(x & y)})")
print(f"按位或: x | y = {x | y} (二进制: {bin(x | y)})")
print(f"按位异或: x ^ y = {x ^ y} (二进制: {bin(x ^ y)})")
print(f"按位取反: ~x = {~x} (二进制: {bin(~x)})")
print(f"左移: x << 1 = {x << 1} (二进制: {bin(x << 1)})")
print(f"右移: x >> 1 = {x >> 1} (二进制: {bin(x >> 1)})")

# 8. 运算符优先级
print("\n8. 运算符优先级")
print("-" * 20)

# 从高到低的优先级示例
result1 = 2 + 3 * 4        # 乘法优先于加法
result2 = (2 + 3) * 4      # 括号改变优先级
result3 = 2 ** 3 ** 2      # 幂运算是右结合的
result4 = 2 + 3 > 4 and 5 < 6  # 比较运算优先于逻辑运算

print(f"2 + 3 * 4 = {result1}")
print(f"(2 + 3) * 4 = {result2}")
print(f"2 ** 3 ** 2 = {result3} (等价于 2 ** (3 ** 2))")
print(f"2 + 3 > 4 and 5 < 6 = {result4}")

# 9. 三目运算符（条件表达式）
print("\n9. 三目运算符")
print("-" * 20)

age = 20
status = "成年人" if age >= 18 else "未成年人"
print(f"年龄: {age}, 状态: {status}")

# 更复杂的例子
score = 85
grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D"
print(f"分数: {score}, 等级: {grade}")

# 10. 运算符重载示例
print("\n10. 运算符重载示例")
print("-" * 20)

class Vector:
    """简单的二维向量类，演示运算符重载"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        """重载加法运算符"""
        return Vector(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        """重载字符串表示"""
        return f"Vector({self.x}, {self.y})"
    
    def __eq__(self, other):
        """重载相等运算符"""
        return self.x == other.x and self.y == other.y

v1 = Vector(1, 2)
v2 = Vector(3, 4)
v3 = v1 + v2  # 使用重载的加法运算符

print(f"v1 = {v1}")
print(f"v2 = {v2}")
print(f"v1 + v2 = {v3}")
print(f"v1 == v2 -> {v1 == v2}")

# 11. 实践练习
print("\n11. 实践练习")
print("-" * 20)

# 练习1: 判断闰年
year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"{year}年是闰年: {is_leap}")

# 练习2: 计算复利
principal = 1000    # 本金
rate = 0.05         # 年利率
time = 5            # 年数
amount = principal * (1 + rate) ** time
print(f"本金: {principal}, 利率: {rate:.1%}, 时间: {time}年")
print(f"复利计算结果: {amount:.2f}")

# 练习3: 位运算实用技巧
n = 15
print(f"\n位运算技巧示例 (n = {n}):")
print(f"判断奇偶: n & 1 = {n & 1} ({'奇数' if n & 1 else '偶数'})")
print(f"乘以2: n << 1 = {n << 1}")
print(f"除以2: n >> 1 = {n >> 1}")
print(f"交换最低位: n ^ 1 = {n ^ 1}")

print("\n" + "="*50)
print("运算符教程完成！")
print("="*50)
