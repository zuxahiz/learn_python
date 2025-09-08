#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
面向对象编程（OOP）面试题

本文件包含Python面向对象编程的面试常见问题，包括：
类与对象、继承、多态、封装、抽象类、设计模式等
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Protocol
import copy

print("="*70)
print("面向对象编程（OOP）面试题")
print("="*70)

# ============================================================================
# 1. 类与对象基础
# ============================================================================
print("\n🏗️ 1. 类与对象基础")
print("-" * 50)

def class_object_basics():
    """类与对象基础面试题"""
    
    print("Q1: 类变量 vs 实例变量")
    
    class Student:
        # 类变量（所有实例共享）
        school = "Python University"
        total_students = 0
        
        def __init__(self, name, age):
            # 实例变量（每个实例独有）
            self.name = name
            self.age = age
            Student.total_students += 1
        
        def introduce(self):
            return f"我是{self.name}，今年{self.age}岁，就读于{self.school}"
        
        @classmethod
        def get_total_students(cls):
            return cls.total_students
        
        @staticmethod
        def is_adult(age):
            return age >= 18
    
    # 演示类变量vs实例变量
    student1 = Student("张三", 20)
    student2 = Student("李四", 19)
    
    print(f"  学生1: {student1.introduce()}")
    print(f"  学生2: {student2.introduce()}")
    print(f"  总学生数: {Student.get_total_students()}")
    
    # 修改类变量
    Student.school = "Advanced Python University"
    print(f"  修改学校后，学生1: {student1.introduce()}")
    
    # 实例变量遮盖类变量
    student1.school = "个人定制学校"
    print(f"  个性化学校后，学生1: {student1.introduce()}")
    print(f"  学生2仍然: {student2.introduce()}")
    
    print("\nQ2: 方法类型详解")
    
    class Calculator:
        pi = 3.14159
        
        def __init__(self, name):
            self.name = name
            self.history = []
        
        # 实例方法
        def add(self, a, b):
            result = a + b
            self.history.append(f"add({a}, {b}) = {result}")
            return result
        
        # 类方法
        @classmethod
        def create_scientific(cls, name):
            """工厂方法创建科学计算器"""
            calculator = cls(name)
            calculator.mode = "scientific"
            return calculator
        
        @classmethod
        def get_pi(cls):
            return cls.pi
        
        # 静态方法
        @staticmethod
        def is_even(number):
            return number % 2 == 0
        
        @staticmethod
        def factorial(n):
            if n <= 1:
                return 1
            return n * Calculator.factorial(n - 1)
        
        # 属性装饰器
        @property
        def history_count(self):
            return len(self.history)
        
        @property
        def last_operation(self):
            return self.history[-1] if self.history else "无操作记录"
    
    # 演示不同方法类型
    calc = Calculator("基础计算器")
    sci_calc = Calculator.create_scientific("科学计算器")
    
    print(f"  基础计算器: {calc.name}")
    print(f"  科学计算器: {sci_calc.name}, 模式: {sci_calc.mode}")
    
    # 实例方法调用
    result = calc.add(10, 20)
    print(f"  计算结果: {result}")
    print(f"  操作历史数: {calc.history_count}")
    print(f"  最后操作: {calc.last_operation}")
    
    # 类方法调用
    print(f"  圆周率: {Calculator.get_pi()}")
    
    # 静态方法调用
    print(f"  10是偶数: {Calculator.is_even(10)}")
    print(f"  5的阶乘: {Calculator.factorial(5)}")
    
    print("\nQ3: 特殊方法（魔法方法）")
    
    class Vector:
        """二维向量类，演示特殊方法"""
        
        def __init__(self, x, y):
            self.x = x
            self.y = y
        
        def __str__(self):
            """字符串表示（用户友好）"""
            return f"Vector({self.x}, {self.y})"
        
        def __repr__(self):
            """官方字符串表示（开发者友好）"""
            return f"Vector(x={self.x}, y={self.y})"
        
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
            """标量乘法"""
            if isinstance(scalar, (int, float)):
                return Vector(self.x * scalar, self.y * scalar)
            return NotImplemented
        
        def __rmul__(self, scalar):
            """右乘法（支持 scalar * vector）"""
            return self.__mul__(scalar)
        
        def __eq__(self, other):
            """相等比较"""
            if isinstance(other, Vector):
                return self.x == other.x and self.y == other.y
            return False
        
        def __hash__(self):
            """使对象可哈希（可用作字典键）"""
            return hash((self.x, self.y))
        
        def __len__(self):
            """向量长度（模）"""
            return int((self.x ** 2 + self.y ** 2) ** 0.5)
        
        def __getitem__(self, index):
            """索引访问"""
            if index == 0:
                return self.x
            elif index == 1:
                return self.y
            else:
                raise IndexError("Vector只有两个分量")
        
        def __setitem__(self, index, value):
            """索引赋值"""
            if index == 0:
                self.x = value
            elif index == 1:
                self.y = value
            else:
                raise IndexError("Vector只有两个分量")
        
        def __call__(self):
            """使对象可调用"""
            return f"向量模长: {len(self)}"
    
    # 演示特殊方法
    v1 = Vector(3, 4)
    v2 = Vector(1, 2)
    
    print(f"  向量v1: {v1}")
    print(f"  向量v1的repr: {repr(v1)}")
    
    # 运算符重载
    v3 = v1 + v2
    v4 = v1 - v2
    v5 = v1 * 2
    v6 = 3 * v1
    
    print(f"  v1 + v2 = {v3}")
    print(f"  v1 - v2 = {v4}")
    print(f"  v1 * 2 = {v5}")
    print(f"  3 * v1 = {v6}")
    
    # 比较和哈希
    print(f"  v1 == v2: {v1 == v2}")
    print(f"  v1哈希值: {hash(v1)}")
    
    # 索引访问
    print(f"  v1[0] = {v1[0]}, v1[1] = {v1[1]}")
    v1[0] = 5
    print(f"  修改后v1: {v1}")
    
    # 调用操作
    print(f"  v1(): {v1()}")

