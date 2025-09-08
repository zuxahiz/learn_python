#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3面向对象编程 - 多态

本文件介绍Python中的多态概念：方法重写、鸭子类型、
抽象基类、运算符重载等多态的实现方式
"""

print("="*50)
print("Python3 多态教程")
print("="*50)

# 1. 基本多态概念
print("\n1. 基本多态概念")
print("-" * 30)

class Animal:
    """动物基类"""
    
    def __init__(self, name):
        self.name = name
    
    def make_sound(self):
        """动物发声（基类方法）"""
        pass
    
    def move(self):
        """动物移动"""
        print(f"{self.name} 正在移动")

class Dog(Animal):
    """狗类"""
    
    def make_sound(self):
        return f"{self.name} 汪汪叫"
    
    def move(self):
        print(f"{self.name} 正在跑步")

class Cat(Animal):
    """猫类"""
    
    def make_sound(self):
        return f"{self.name} 喵喵叫"
    
    def move(self):
        print(f"{self.name} 正在悄悄走路")

class Bird(Animal):
    """鸟类"""
    
    def make_sound(self):
        return f"{self.name} 啁啾叫"
    
    def move(self):
        print(f"{self.name} 正在飞翔")

# 演示多态
def animal_concert(animals):
    """动物音乐会 - 展示多态"""
    print("动物音乐会开始：")
    for animal in animals:
        print(f"  {animal.make_sound()}")
        animal.move()

# 创建动物列表
animals = [
    Dog("旺财"),
    Cat("咪咪"),
    Bird("小黄"),
    Dog("大黄")
]

animal_concert(animals)

# 2. 鸭子类型（Duck Typing）
print("\n2. 鸭子类型（Duck Typing）")
print("-" * 30)

class Duck:
    """鸭子类"""
    
    def quack(self):
        return "嘎嘎叫"
    
    def fly(self):
        return "鸭子在飞"

class Robot:
    """机器人类"""
    
    def quack(self):
        return "机器人模拟：嘎嘎叫"
    
    def fly(self):
        return "机器人启动飞行模式"

class Airplane:
    """飞机类"""
    
    def fly(self):
        return "飞机在天空中飞行"
    
    # 注意：飞机没有quack方法

def make_it_quack_and_fly(duck_like_object):
    """如果对象能叫能飞，就让它叫和飞"""
    try:
        print(duck_like_object.quack())
        print(duck_like_object.fly())
    except AttributeError as e:
        print(f"对象缺少某些方法: {e}")

print("鸭子类型演示:")
duck = Duck()
robot = Robot()
airplane = Airplane()

for obj in [duck, robot, airplane]:
    print(f"\n测试 {obj.__class__.__name__}:")
    make_it_quack_and_fly(obj)

# 3. 抽象基类与多态
print("\n3. 抽象基类与多态")
print("-" * 30)

from abc import ABC, abstractmethod

class Shape(ABC):
    """图形抽象基类"""
    
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def area(self):
        """计算面积"""
        pass
    
    @abstractmethod
    def perimeter(self):
        """计算周长"""
        pass
    
    def describe(self):
        """描述图形"""
        return f"{self.name}: 面积={self.area():.2f}, 周长={self.perimeter():.2f}"

class Rectangle(Shape):
    """矩形类"""
    
    def __init__(self, width, height):
        super().__init__("矩形")
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    """圆形类"""
    
    def __init__(self, radius):
        super().__init__("圆形")
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

class Triangle(Shape):
    """三角形类"""
    
    def __init__(self, a, b, c):
        super().__init__("三角形")
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        # 使用海伦公式
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
    
    def perimeter(self):
        return self.a + self.b + self.c

# 多态演示
shapes = [
    Rectangle(5, 3),
    Circle(4),
    Triangle(3, 4, 5)
]

print("图形信息（多态演示）:")
for shape in shapes:
    print(f"  {shape.describe()}")

# 4. 运算符重载
print("\n4. 运算符重载")
print("-" * 30)

class Vector:
    """二维向量类，演示运算符重载"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """字符串表示"""
        return f"Vector({self.x}, {self.y})"
    
    def __repr__(self):
        """开发者字符串表示"""
        return f"Vector({self.x}, {self.y})"
    
    def __add__(self, other):
        """向量加法"""
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented
    
    def __sub__(self, other):
        """向量减法"""
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented
    
    def __mul__(self, scalar):
        """向量乘标量"""
        if isinstance(scalar, (int, float)):
            return Vector(self.x * scalar, self.y * scalar)
        return NotImplemented
    
    def __rmul__(self, scalar):
        """标量乘向量（右乘）"""
        return self.__mul__(scalar)
    
    def __eq__(self, other):
        """相等比较"""
        if isinstance(other, Vector):
            return self.x == other.x and self.y == other.y
        return False
    
    def __lt__(self, other):
        """小于比较（按长度）"""
        if isinstance(other, Vector):
            return self.magnitude() < other.magnitude()
        return NotImplemented
    
    def __len__(self):
        """长度（这里返回维度）"""
        return 2
    
    def __getitem__(self, index):
        """索引访问"""
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        else:
            raise IndexError("Vector只有两个分量")
    
    def __setitem__(self, index, value):
        """索引设置"""
        if index == 0:
            self.x = value
        elif index == 1:
            self.y = value
        else:
            raise IndexError("Vector只有两个分量")
    
    def magnitude(self):
        """向量长度"""
        return (self.x ** 2 + self.y ** 2) ** 0.5
    
    def dot(self, other):
        """点积"""
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y
        return NotImplemented

# 测试运算符重载
v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1 = {v1}")
print(f"v2 = {v2}")
print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 2 = {v1 * 2}")
print(f"3 * v2 = {3 * v2}")
print(f"v1 == v2: {v1 == v2}")
print(f"v1 < v2: {v1 < v2}")
print(f"len(v1): {len(v1)}")
print(f"v1[0] = {v1[0]}, v1[1] = {v1[1]}")
print(f"v1.dot(v2) = {v1.dot(v2)}")

# 5. 方法重载模拟（函数分派）
print("\n5. 方法重载模拟")
print("-" * 30)

from functools import singledispatch

class Calculator:
    """计算器类，演示方法重载"""
    
    @singledispatch
    @staticmethod
    def add(x, y):
        """默认加法"""
        return x + y
    
    @staticmethod
    @add.register(str)
    def _(x, y):
        """字符串加法"""
        return f"字符串连接: {x}{y}"
    
    @staticmethod
    @add.register(list)
    def _(x, y):
        """列表加法"""
        return f"列表合并: {x + y}"

# 测试方法重载
calc = Calculator()
print(f"数字加法: {calc.add(1, 2)}")
print(f"字符串加法: {calc.add('Hello', 'World')}")
print(f"列表加法: {calc.add([1, 2], [3, 4])}")

# 6. 接口模拟
print("\n6. 接口模拟")
print("-" * 30)

class Drawable(ABC):
    """可绘制接口"""
    
    @abstractmethod
    def draw(self):
        pass

class Movable(ABC):
    """可移动接口"""
    
    @abstractmethod
    def move(self, x, y):
        pass

class GameSprite(Drawable, Movable):
    """游戏精灵基类，实现多个接口"""
    
    def __init__(self, name, x=0, y=0):
        self.name = name
        self.x = x
        self.y = y

class Player(GameSprite):
    """玩家类"""
    
    def draw(self):
        return f"绘制玩家 {self.name} 在位置 ({self.x}, {self.y})"
    
    def move(self, x, y):
        self.x += x
        self.y += y
        return f"玩家 {self.name} 移动到 ({self.x}, {self.y})"

class Enemy(GameSprite):
    """敌人类"""
    
    def draw(self):
        return f"绘制敌人 {self.name} 在位置 ({self.x}, {self.y})"
    
    def move(self, x, y):
        self.x += x
        self.y += y
        return f"敌人 {self.name} 移动到 ({self.x}, {self.y})"

# 多态使用
game_objects = [
    Player("英雄", 10, 10),
    Enemy("怪物1", 5, 5),
    Enemy("怪物2", 15, 15)
]

print("游戏对象多态操作:")
for obj in game_objects:
    print(f"  {obj.draw()}")
    print(f"  {obj.move(1, 1)}")

# 7. 实际应用：文件处理器
print("\n7. 实际应用：文件处理器")
print("-" * 40)

class FileProcessor(ABC):
    """文件处理器基类"""
    
    @abstractmethod
    def process(self, content):
        pass

class TextProcessor(FileProcessor):
    """文本处理器"""
    
    def process(self, content):
        return f"处理文本文件: 字符数={len(content)}"

class ImageProcessor(FileProcessor):
    """图像处理器"""
    
    def process(self, content):
        return f"处理图像文件: 大小={len(content)} bytes"

class VideoProcessor(FileProcessor):
    """视频处理器"""
    
    def process(self, content):
        return f"处理视频文件: 时长估算={len(content)//1000} 秒"

def process_files(files, processors):
    """文件批处理系统"""
    results = []
    for file_type, content in files:
        processor = processors.get(file_type)
        if processor:
            result = processor.process(content)
            results.append(result)
        else:
            results.append(f"未知文件类型: {file_type}")
    return results

# 文件处理演示
files = [
    ("text", "这是一段文本内容"),
    ("image", b"fake_image_data" * 100),
    ("video", b"fake_video_data" * 5000),
    ("unknown", "未知格式")
]

processors = {
    "text": TextProcessor(),
    "image": ImageProcessor(),
    "video": VideoProcessor()
}

results = process_files(files, processors)
print("文件处理结果:")
for result in results:
    print(f"  {result}")

# 8. 多态的优势总结
print("\n8. 多态的优势总结")
print("-" * 40)

advantages = [
    "🔄 代码复用：相同接口，不同实现",
    "🧩 扩展性：易于添加新类型",
    "🔧 维护性：修改实现不影响客户端代码",
    "🎯 一致性：统一的调用方式",
    "🚀 灵活性：运行时决定具体行为",
    "📦 封装性：隐藏实现细节"
]

print("多态的主要优势:")
for advantage in advantages:
    print(f"  {advantage}")

# 9. 最佳实践
print("\n9. 多态最佳实践")
print("-" * 40)

best_practices = [
    "定义清晰的抽象接口",
    "使用抽象基类确保接口一致性",
    "遵循里氏替换原则",
    "合理使用鸭子类型",
    "运算符重载要符合直觉",
    "接口设计要简洁明确"
]

print("多态编程最佳实践:")
for i, practice in enumerate(best_practices, 1):
    print(f"  {i}. {practice}")

print("\n" + "="*50)
print("多态教程完成！")
print("="*50)
