#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 数据结构

本文件介绍Python中的基本数据结构：列表(list)、元组(tuple)、
字典(dict)、集合(set)以及它们的常用操作和方法
"""

print("="*50)
print("Python3 数据结构教程")
print("="*50)

# 1. 列表 (List)
print("\n1. 列表 (List)")
print("-" * 30)

# 列表创建
fruits = ["苹果", "香蕉", "橙子"]
numbers = [1, 2, 3, 4, 5]
mixed_list = ["Python", 3.14, True, [1, 2, 3]]

print(f"水果列表: {fruits}")
print(f"数字列表: {numbers}")
print(f"混合列表: {mixed_list}")

# 列表索引和切片
print(f"\n列表索引:")
print(f"第一个水果: {fruits[0]}")
print(f"最后一个水果: {fruits[-1]}")
print(f"前两个水果: {fruits[:2]}")
print(f"从第二个开始: {fruits[1:]}")

# 列表修改
fruits[1] = "葡萄"  # 修改元素
print(f"修改后的水果列表: {fruits}")

# 列表方法
fruits.append("西瓜")  # 添加元素
print(f"添加西瓜后: {fruits}")

fruits.insert(1, "草莓")  # 在指定位置插入
print(f"插入草莓后: {fruits}")

removed_fruit = fruits.pop()  # 删除并返回最后一个元素
print(f"删除的水果: {removed_fruit}")
print(f"删除后的列表: {fruits}")

fruits.remove("葡萄")  # 删除指定元素
print(f"删除葡萄后: {fruits}")

# 列表排序
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"\n原始数字列表: {numbers}")

sorted_numbers = sorted(numbers)  # 创建新的排序列表
print(f"排序后的新列表: {sorted_numbers}")
print(f"原列表不变: {numbers}")

numbers.sort()  # 就地排序
print(f"就地排序后: {numbers}")

numbers.reverse()  # 反转列表
print(f"反转后: {numbers}")

# 列表推导式
squares = [x**2 for x in range(1, 6)]
print(f"\n平方数列表: {squares}")

even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"偶数的平方: {even_squares}")

# 2. 元组 (Tuple)
print("\n2. 元组 (Tuple)")
print("-" * 30)

# 元组创建
colors = ("红色", "绿色", "蓝色")
point = (3, 4)
single_tuple = ("单元素",)  # 注意逗号
empty_tuple = ()

print(f"颜色元组: {colors}")
print(f"坐标点: {point}")
print(f"单元素元组: {single_tuple}")
print(f"空元组: {empty_tuple}")

# 元组索引（不可修改）
print(f"\n元组索引:")
print(f"第一种颜色: {colors[0]}")
print(f"最后一种颜色: {colors[-1]}")

# 元组解包
x, y = point
print(f"坐标解包: x={x}, y={y}")

# 多重赋值（实际是元组操作）
a, b, c = 1, 2, 3
print(f"多重赋值: a={a}, b={b}, c={c}")

# 交换变量值
a, b = b, a
print(f"交换后: a={a}, b={b}")

# 元组方法
print(f"\n元组方法:")
numbers_tuple = (1, 2, 3, 2, 4, 2, 5)
print(f"数字元组: {numbers_tuple}")
print(f"元素2的个数: {numbers_tuple.count(2)}")
print(f"元素3的索引: {numbers_tuple.index(3)}")

# 具名元组
from collections import namedtuple

Student = namedtuple('Student', ['name', 'age', 'grade'])
student1 = Student("张三", 20, "A")

print(f"\n具名元组:")
print(f"学生信息: {student1}")
print(f"姓名: {student1.name}")
print(f"年龄: {student1.age}")
print(f"成绩: {student1.grade}")

# 3. 字典 (Dictionary)
print("\n3. 字典 (Dictionary)")
print("-" * 30)

# 字典创建
student_info = {
    "姓名": "李四",
    "年龄": 22,
    "专业": "计算机科学",
    "成绩": [85, 90, 88]
}

# 另一种创建方式
scores = dict(数学=95, 英语=88, 物理=92)

print(f"学生信息: {student_info}")
print(f"成绩字典: {scores}")

# 字典访问
print(f"\n字典访问:")
print(f"姓名: {student_info['姓名']}")
print(f"年龄: {student_info.get('年龄', '未知')}")
print(f"电话: {student_info.get('电话', '未提供')}")  # 使用默认值

# 字典修改
student_info["年龄"] = 23  # 修改值
student_info["电话"] = "123-456-7890"  # 添加新键值对
print(f"修改后的学生信息: {student_info}")

# 字典方法
print(f"\n字典方法:")
print(f"所有键: {list(student_info.keys())}")
print(f"所有值: {list(student_info.values())}")
print(f"所有键值对: {list(student_info.items())}")

# 删除操作
phone = student_info.pop("电话")  # 删除并返回值
print(f"删除的电话: {phone}")
print(f"删除后的字典: {student_info}")

# 字典合并（Python 3.9+）
personal_info = {"身高": 175, "体重": 70}
student_info.update(personal_info)
print(f"合并后的信息: {student_info}")

# 字典推导式
squared_dict = {x: x**2 for x in range(1, 6)}
print(f"平方字典: {squared_dict}")

# 条件字典推导式
grade_dict = {name: grade for name, grade in [("张三", 85), ("李四", 92), ("王五", 78)] if grade >= 80}
print(f"高分学生: {grade_dict}")

# 4. 集合 (Set)
print("\n4. 集合 (Set)")
print("-" * 30)

# 集合创建
fruits_set = {"苹果", "香蕉", "橙子", "苹果"}  # 重复元素会被去除
numbers_set = set([1, 2, 3, 4, 5, 5, 5])

print(f"水果集合: {fruits_set}")
print(f"数字集合: {numbers_set}")

# 集合操作
fruits_set.add("西瓜")
print(f"添加西瓜后: {fruits_set}")

fruits_set.remove("香蕉")  # 元素不存在会报错
print(f"删除香蕉后: {fruits_set}")

fruits_set.discard("葡萄")  # 元素不存在不会报错
print(f"尝试删除葡萄后: {fruits_set}")

# 集合运算
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print(f"\n集合运算:")
print(f"集合1: {set1}")
print(f"集合2: {set2}")
print(f"并集: {set1 | set2}")
print(f"交集: {set1 & set2}")
print(f"差集: {set1 - set2}")
print(f"对称差集: {set1 ^ set2}")

# 集合推导式
even_squares_set = {x**2 for x in range(1, 11) if x % 2 == 0}
print(f"偶数平方集合: {even_squares_set}")

# 5. 数据结构比较
print("\n5. 数据结构比较")
print("-" * 30)

data_structures = {
    "列表": {
        "可变性": "可变",
        "有序性": "有序",
        "重复元素": "允许",
        "索引访问": "支持",
        "用途": "存储有序的可变数据"
    },
    "元组": {
        "可变性": "不可变",
        "有序性": "有序",
        "重复元素": "允许",
        "索引访问": "支持",
        "用途": "存储有序的不可变数据"
    },
    "字典": {
        "可变性": "可变",
        "有序性": "有序(Python 3.7+)",
        "重复元素": "键唯一，值可重复",
        "索引访问": "通过键访问",
        "用途": "键值对映射"
    },
    "集合": {
        "可变性": "可变",
        "有序性": "无序",
        "重复元素": "不允许",
        "索引访问": "不支持",
        "用途": "数学集合运算"
    }
}

for ds_name, properties in data_structures.items():
    print(f"\n{ds_name}:")
    for prop, value in properties.items():
        print(f"  {prop}: {value}")

# 6. 嵌套数据结构
print("\n6. 嵌套数据结构")
print("-" * 30)

# 复杂的嵌套结构
school_data = {
    "学校名称": "Python大学",
    "班级": [
        {
            "班级名": "计算机1班",
            "学生": [
                {"姓名": "张三", "成绩": {"数学": 95, "英语": 88}},
                {"姓名": "李四", "成绩": {"数学": 87, "英语": 92}}
            ]
        },
        {
            "班级名": "计算机2班",
            "学生": [
                {"姓名": "王五", "成绩": {"数学": 90, "英语": 85}},
                {"姓名": "赵六", "成绩": {"数学": 93, "英语": 89}}
            ]
        }
    ]
}

print("学校数据结构:")
print(f"学校: {school_data['学校名称']}")

for class_info in school_data["班级"]:
    print(f"\n班级: {class_info['班级名']}")
    for student in class_info["学生"]:
        name = student["姓名"]
        math_score = student["成绩"]["数学"]
        english_score = student["成绩"]["英语"]
        avg_score = (math_score + english_score) / 2
        print(f"  {name}: 数学{math_score}, 英语{english_score}, 平均{avg_score:.1f}")

# 7. 数据结构的内存和性能
print("\n7. 数据结构性能对比")
print("-" * 30)

import time

# 列表 vs 集合的查找性能
large_list = list(range(10000))
large_set = set(range(10000))
search_value = 9999

# 列表查找
start_time = time.time()
result_list = search_value in large_list
list_time = time.time() - start_time

# 集合查找
start_time = time.time()
result_set = search_value in large_set
set_time = time.time() - start_time

print(f"查找元素 {search_value}:")
print(f"列表查找时间: {list_time:.6f}秒")
print(f"集合查找时间: {set_time:.6f}秒")
print(f"集合比列表快: {list_time/set_time:.1f}倍")

# 8. 实践练习
print("\n8. 实践练习")
print("-" * 30)

# 练习1: 学生成绩管理
def manage_student_scores():
    """学生成绩管理系统"""
    students = {}
    
    # 添加学生成绩
    students_data = [
        ("张三", [85, 90, 88]),
        ("李四", [92, 87, 95]),
        ("王五", [78, 85, 82])
    ]
    
    for name, scores in students_data:
        students[name] = {
            "成绩": scores,
            "平均分": sum(scores) / len(scores),
            "最高分": max(scores),
            "最低分": min(scores)
        }
    
    return students

students = manage_student_scores()
print("学生成绩管理:")
for name, info in students.items():
    print(f"{name}: 平均分 {info['平均分']:.1f}, 最高分 {info['最高分']}, 最低分 {info['最低分']}")

# 练习2: 文本词频统计
def word_frequency(text):
    """统计文本中单词的频率"""
    # 简单的文本处理
    words = text.lower().replace(',', '').replace('.', '').split()
    frequency = {}
    
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    
    # 按频率排序
    sorted_words = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    return sorted_words

text_sample = "Python is great, Python is powerful, Python is easy to learn"
word_freq = word_frequency(text_sample)
print(f"\n词频统计 ('{text_sample}'):")
for word, count in word_freq:
    print(f"'{word}': {count}次")

# 练习3: 去重并保持顺序
def unique_preserve_order(items):
    """去重但保持原始顺序"""
    seen = set()
    result = []
    
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    
    return result

original_list = [1, 3, 2, 3, 4, 2, 5, 1, 6]
unique_list = unique_preserve_order(original_list)
print(f"\n保持顺序去重:")
print(f"原列表: {original_list}")
print(f"去重后: {unique_list}")

# 练习4: 数据分组
def group_by_property(items, key_func):
    """根据属性对数据进行分组"""
    groups = {}
    
    for item in items:
        key = key_func(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    
    return groups

# 按年龄分组学生
students_list = [
    {"name": "张三", "age": 20, "grade": "A"},
    {"name": "李四", "age": 21, "grade": "B"},
    {"name": "王五", "age": 20, "grade": "A"},
    {"name": "赵六", "age": 22, "grade": "C"}
]

age_groups = group_by_property(students_list, lambda s: s["age"])
print(f"\n按年龄分组:")
for age, students in age_groups.items():
    names = [s["name"] for s in students]
    print(f"{age}岁: {names}")

grade_groups = group_by_property(students_list, lambda s: s["grade"])
print(f"\n按成绩分组:")
for grade, students in grade_groups.items():
    names = [s["name"] for s in students]
    print(f"等级{grade}: {names}")

print("\n" + "="*50)
print("数据结构教程完成！")
print("="*50)