# 运行类与对象基础
class_object_basics()

# ============================================================================
# 2. 继承和多态
# ============================================================================
print("\n\n🧬 2. 继承和多态")
print("-" * 50)

def inheritance_polymorphism():
    """继承和多态面试题"""
    
    print("Q4: 单继承和方法重写")
    
    class Animal:
        """动物基类"""
        
        def __init__(self, name, species):
            self.name = name
            self.species = species
            self._energy = 100
        
        def eat(self, food):
            print(f"{self.name}正在吃{food}")
            self._energy += 20
        
        def sleep(self):
            print(f"{self.name}正在睡觉")
            self._energy += 30
        
        def make_sound(self):
            """抽象方法，子类需要重写"""
            return "某种声音"
        
        def get_info(self):
            return f"{self.name}是一只{self.species}，能量值：{self._energy}"
        
        @property
        def energy(self):
            return self._energy
    
    class Dog(Animal):
        """狗类，继承动物"""
        
        def __init__(self, name, breed):
            super().__init__(name, "狗")
            self.breed = breed
            self.loyalty = 100
        
        def make_sound(self):
            """重写父类方法"""
            return "汪汪！"
        
        def fetch(self, item):
            """狗特有的方法"""
            print(f"{self.name}去捡{item}")
            self._energy -= 10
            self.loyalty += 5
        
        def get_info(self):
            """重写并扩展父类方法"""
            base_info = super().get_info()
            return f"{base_info}，品种：{self.breed}，忠诚度：{self.loyalty}"
    
    class Cat(Animal):
        """猫类，继承动物"""
        
        def __init__(self, name, color):
            super().__init__(name, "猫")
            self.color = color
            self.independence = 80
        
        def make_sound(self):
            """重写父类方法"""
            return "喵喵！"
        
        def climb(self):
            """猫特有的方法"""
            print(f"{self.name}正在爬高")
            self._energy -= 15
        
        def get_info(self):
            """重写父类方法"""
            base_info = super().get_info()
            return f"{base_info}，颜色：{self.color}，独立性：{self.independence}"
    
    # 演示继承和方法重写
    dog = Dog("旺财", "金毛")
    cat = Cat("咪咪", "白色")
    
    animals = [dog, cat]
    
    print("  动物信息:")
    for animal in animals:
        print(f"    {animal.get_info()}")
        print(f"    叫声: {animal.make_sound()}")
    
    # 多态性演示
    print("\n  多态性演示:")
    for animal in animals:
        animal.eat("食物")
        print(f"    吃完后能量: {animal.energy}")
    
    # 子类特有方法
    dog.fetch("飞盘")
    cat.climb()
    
    print("\nQ5: 多重继承和MRO")
    
    class A:
        def method(self):
            print("A.method")
        
        def common_method(self):
            print("A.common_method")
    
    class B:
        def method(self):
            print("B.method")
        
        def common_method(self):
            print("B.common_method")
    
    class C(A, B):
        """多重继承类"""
        pass
    
    class D(A, B):
        def common_method(self):
            print("D.common_method - 开始")
            super().common_method()  # 调用MRO中下一个类的方法
            print("D.common_method - 结束")
    
    # 演示MRO（方法解析顺序）
    print(f"  类C的MRO: {C.__mro__}")
    print(f"  类D的MRO: {D.__mro__}")
    
    c = C()
    d = D()
    
    print("  C类方法调用:")
    c.method()  # 根据MRO，调用A.method
    c.common_method()  # 根据MRO，调用A.common_method
    
    print("\n  D类方法调用:")
    d.method()  # 根据MRO，调用A.method
    d.common_method()  # 调用D的重写方法，内部调用super()
    
    print("\nQ6: 组合vs继承")
    
    class Engine:
        """引擎类"""
        def __init__(self, power):
            self.power = power
            self.running = False
        
        def start(self):
            self.running = True
            return f"引擎启动，功率{self.power}马力"
        
        def stop(self):
            self.running = False
            return "引擎停止"
    
    class GPS:
        """GPS类"""
        def __init__(self):
            self.location = "未知"
        
        def get_location(self):
            return f"当前位置: {self.location}"
        
        def navigate_to(self, destination):
            self.location = destination
            return f"导航到{destination}"
    
    class Car:
        """汽车类 - 使用组合而非继承"""
        
        def __init__(self, brand, engine_power):
            self.brand = brand
            self.engine = Engine(engine_power)  # 组合：汽车有一个引擎
            self.gps = GPS()  # 组合：汽车有一个GPS系统
            self.speed = 0
        
        def start_car(self):
            """启动汽车"""
            engine_msg = self.engine.start()
            return f"{self.brand}汽车启动 - {engine_msg}"
        
        def stop_car(self):
            """停止汽车"""
            engine_msg = self.engine.stop()
            self.speed = 0
            return f"{self.brand}汽车停止 - {engine_msg}"
        
        def accelerate(self, speed_increase):
            """加速"""
            if self.engine.running:
                self.speed += speed_increase
                return f"加速到{self.speed}km/h"
            return "请先启动引擎"
        
        def navigate(self, destination):
            """导航"""
            return self.gps.navigate_to(destination)
        
        def get_status(self):
            """获取状态"""
            engine_status = "运行中" if self.engine.running else "停止"
            return {
                "品牌": self.brand,
                "引擎": engine_status,
                "速度": self.speed,
                "位置": self.gps.location
            }
    
    # 演示组合
    car = Car("奔驰", 300)
    
    print("  汽车操作演示:")
    print(f"    {car.start_car()}")
    print(f"    {car.accelerate(60)}")
    print(f"    {car.navigate('北京')}")
    print(f"    状态: {car.get_status()}")
    print(f"    {car.stop_car()}")

