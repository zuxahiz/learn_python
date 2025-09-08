#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3面向对象编程 - 继承

本文件介绍Python中的继承概念：单继承、多继承、方法重写、
super()函数、抽象基类等
"""

print("="*50)
print("Python3 继承教程")
print("="*50)

# 1. 基本继承
print("\n1. 基本继承")
print("-" * 30)

class Animal:
    """动物基类"""
    
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.energy = 100
    
    def eat(self):
        """吃东西"""
        self.energy += 10
        print(f"{self.name} 正在吃东西，能量增加到 {self.energy}")
    
    def sleep(self):
        """睡觉"""
        self.energy += 20
        print(f"{self.name} 正在睡觉，能量恢复到 {self.energy}")
    
    def make_sound(self):
        """发出声音（基类方法）"""
        print(f"{self.name} 发出声音")
    
    def __str__(self):
        return f"{self.species}: {self.name}"

class Dog(Animal):
    """狗类，继承自Animal"""
    
    def __init__(self, name, breed):
        # 调用父类构造函数
        super().__init__(name, "狗")
        self.breed = breed
    
    def make_sound(self):
        """重写父类方法"""
        print(f"{self.name} 汪汪叫")
    
    def fetch(self):
        """狗的特有行为"""
        self.energy -= 5
        print(f"{self.name} 去捡球，能量消耗到 {self.energy}")

class Cat(Animal):
    """猫类，继承自Animal"""
    
    def __init__(self, name, color):
        super().__init__(name, "猫")
        self.color = color
    
    def make_sound(self):
        """重写父类方法"""
        print(f"{self.name} 喵喵叫")
    
    def climb_tree(self):
        """猫的特有行为"""
        self.energy -= 3
        print(f"{self.name} 爬树，能量消耗到 {self.energy}")

# 创建实例并测试继承
dog = Dog("旺财", "金毛")
cat = Cat("咪咪", "橘色")

print(f"狗: {dog}")
print(f"猫: {cat}")

# 调用继承的方法
dog.eat()
cat.sleep()

# 调用重写的方法
dog.make_sound()
cat.make_sound()

# 调用子类特有方法
dog.fetch()
cat.climb_tree()

# 2. 方法解析顺序 (MRO)
print("\n2. 方法解析顺序 (MRO)")
print("-" * 30)

class A:
    def method(self):
        print("A的方法")

class B(A):
    def method(self):
        print("B的方法")
        super().method()

class C(A):
    def method(self):
        print("C的方法")
        super().method()

class D(B, C):
    def method(self):
        print("D的方法")
        super().method()

# 查看方法解析顺序
print(f"D类的MRO: {D.__mro__}")
print(f"D类的MRO（名称）: {[cls.__name__ for cls in D.__mro__]}")

# 测试方法调用
d = D()
d.method()

# 3. 多层继承
print("\n3. 多层继承")
print("-" * 30)

class Vehicle:
    """交通工具基类"""
    
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.is_running = False
    
    def start(self):
        """启动"""
        if not self.is_running:
            self.is_running = True
            print(f"{self.brand} {self.model} 启动了")
        else:
            print(f"{self.brand} {self.model} 已经在运行")
    
    def stop(self):
        """停止"""
        if self.is_running:
            self.is_running = False
            print(f"{self.brand} {self.model} 停止了")
        else:
            print(f"{self.brand} {self.model} 已经停止")
    
    def __str__(self):
        return f"{self.year} {self.brand} {self.model}"

class Car(Vehicle):
    """汽车类"""
    
    def __init__(self, brand, model, year, doors):
        super().__init__(brand, model, year)
        self.doors = doors
        self.fuel = 50
    
    def drive(self):
        """驾驶"""
        if self.is_running and self.fuel > 0:
            self.fuel -= 5
            print(f"正在驾驶 {self.brand} {self.model}，剩余燃料: {self.fuel}")
        elif not self.is_running:
            print("请先启动车辆")
        else:
            print("燃料不足")
    
    def refuel(self):
        """加油"""
        self.fuel = 100
        print(f"{self.brand} {self.model} 已加满油")

class ElectricCar(Car):
    """电动汽车类"""
    
    def __init__(self, brand, model, year, doors, battery_capacity):
        super().__init__(brand, model, year, doors)
        self.battery_capacity = battery_capacity
        self.battery_level = 100
        # 电动车不需要传统燃料
        self.fuel = 0
    
    def drive(self):
        """重写驾驶方法"""
        if self.is_running and self.battery_level > 0:
            self.battery_level -= 2
            print(f"正在驾驶电动车 {self.brand} {self.model}，电量: {self.battery_level}%")
        elif not self.is_running:
            print("请先启动车辆")
        else:
            print("电量不足")
    
    def charge(self):
        """充电"""
        self.battery_level = 100
        print(f"{self.brand} {self.model} 已充满电")
    
    def refuel(self):
        """重写加油方法（电动车不需要）"""
        print("电动车不需要加油，请使用charge()充电")

# 测试多层继承
tesla = ElectricCar("Tesla", "Model 3", 2023, 4, 75)
print(f"电动车: {tesla}")

tesla.start()
tesla.drive()
tesla.drive()
tesla.charge()
tesla.refuel()  # 调用重写的方法

# 4. 抽象基类
print("\n4. 抽象基类")
print("-" * 30)

from abc import ABC, abstractmethod

class Shape(ABC):
    """图形抽象基类"""
    
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def area(self):
        """计算面积（抽象方法）"""
        pass
    
    @abstractmethod
    def perimeter(self):
        """计算周长（抽象方法）"""
        pass
    
    def display_info(self):
        """显示信息（具体方法）"""
        print(f"形状: {self.name}")
        print(f"面积: {self.area():.2f}")
        print(f"周长: {self.perimeter():.2f}")

class Rectangle(Shape):
    """矩形类，实现抽象基类"""
    
    def __init__(self, width, height):
        super().__init__("矩形")
        self.width = width
        self.height = height
    
    def area(self):
        """实现抽象方法"""
        return self.width * self.height
    
    def perimeter(self):
        """实现抽象方法"""
        return 2 * (self.width + self.height)

class Circle(Shape):
    """圆形类，实现抽象基类"""
    
    def __init__(self, radius):
        super().__init__("圆形")
        self.radius = radius
    
    def area(self):
        """实现抽象方法"""
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        """实现抽象方法"""
        return 2 * 3.14159 * self.radius

# 创建具体图形实例
rect = Rectangle(5, 3)
circle = Circle(4)

print("矩形信息:")
rect.display_info()

print("\n圆形信息:")
circle.display_info()

# 尝试实例化抽象类会报错
try:
    shape = Shape("测试")
except TypeError as e:
    print(f"\n无法实例化抽象类: {e}")

# 5. 多重继承
print("\n5. 多重继承")
print("-" * 30)

class Flyable:
    """飞行能力混入类"""
    
    def fly(self):
        print(f"{self.name} 正在飞行")
    
    def land(self):
        print(f"{self.name} 正在降落")

class Swimmable:
    """游泳能力混入类"""
    
    def swim(self):
        print(f"{self.name} 正在游泳")
    
    def dive(self):
        print(f"{self.name} 正在潜水")

class Bird(Animal, Flyable):
    """鸟类，继承动物类和飞行能力"""
    
    def __init__(self, name, wing_span):
        super().__init__(name, "鸟")
        self.wing_span = wing_span
    
    def make_sound(self):
        print(f"{self.name} 啁啾叫")

class Duck(Animal, Flyable, Swimmable):
    """鸭子类，继承动物类、飞行和游泳能力"""
    
    def __init__(self, name):
        super().__init__(name, "鸭子")
    
    def make_sound(self):
        print(f"{self.name} 嘎嘎叫")

# 测试多重继承
eagle = Bird("老鹰", 2.0)
duck = Duck("唐老鸭")

print("老鹰行为:")
eagle.make_sound()
eagle.fly()
eagle.land()

print("\n鸭子行为:")
duck.make_sound()
duck.fly()
duck.swim()
duck.dive()

# 查看继承关系
print(f"\nDuck类的MRO: {[cls.__name__ for cls in Duck.__mro__]}")

# 6. isinstance和issubclass
print("\n6. isinstance和issubclass")
print("-" * 30)

# isinstance检查实例类型
print(f"duck是Duck实例: {isinstance(duck, Duck)}")
print(f"duck是Animal实例: {isinstance(duck, Animal)}")
print(f"duck是Flyable实例: {isinstance(duck, Flyable)}")
print(f"duck是str实例: {isinstance(duck, str)}")

# issubclass检查类继承关系
print(f"\nDuck是Animal的子类: {issubclass(Duck, Animal)}")
print(f"Duck是Flyable的子类: {issubclass(Duck, Flyable)}")
print(f"Dog是Animal的子类: {issubclass(Dog, Animal)}")
print(f"Animal是Duck的子类: {issubclass(Animal, Duck)}")

# 7. 实践练习 - 员工管理系统
print("\n7. 实践练习 - 员工管理系统")
print("-" * 40)

class Person:
    """人员基类"""
    
    def __init__(self, name, age, id_number):
        self.name = name
        self.age = age
        self.id_number = id_number
    
    def introduce(self):
        print(f"我是 {self.name}，今年 {self.age} 岁")
    
    def __str__(self):
        return f"Person({self.name}, {self.age})"

class Employee(Person):
    """员工类"""
    
    def __init__(self, name, age, id_number, employee_id, department):
        super().__init__(name, age, id_number)
        self.employee_id = employee_id
        self.department = department
        self.salary = 0
    
    def work(self):
        print(f"{self.name} 正在 {self.department} 部门工作")
    
    def set_salary(self, salary):
        self.salary = salary
        print(f"{self.name} 的薪资设定为 ¥{salary}")
    
    def introduce(self):
        super().introduce()
        print(f"我在 {self.department} 部门工作，员工号是 {self.employee_id}")

class Manager(Employee):
    """经理类"""
    
    def __init__(self, name, age, id_number, employee_id, department):
        super().__init__(name, age, id_number, employee_id, department)
        self.team_members = []
    
    def add_team_member(self, employee):
        if isinstance(employee, Employee):
            self.team_members.append(employee)
            print(f"{employee.name} 已加入 {self.name} 的团队")
        else:
            print("只能添加员工到团队")
    
    def hold_meeting(self):
        print(f"经理 {self.name} 正在召开会议")
        if self.team_members:
            print("参会人员:")
            for member in self.team_members:
                print(f"  - {member.name}")
        else:
            print("暂无团队成员")
    
    def work(self):
        print(f"经理 {self.name} 正在管理 {self.department} 部门")

class Developer(Employee):
    """开发者类"""
    
    def __init__(self, name, age, id_number, employee_id, programming_languages):
        super().__init__(name, age, id_number, employee_id, "技术部")
        self.programming_languages = programming_languages
        self.projects = []
    
    def code(self):
        languages = ", ".join(self.programming_languages)
        print(f"开发者 {self.name} 正在用 {languages} 编程")
    
    def add_project(self, project):
        self.projects.append(project)
        print(f"{self.name} 参与了项目: {project}")
    
    def work(self):
        print(f"开发者 {self.name} 正在开发项目")
        self.code()

# 创建员工管理系统实例
manager = Manager("张经理", 35, "370101198801010001", "M001", "技术部")
dev1 = Developer("李程序员", 28, "370101199201010002", "D001", ["Python", "Java"])
dev2 = Developer("王工程师", 30, "370101199001010003", "D002", ["JavaScript", "React"])

# 设置薪资
manager.set_salary(15000)
dev1.set_salary(12000)
dev2.set_salary(13000)

# 组建团队
manager.add_team_member(dev1)
manager.add_team_member(dev2)

# 工作演示
print("\n工作演示:")
manager.work()
dev1.work()
dev2.work()

# 添加项目
dev1.add_project("电商网站")
dev2.add_project("移动应用")

# 召开会议
print("\n会议:")
manager.hold_meeting()

# 自我介绍
print("\n自我介绍:")
manager.introduce()
dev1.introduce()

print("\n" + "="*50)
print("继承教程完成！")
print("="*50)
