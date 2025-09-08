#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 控制结构

本文件介绍Python中的控制结构：条件语句(if/elif/else)、循环语句(for/while)、
跳转语句(break/continue/pass)以及异常处理
"""

print("="*50)
print("Python3 控制结构教程")
print("="*50)

# 1. 条件语句 - if/elif/else
print("\n1. 条件语句 (if/elif/else)")
print("-" * 30)

# 基本if语句
score = 85
if score >= 60:
    print(f"分数{score}: 及格了！")

# if-else语句
age = 17
if age >= 18:
    print(f"年龄{age}: 已成年")
else:
    print(f"年龄{age}: 未成年")

# if-elif-else多分支
grade = 92
if grade >= 90:
    level = "优秀"
elif grade >= 80:
    level = "良好"
elif grade >= 70:
    level = "中等"
elif grade >= 60:
    level = "及格"
else:
    level = "不及格"

print(f"成绩{grade}分，等级：{level}")

# 嵌套if语句
weather = "晴天"
temperature = 25

if weather == "晴天":
    if temperature > 20:
        print("天气很好，适合出门！")
    else:
        print("天气晴朗但有点冷")
else:
    print("天气不太好")

# 2. for循环
print("\n2. for循环")
print("-" * 30)

# 遍历列表
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
print("水果列表:")
for fruit in fruits:
    print(f"  - {fruit}")

# 遍历字符串
word = "Python"
print(f"\n遍历字符串 '{word}':")
for char in word:
    print(f"字符: {char}")

# 使用range()函数
print("\n使用range():")
for i in range(5):
    print(f"数字: {i}")

print("\nrange(2, 8):")
for i in range(2, 8):
    print(f"数字: {i}")

print("\nrange(0, 10, 2):")
for i in range(0, 10, 2):
    print(f"偶数: {i}")

# enumerate()函数 - 获取索引和值
print("\n使用enumerate()获取索引:")
colors = ["红色", "绿色", "蓝色"]
for index, color in enumerate(colors):
    print(f"索引{index}: {color}")

# 遍历字典
print("\n遍历字典:")
student = {"姓名": "张三", "年龄": 20, "专业": "计算机科学"}
for key, value in student.items():
    print(f"{key}: {value}")

# 3. while循环
print("\n3. while循环")
print("-" * 30)

# 基本while循环
count = 0
print("计数到5:")
while count < 5:
    print(f"计数: {count}")
    count += 1

# while循环的实际应用：猜数字游戏
import random
target = random.randint(1, 10)
guess = 0
attempts = 0

print(f"\n简单猜数字游戏（目标数字：{target}）:")
while guess != target:
    attempts += 1
    # 在实际程序中，这里应该用input()获取用户输入
    # 这里为了演示，我们模拟几次猜测
    if attempts == 1:
        guess = 5
    elif attempts == 2:
        guess = target  # 第二次猜中
    
    if guess < target:
        print(f"第{attempts}次猜测：{guess}，太小了！")
    elif guess > target:
        print(f"第{attempts}次猜测：{guess}，太大了！")
    else:
        print(f"第{attempts}次猜测：{guess}，恭喜猜中了！")

# 4. break语句
print("\n4. break语句")
print("-" * 30)

# 在for循环中使用break
print("寻找第一个偶数:")
numbers = [1, 3, 5, 8, 9, 12, 15]
for num in numbers:
    print(f"检查数字: {num}")
    if num % 2 == 0:
        print(f"找到第一个偶数: {num}")
        break
else:
    print("没有找到偶数")

# 在while循环中使用break
print("\n无限循环的break:")
counter = 0
while True:
    print(f"循环次数: {counter}")
    counter += 1
    if counter >= 3:
        print("达到条件，退出循环")
        break

# 5. continue语句
print("\n5. continue语句")
print("-" * 30)

# 跳过某些值
print("打印1-10中的奇数:")
for i in range(1, 11):
    if i % 2 == 0:  # 如果是偶数，跳过
        continue
    print(f"奇数: {i}")

# 过滤列表
print("\n过滤负数:")
numbers = [-2, -1, 0, 1, 2, 3, -4, 5]
for num in numbers:
    if num <= 0:
        continue
    print(f"正数: {num}")

# 6. pass语句
print("\n6. pass语句")
print("-" * 30)

# pass作为占位符
def future_function():
    """这个函数将来会实现"""
    pass  # 占位符，保持语法完整

class FutureClass:
    """这个类将来会实现"""
    pass

# 在条件语句中使用pass
status = "pending"
if status == "completed":
    print("任务已完成")
elif status == "pending":
    pass  # 暂时不处理pending状态
else:
    print("未知状态")

print("pass语句演示完成（pass不产生任何输出）")

# 7. 循环的else子句
print("\n7. 循环的else子句")
print("-" * 30)

# for-else: 循环正常完成时执行else
print("搜索特定值:")
search_list = [1, 2, 3, 4, 5]
search_value = 6

for item in search_list:
    if item == search_value:
        print(f"找到了值: {search_value}")
        break
else:
    print(f"列表中没有找到值: {search_value}")

# while-else: 循环条件为False时执行else
print("\nwhile-else示例:")
num = 5
while num > 0:
    print(f"倒计时: {num}")
    num -= 1
else:
    print("倒计时结束！")

# 8. 嵌套循环
print("\n8. 嵌套循环")
print("-" * 30)

# 打印乘法表
print("九九乘法表:")
for i in range(1, 4):  # 简化版本，只显示1-3
    for j in range(1, 4):
        result = i * j
        print(f"{i}×{j}={result}", end="  ")
    print()  # 换行

# 矩阵遍历
print("\n遍历二维列表:")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row_index, row in enumerate(matrix):
    for col_index, value in enumerate(row):
        print(f"矩阵[{row_index}][{col_index}] = {value}")

# 9. 列表推导式（控制结构的简化写法）
print("\n9. 列表推导式")
print("-" * 30)

# 基本列表推导式
squares = [x**2 for x in range(1, 6)]
print(f"平方数列表: {squares}")

# 带条件的列表推导式
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"偶数的平方: {even_squares}")

# 嵌套列表推导式
matrix_flat = [item for row in matrix for item in row]
print(f"矩阵展平: {matrix_flat}")

# 字典推导式
word_lengths = {word: len(word) for word in ["Python", "Java", "C++", "Go"]}
print(f"单词长度字典: {word_lengths}")

# 集合推导式
unique_remainders = {x % 3 for x in range(10)}
print(f"除以3的余数集合: {unique_remainders}")

# 10. 实践练习
print("\n10. 实践练习")
print("-" * 30)

# 练习1: 求1到100的和
total = 0
for i in range(1, 101):
    total += i
print(f"1到100的和: {total}")

# 练习2: 斐波那契数列
print("\n斐波那契数列前10项:")
a, b = 0, 1
count = 0
while count < 10:
    print(a, end=" ")
    a, b = b, a + b
    count += 1
print()

# 练习3: 素数检测
def is_prime(n):
    """检测是否为素数"""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print("\n2到20之间的素数:")
primes = []
for num in range(2, 21):
    if is_prime(num):
        primes.append(num)
print(primes)

# 练习4: 字符统计
text = "Hello, Python Programming!"
char_count = {}
for char in text.lower():
    if char.isalpha():  # 只统计字母
        char_count[char] = char_count.get(char, 0) + 1

print(f"\n字符串 '{text}' 中字母出现次数:")
for char, count in sorted(char_count.items()):
    print(f"'{char}': {count}")

# 练习5: 简单的学生成绩管理
students_scores = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 92},
    {"name": "王五", "score": 78},
    {"name": "赵六", "score": 96}
]

print("\n学生成绩分析:")
total_score = 0
highest_score = 0
highest_student = ""

for student in students_scores:
    name = student["name"]
    score = student["score"]
    total_score += score
    
    if score > highest_score:
        highest_score = score
        highest_student = name
    
    # 判断等级
    if score >= 90:
        grade = "优秀"
    elif score >= 80:
        grade = "良好"
    elif score >= 70:
        grade = "中等"
    else:
        grade = "需要提高"
    
    print(f"{name}: {score}分 - {grade}")

average_score = total_score / len(students_scores)
print(f"\n班级平均分: {average_score:.1f}")
print(f"最高分: {highest_student} ({highest_score}分)")

print("\n" + "="*50)
print("控制结构教程完成！")
print("="*50)