# 运行继承和多态
inheritance_polymorphism()

# ============================================================================
# 3. 封装和访问控制
# ============================================================================
print("\n\n🔒 3. 封装和访问控制")
print("-" * 50)

def encapsulation():
    """封装面试题"""
    
    print("Q7: Python访问控制机制")
    
    class BankAccount:
        """银行账户类，演示封装"""
        
        def __init__(self, account_number, initial_balance=0):
            self.account_number = account_number  # 公有属性
            self._balance = initial_balance  # 受保护属性（约定）
            self.__pin = "0000"  # 私有属性（名称修饰）
            self.__transaction_history = []  # 私有属性
        
        # 公有方法
        def deposit(self, amount):
            """存款"""
            if amount > 0:
                self._balance += amount
                self.__record_transaction("存款", amount)
                return True
            return False
        
        def withdraw(self, amount, pin):
            """取款"""
            if self.__verify_pin(pin) and amount > 0 and amount <= self._balance:
                self._balance -= amount
                self.__record_transaction("取款", amount)
                return True
            return False
        
        def check_balance(self, pin):
            """查询余额"""
            if self.__verify_pin(pin):
                return self._balance
            return None
        
        # 受保护方法（约定不应从外部直接调用）
        def _internal_transfer(self, amount):
            """内部转账处理"""
            return f"内部转账: {amount}元"
        
        # 私有方法（名称修饰）
        def __verify_pin(self, pin):
            """验证PIN码"""
            return pin == self.__pin
        
        def __record_transaction(self, transaction_type, amount):
            """记录交易"""
            self.__transaction_history.append({
                "type": transaction_type,
                "amount": amount,
                "balance": self._balance
            })
        
        # 属性装饰器提供受控访问
        @property
        def balance(self):
            """只读余额属性"""
            return "余额信息需要PIN验证"
        
        @property
        def transaction_count(self):
            """交易次数"""
            return len(self.__transaction_history)
        
        # 设置PIN的安全方法
        def change_pin(self, old_pin, new_pin):
            """修改PIN"""
            if self.__verify_pin(old_pin) and len(new_pin) == 4:
                self.__pin = new_pin
                return True
            return False
    
    # 演示封装
    account = BankAccount("12345678", 1000)
    
    print("  封装演示:")
    print(f"    账号: {account.account_number}")  # 公有属性正常访问
    print(f"    存款500: {account.deposit(500)}")
    print(f"    查询余额: {account.check_balance('0000')}")
    print(f"    取款200: {account.withdraw(200, '0000')}")
    print(f"    交易次数: {account.transaction_count}")
    
    # 访问控制演示
    print("\n  访问控制演示:")
    print(f"    直接访问_balance: {account._balance}")  # 可以但不建议
    
    # 私有属性访问（会失败）
    try:
        print(f"    直接访问__pin: {account.__pin}")
    except AttributeError as e:
        print(f"    私有属性访问失败: {e}")
    
    # 通过名称修饰访问私有属性（不推荐）
    print(f"    通过名称修饰访问__pin: {account._BankAccount__pin}")
    
    print("\nQ8: 属性装饰器深度应用")
    
    class Temperature:
        """温度类，演示property的高级用法"""
        
        def __init__(self, celsius=0):
            self._celsius = celsius
        
        @property
        def celsius(self):
            """摄氏温度"""
            return self._celsius
        
        @celsius.setter
        def celsius(self, value):
            if value < -273.15:
                raise ValueError("温度不能低于绝对零度")
            self._celsius = value
        
        @property
        def fahrenheit(self):
            """华氏温度（只读计算属性）"""
            return self._celsius * 9/5 + 32
        
        @fahrenheit.setter
        def fahrenheit(self, value):
            self.celsius = (value - 32) * 5/9
        
        @property
        def kelvin(self):
            """开尔文温度"""
            return self._celsius + 273.15
        
        @kelvin.setter
        def kelvin(self, value):
            self.celsius = value - 273.15
        
        def __str__(self):
            return f"Temperature({self.celsius:.1f}°C, {self.fahrenheit:.1f}°F, {self.kelvin:.1f}K)"
    
    # 演示属性装饰器
    temp = Temperature(25)
    print(f"  初始温度: {temp}")
    
    # 通过不同属性设置温度
    temp.fahrenheit = 100  # 设置华氏度
    print(f"  设置100°F后: {temp}")
    
    temp.kelvin = 300  # 设置开尔文度
    print(f"  设置300K后: {temp}")
    
    # 验证数据验证
    try:
        temp.celsius = -300
    except ValueError as e:
        print(f"  温度验证: {e}")
    
    print("\nQ9: 描述符协议")
    
    class ValidatedAttribute:
        """描述符：验证属性值"""
        
        def __init__(self, validator, default=None):
            self.validator = validator
            self.default = default
            self.name = None
        
        def __set_name__(self, owner, name):
            self.name = name
        
        def __get__(self, obj, objtype=None):
            if obj is None:
                return self
            return obj.__dict__.get(self.name, self.default)
        
        def __set__(self, obj, value):
            if self.validator(value):
                obj.__dict__[self.name] = value
            else:
                raise ValueError(f"Invalid value for {self.name}: {value}")
        
        def __delete__(self, obj):
            if self.name in obj.__dict__:
                del obj.__dict__[self.name]
    
    class Person:
        """使用描述符验证的人员类"""
        
        # 使用描述符
        name = ValidatedAttribute(
            lambda x: isinstance(x, str) and len(x) > 0,
            default="Unknown"
        )
        age = ValidatedAttribute(
            lambda x: isinstance(x, int) and 0 <= x <= 150,
            default=0
        )
        email = ValidatedAttribute(
            lambda x: isinstance(x, str) and "@" in x,
            default=""
        )
        
        def __init__(self, name, age, email):
            self.name = name
            self.age = age
            self.email = email
        
        def __str__(self):
            return f"Person(name={self.name}, age={self.age}, email={self.email})"
    
    # 演示描述符
    print("  描述符演示:")
    person = Person("张三", 25, "zhangsan@example.com")
    print(f"    正常创建: {person}")
    
    # 修改属性
    person.age = 30
    print(f"    修改年龄后: {person}")
    
    # 验证错误
    try:
        person.age = -5
    except ValueError as e:
        print(f"    年龄验证错误: {e}")
    
    try:
        person.email = "invalid-email"
    except ValueError as e:
        print(f"    邮箱验证错误: {e}")

# 运行封装
encapsulation()

# ============================================================================
# 4. 抽象类和接口
# ============================================================================
print("\n\n🎭 4. 抽象类和接口")
print("-" * 50)

def abstract_classes_interfaces():
    """抽象类和接口面试题"""
    
    print("Q10: 抽象基类（ABC）")
    
    from abc import ABC, abstractmethod, abstractproperty
    
    class Shape(ABC):
        """抽象形状类"""
        
        def __init__(self, name):
            self.name = name
        
        @abstractmethod
        def area(self):
            """计算面积（必须实现）"""
            pass
        
        @abstractmethod
        def perimeter(self):
            """计算周长（必须实现）"""
            pass
        
        @property
        @abstractmethod
        def description(self):
            """形状描述（抽象属性）"""
            pass
        
        # 具体方法（可以直接使用）
        def info(self):
            return f"{self.name}: 面积={self.area():.2f}, 周长={self.perimeter():.2f}"
    
    class Circle(Shape):
        """圆形类"""
        
        def __init__(self, radius):
            super().__init__("圆形")
            self.radius = radius
        
        def area(self):
            return 3.14159 * self.radius ** 2
        
        def perimeter(self):
            return 2 * 3.14159 * self.radius
        
        @property
        def description(self):
            return f"半径为{self.radius}的圆形"
    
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
        
        @property
        def description(self):
            return f"{self.width}x{self.height}的矩形"
    
    # 演示抽象类
    shapes = [
        Circle(5),
        Rectangle(4, 6)
    ]
    
    print("  抽象类演示:")
    for shape in shapes:
        print(f"    {shape.description}")
        print(f"    {shape.info()}")
    
    # 尝试创建抽象类实例（会失败）
    try:
        abstract_shape = Shape("抽象形状")
    except TypeError as e:
        print(f"    创建抽象类实例失败: {e}")
    
    print("\nQ11: Protocol协议（类型提示中的接口）")
    
    from typing import Protocol, runtime_checkable
    
    @runtime_checkable
    class Drawable(Protocol):
        """可绘制协议"""
        
        def draw(self) -> str:
            """绘制方法"""
            ...
        
        @property
        def color(self) -> str:
            """颜色属性"""
            ...
    
    @runtime_checkable
    class Movable(Protocol):
        """可移动协议"""
        
        def move(self, x: int, y: int) -> None:
            """移动方法"""
            ...
        
        @property
        def position(self) -> tuple:
            """位置属性"""
            ...
    
    class Button:
        """按钮类（隐式实现协议）"""
        
        def __init__(self, text, color="blue"):
            self.text = text
            self._color = color
            self._position = (0, 0)
        
        def draw(self):
            return f"绘制{self._color}按钮: {self.text}"
        
        @property
        def color(self):
            return self._color
        
        def move(self, x, y):
            self._position = (x, y)
        
        @property
        def position(self):
            return self._position
    
    class Icon:
        """图标类"""
        
        def __init__(self, name, color="gray"):
            self.name = name
            self._color = color
            self._position = (0, 0)
        
        def draw(self):
            return f"绘制{self._color}图标: {self.name}"
        
        @property
        def color(self):
            return self._color
        
        def move(self, x, y):
            self._position = (x, y)
        
        @property
        def position(self):
            return self._position
    
    # 演示Protocol
    button = Button("确定", "green")
    icon = Icon("home", "red")
    
    # 检查类型
    print("  Protocol演示:")
    print(f"    Button是Drawable: {isinstance(button, Drawable)}")
    print(f"    Button是Movable: {isinstance(button, Movable)}")
    print(f"    Icon是Drawable: {isinstance(icon, Drawable)}")
    
    # 多态使用
    drawable_objects = [button, icon]
    
    for obj in drawable_objects:
        if isinstance(obj, Drawable):
            print(f"    {obj.draw()}")
        if isinstance(obj, Movable):
            obj.move(10, 20)
            print(f"    移动到位置: {obj.position}")
    
    print("\nQ12: 多重继承的接口实现")
    
    class Flyable(ABC):
        """可飞行接口"""
        
        @abstractmethod
        def fly(self):
            pass
        
        @abstractmethod
        def land(self):
            pass
    
    class Swimmable(ABC):
        """可游泳接口"""
        
        @abstractmethod
        def swim(self):
            pass
        
        @abstractmethod
        def dive(self):
            pass
    
    class Animal(ABC):
        """动物抽象基类"""
        
        def __init__(self, name):
            self.name = name
        
        @abstractmethod
        def make_sound(self):
            pass
        
        def sleep(self):
            return f"{self.name}正在睡觉"
    
    class Duck(Animal, Flyable, Swimmable):
        """鸭子类：实现多个接口"""
        
        def __init__(self, name):
            super().__init__(name)
        
        def make_sound(self):
            return f"{self.name}: 嘎嘎！"
        
        def fly(self):
            return f"{self.name}正在飞翔"
        
        def land(self):
            return f"{self.name}正在降落"
        
        def swim(self):
            return f"{self.name}正在游泳"
        
        def dive(self):
            return f"{self.name}正在潜水"
    
    class Penguin(Animal, Swimmable):
        """企鹅类：只实现游泳接口"""
        
        def __init__(self, name):
            super().__init__(name)
        
        def make_sound(self):
            return f"{self.name}: 嘎嘎嘎！"
        
        def swim(self):
            return f"{self.name}正在优雅地游泳"
        
        def dive(self):
            return f"{self.name}正在深度潜水"
    
    # 演示多接口实现
    duck = Duck("唐老鸭")
    penguin = Penguin("皇帝企鹅")
    
    animals = [duck, penguin]
    
    print("  多接口实现演示:")
    for animal in animals:
        print(f"    {animal.make_sound()}")
        
        if isinstance(animal, Flyable):
            print(f"    {animal.fly()}")
            print(f"    {animal.land()}")
        
        if isinstance(animal, Swimmable):
            print(f"    {animal.swim()}")
            print(f"    {animal.dive()}")
        
        print(f"    {animal.sleep()}")
        print()

# 运行抽象类和接口
abstract_classes_interfaces()

# ============================================================================
# 5. 设计模式在OOP中的应用
# ============================================================================
print("\n\n🎨 5. 设计模式在OOP中的应用")
print("-" * 50)

def design_patterns_oop():
    """OOP设计模式面试题"""
    
    print("Q13: 单例模式的多种实现")
    
    # 实现1：装饰器实现
    def singleton(cls):
        instances = {}
        def get_instance(*args, **kwargs):
            if cls not in instances:
                instances[cls] = cls(*args, **kwargs)
            return instances[cls]
        return get_instance
    
    @singleton
    class DatabaseConnection:
        def __init__(self):
            self.connection_string = "数据库连接"
            print("创建数据库连接")
        
        def query(self, sql):
            return f"执行查询: {sql}"
    
    # 实现2：__new__方法实现
    class Logger:
        _instance = None
        
        def __new__(cls):
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance.initialized = False
            return cls._instance
        
        def __init__(self):
            if not self.initialized:
                self.logs = []
                self.initialized = True
                print("初始化日志器")
        
        def log(self, message):
            self.logs.append(message)
            print(f"记录日志: {message}")
    
    # 实现3：元类实现
    class SingletonMeta(type):
        _instances = {}
        
        def __call__(cls, *args, **kwargs):
            if cls not in cls._instances:
                cls._instances[cls] = super().__call__(*args, **kwargs)
            return cls._instances[cls]
    
    class ConfigManager(metaclass=SingletonMeta):
        def __init__(self):
            self.config = {}
            print("创建配置管理器")
        
        def set_config(self, key, value):
            self.config[key] = value
        
        def get_config(self, key):
            return self.config.get(key)
    
    # 演示单例模式
    print("  单例模式演示:")
    
    # 装饰器单例
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    print(f"    装饰器单例相同实例: {db1 is db2}")
    
    # __new__单例
    logger1 = Logger()
    logger2 = Logger()
    print(f"    __new__单例相同实例: {logger1 is logger2}")
    logger1.log("测试消息")
    print(f"    logger2的日志: {logger2.logs}")
    
    # 元类单例
    config1 = ConfigManager()
    config2 = ConfigManager()
    print(f"    元类单例相同实例: {config1 is config2}")
    
    print("\nQ14: 工厂模式")
    
    # 简单工厂
    class ShapeFactory:
        @staticmethod
        def create_shape(shape_type, *args):
            if shape_type.lower() == "circle":
                return Circle(*args)
            elif shape_type.lower() == "rectangle":
                return Rectangle(*args)
            else:
                raise ValueError(f"未知形状类型: {shape_type}")
    
    # 抽象工厂
    class UIFactory(ABC):
        @abstractmethod
        def create_button(self):
            pass
        
        @abstractmethod
        def create_window(self):
            pass
    
    class WindowsUIFactory(UIFactory):
        def create_button(self):
            return WindowsButton()
        
        def create_window(self):
            return WindowsWindow()
    
    class MacUIFactory(UIFactory):
        def create_button(self):
            return MacButton()
        
        def create_window(self):
            return MacWindow()
    
    class WindowsButton:
        def render(self):
            return "渲染Windows按钮"
    
    class MacButton:
        def render(self):
            return "渲染Mac按钮"
    
    class WindowsWindow:
        def display(self):
            return "显示Windows窗口"
    
    class MacWindow:
        def display(self):
            return "显示Mac窗口"
    
    # 演示工厂模式
    print("  工厂模式演示:")
    
    # 简单工厂
    circle = ShapeFactory.create_shape("circle", 5)
    rectangle = ShapeFactory.create_shape("rectangle", 4, 6)
    print(f"    简单工厂创建: {circle.description}, {rectangle.description}")
    
    # 抽象工厂
    factories = {
        "windows": WindowsUIFactory(),
        "mac": MacUIFactory()
    }
    
    for platform, factory in factories.items():
        button = factory.create_button()
        window = factory.create_window()
        print(f"    {platform.upper()}: {button.render()}, {window.display()}")
    
    print("\nQ15: 观察者模式")
    
    class Subject:
        """被观察者（主题）"""
        
        def __init__(self):
            self._observers = []
            self._state = None
        
        def attach(self, observer):
            """添加观察者"""
            if observer not in self._observers:
                self._observers.append(observer)
        
        def detach(self, observer):
            """移除观察者"""
            if observer in self._observers:
                self._observers.remove(observer)
        
        def notify(self):
            """通知所有观察者"""
            for observer in self._observers:
                observer.update(self)
        
        @property
        def state(self):
            return self._state
        
        @state.setter
        def state(self, value):
            self._state = value
            self.notify()
    
    class Observer(ABC):
        """观察者抽象类"""
        
        @abstractmethod
        def update(self, subject):
            pass
    
    class EmailNotifier(Observer):
        """邮件通知观察者"""
        
        def __init__(self, name):
            self.name = name
        
        def update(self, subject):
            print(f"    邮件通知 {self.name}: 状态变更为 {subject.state}")
    
    class SMSNotifier(Observer):
        """短信通知观察者"""
        
        def __init__(self, phone):
            self.phone = phone
        
        def update(self, subject):
            print(f"    短信通知 {self.phone}: 状态变更为 {subject.state}")
    
    class LogObserver(Observer):
        """日志观察者"""
        
        def update(self, subject):
            print(f"    日志记录: 系统状态变更为 {subject.state}")
    
    # 演示观察者模式
    print("  观察者模式演示:")
    
    # 创建主题和观察者
    system = Subject()
    email_notifier = EmailNotifier("admin@example.com")
    sms_notifier = SMSNotifier("138****8888")
    log_observer = LogObserver()
    
    # 添加观察者
    system.attach(email_notifier)
    system.attach(sms_notifier)
    system.attach(log_observer)
    
    # 状态变更触发通知
    print("    状态变更为'运行中':")
    system.state = "运行中"
    
    print("\n    状态变更为'维护中':")
    system.state = "维护中"
    
    # 移除观察者
    system.detach(sms_notifier)
    print("\n    移除短信通知后，状态变更为'正常':")
    system.state = "正常"

# 运行设计模式
design_patterns_oop()

# ============================================================================
# 6. OOP面试技巧总结
# ============================================================================
print("\n\n🎯 6. OOP面试技巧总结")
print("-" * 50)

def oop_interview_tips():
    """OOP面试技巧总结"""
    
    print("🏆 面向对象编程面试要点:")
    
    key_concepts = {
        "核心概念": [
            "封装：隐藏内部实现，提供公共接口",
            "继承：代码重用和is-a关系建模", 
            "多态：同一接口的不同实现",
            "抽象：提取共同特征，忽略具体细节"
        ],
        "Python特性": [
            "一切皆对象：类、函数、模块都是对象",
            "动态类型：运行时确定类型",
            "多重继承和MRO：方法解析顺序",
            "描述符协议：attribute access的底层机制"
        ],
        "设计原则": [
            "单一职责原则：一个类只负责一个功能领域",
            "开闭原则：对扩展开放，对修改关闭",
            "里氏替换原则：子类可以替换父类",
            "组合优于继承：prefer composition over inheritance"
        ],
        "常见模式": [
            "单例模式：确保类只有一个实例",
            "工厂模式：创建对象的统一接口",
            "观察者模式：对象间的一对多依赖",
            "装饰器模式：动态添加对象功能"
        ]
    }
    
    for category, items in key_concepts.items():
        print(f"\n{category}:")
        for item in items:
            print(f"  • {item}")
    
    print("\n💡 面试答题技巧:")
    
    tips = [
        "🎯 先解释概念，再举实例",
        "🔧 对比不同实现方式的优缺点",
        "💻 能够手写代码演示核心特性",
        "🌐 结合实际项目经验谈应用",
        "🚀 讨论性能和内存影响",
        "🛠️ 知道什么时候使用什么模式"
    ]
    
    for tip in tips:
        print(f"  {tip}")
    
    print("\n🔥 高频面试问题:")
    
    hot_questions = [
        "解释Python的访问控制机制",
        "多重继承的MRO是如何工作的",
        "什么时候使用组合而不是继承",
        "如何实现单例模式，各有什么优缺点",
        "描述符协议是如何工作的",
        "抽象类和接口的区别",
        "工厂模式的应用场景",
        "观察者模式在实际项目中的应用"
    ]
    
    for i, question in enumerate(hot_questions, 1):
        print(f"  {i}. {question}")
    
    print("\n📋 代码实现要点:")
    
    implementation_points = [
        "正确使用super()调用父类方法",
        "合理使用@property装饰器",
        "理解__new__和__init__的区别",
        "掌握特殊方法（魔法方法）的实现",
        "理解类变量和实例变量的区别",
        "正确实现抽象类和抽象方法",
        "理解描述符的__get__、__set__、__delete__",
        "掌握元类的基本使用"
    ]
    
    for point in implementation_points:
        print(f"  ✓ {point}")

# 运行OOP面试技巧总结
oop_interview_tips()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 面向对象编程（OOP）面试题完成！")
    print("="*70)
    
    print("\n📊 内容覆盖:")
    coverage = [
        "✅ 类与对象：类变量、实例变量、方法类型、特殊方法",
        "✅ 继承多态：单继承、多重继承、MRO、方法重写",
        "✅ 封装控制：访问控制、属性装饰器、描述符协议",
        "✅ 抽象接口：抽象基类、Protocol、多接口实现",
        "✅ 设计模式：单例、工厂、观察者模式",
        "✅ 面试技巧：核心概念、答题策略、高频问题"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print("\n💪 OOP掌握，面试无忧！")
