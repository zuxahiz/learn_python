#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 类的基础概念

本文件介绍Python中面向对象编程的基础概念：
类的定义、实例化、属性、方法、构造函数等
"""

print("="*50)
print("Python3 类的基础概念教程")
print("="*50)

# 1. 最简单的类定义
print("\n1. 最简单的类定义")
print("-" * 30)

class EmptyClass:
    """空类示例"""
    pass

# 创建类的实例
empty_obj = EmptyClass()
print(f"空类实例: {empty_obj}")
print(f"实例类型: {type(empty_obj)}")

# 2. 带属性的类
print("\n2. 带属性的类")
print("-" * 30)

class Student:
    """学生类"""
    
    # 类属性（类变量）
    school = "Python大学"
    student_count = 0
    
    def __init__(self, name, age, student_id):
        """构造函数（初始化方法）"""
        # 实例属性（实例变量）
        self.name = name
        self.age = age
        self.student_id = student_id
        self.grades = []
        
        # 更新类属性
        Student.student_count += 1
    
    def display_info(self):
        """显示学生信息的方法"""
        print(f"姓名: {self.name}")
        print(f"年龄: {self.age}")
        print(f"学号: {self.student_id}")
        print(f"学校: {self.school}")
        if self.grades:
            print(f"成绩: {self.grades}")
    
    def add_grade(self, grade):
        """添加成绩"""
        if 0 <= grade <= 100:
            self.grades.append(grade)
            print(f"成绩 {grade} 已添加")
        else:
            print("成绩必须在0-100之间")
    
    def get_average_grade(self):
        """计算平均成绩"""
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

# 创建学生实例
student1 = Student("张三", 20, "2024001")
student2 = Student("李四", 21, "2024002")

print("学生1信息:")
student1.display_info()

print(f"\n学生2信息:")
student2.display_info()

# 添加成绩
student1.add_grade(85)
student1.add_grade(90)
student1.add_grade(88)

print(f"\n{student1.name}的平均成绩: {student1.get_average_grade():.1f}")

# 访问类属性
print(f"\n学校名称: {Student.school}")
print(f"学生总数: {Student.student_count}")

# 3. 实例属性vs类属性
print("\n3. 实例属性vs类属性")
print("-" * 30)

class Counter:
    """计数器类，演示实例属性和类属性的区别"""
    
    # 类属性
    total_count = 0
    
    def __init__(self, name):
        self.name = name
        self.instance_count = 0  # 实例属性
        Counter.total_count += 1
    
    def increment(self):
        """增加计数"""
        self.instance_count += 1
        Counter.total_count += 1
    
    def get_counts(self):
        """获取计数信息"""
        return {
            "实例计数": self.instance_count,
            "总计数": Counter.total_count
        }

# 创建多个计数器
counter1 = Counter("计数器1")
counter2 = Counter("计数器2")

print("初始状态:")
print(f"counter1: {counter1.get_counts()}")
print(f"counter2: {counter2.get_counts()}")

# 分别操作
counter1.increment()
counter1.increment()
counter2.increment()

print(f"\n操作后:")
print(f"counter1: {counter1.get_counts()}")
print(f"counter2: {counter2.get_counts()}")

# 4. 方法类型详解
print("\n4. 方法类型详解")
print("-" * 30)

class MathUtils:
    """数学工具类，演示不同类型的方法"""
    
    pi = 3.14159
    
    def __init__(self, name):
        self.name = name
    
    # 实例方法
    def instance_method(self, x):
        """实例方法，可以访问实例属性和类属性"""
        return f"{self.name}: 计算结果 = {x * 2}"
    
    # 类方法
    @classmethod
    def class_method(cls, radius):
        """类方法，使用@classmethod装饰器"""
        area = cls.pi * radius ** 2
        return f"圆面积: {area:.2f}"
    
    # 静态方法
    @staticmethod
    def static_method(a, b):
        """静态方法，使用@staticmethod装饰器"""
        return f"两数之和: {a + b}"
    
    # 私有方法（约定以下划线开头）
    def _private_method(self):
        """私有方法（约定）"""
        return "这是私有方法"
    
    def call_private(self):
        """公共方法调用私有方法"""
        return self._private_method()

# 创建实例并测试不同方法
math_util = MathUtils("工具1")

# 实例方法调用
print(f"实例方法: {math_util.instance_method(5)}")

# 类方法调用（可以通过类或实例调用）
print(f"类方法（通过类）: {MathUtils.class_method(3)}")
print(f"类方法（通过实例）: {math_util.class_method(4)}")

# 静态方法调用（可以通过类或实例调用）
print(f"静态方法（通过类）: {MathUtils.static_method(10, 20)}")
print(f"静态方法（通过实例）: {math_util.static_method(15, 25)}")

# 私有方法调用
print(f"私有方法: {math_util.call_private()}")

# 5. 属性访问控制
print("\n5. 属性访问控制")
print("-" * 30)

class BankAccount:
    """银行账户类，演示属性访问控制"""
    
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number  # 公共属性
        self._balance = initial_balance       # 受保护属性（约定）
        self.__pin = "1234"                   # 私有属性（名称修饰）
    
    def deposit(self, amount):
        """存款"""
        if amount > 0:
            self._balance += amount
            print(f"存款 ¥{amount}，余额: ¥{self._balance}")
        else:
            print("存款金额必须大于0")
    
    def withdraw(self, amount, pin):
        """取款"""
        if pin != self.__pin:
            print("PIN码错误")
            return False
        
        if amount <= 0:
            print("取款金额必须大于0")
            return False
        
        if amount > self._balance:
            print("余额不足")
            return False
        
        self._balance -= amount
        print(f"取款 ¥{amount}，余额: ¥{self._balance}")
        return True
    
    def get_balance(self, pin):
        """查询余额"""
        if pin == self.__pin:
            return self._balance
        else:
            print("PIN码错误")
            return None
    
    def change_pin(self, old_pin, new_pin):
        """修改PIN码"""
        if old_pin == self.__pin:
            self.__pin = new_pin
            print("PIN码修改成功")
        else:
            print("原PIN码错误")

# 创建银行账户
account = BankAccount("123456789", 1000)

print("银行账户操作:")
account.deposit(500)
account.withdraw(200, "1234")

# 访问公共属性
print(f"账户号码: {account.account_number}")

# 访问受保护属性（不推荐，但可以）
print(f"余额（受保护属性）: {account._balance}")

# 尝试访问私有属性
try:
    print(account.__pin)  # 这会失败
except AttributeError as e:
    print(f"无法访问私有属性: {e}")

# 通过名称修饰访问私有属性（不推荐）
print(f"私有属性（通过名称修饰）: {account._BankAccount__pin}")

# 6. 属性装饰器预览
print("\n6. 属性装饰器预览")
print("-" * 30)

class Temperature:
    """温度类，演示property装饰器的基础用法"""
    
    def __init__(self, celsius=0):
        self._celsius = celsius
    
    @property
    def celsius(self):
        """获取摄氏温度"""
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        """设置摄氏温度"""
        if value < -273.15:
            raise ValueError("温度不能低于绝对零度")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        """获取华氏温度"""
        return self._celsius * 9/5 + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """设置华氏温度"""
        self.celsius = (value - 32) * 5/9

# 使用属性装饰器
temp = Temperature(25)
print(f"摄氏温度: {temp.celsius}°C")
print(f"华氏温度: {temp.fahrenheit}°F")

# 修改温度
temp.fahrenheit = 100
print(f"设置华氏温度100°F后:")
print(f"摄氏温度: {temp.celsius:.1f}°C")
print(f"华氏温度: {temp.fahrenheit}°F")

# 7. 类的字符串表示
print("\n7. 类的字符串表示")
print("-" * 30)

class Book:
    """图书类，演示字符串表示方法"""
    
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
    
    def __str__(self):
        """用户友好的字符串表示"""
        return f"《{self.title}》 - {self.author}"
    
    def __repr__(self):
        """开发者友好的字符串表示"""
        return f"Book('{self.title}', '{self.author}', {self.price})"

# 创建图书实例
book = Book("Python编程", "张三", 59.9)

print(f"str表示: {str(book)}")
print(f"repr表示: {repr(book)}")
print(f"直接打印: {book}")  # 使用__str__

# 8. 实践练习
print("\n8. 实践练习")
print("-" * 30)

class Rectangle:
    """矩形类练习"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        """计算面积"""
        return self.width * self.height
    
    def perimeter(self):
        """计算周长"""
        return 2 * (self.width + self.height)
    
    def is_square(self):
        """判断是否为正方形"""
        return self.width == self.height
    
    def __str__(self):
        return f"矩形({self.width} × {self.height})"

# 创建矩形
rect1 = Rectangle(5, 3)
rect2 = Rectangle(4, 4)

print(f"矩形1: {rect1}")
print(f"  面积: {rect1.area()}")
print(f"  周长: {rect1.perimeter()}")
print(f"  是否为正方形: {rect1.is_square()}")

print(f"\n矩形2: {rect2}")
print(f"  面积: {rect2.area()}")
print(f"  周长: {rect2.perimeter()}")
print(f"  是否为正方形: {rect2.is_square()}")

class Circle:
    """圆形类练习"""
    
    pi = 3.14159
    
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        """获取半径"""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """设置半径"""
        if value <= 0:
            raise ValueError("半径必须大于0")
        self._radius = value
    
    @property
    def area(self):
        """计算面积"""
        return self.pi * self._radius ** 2
    
    @property
    def circumference(self):
        """计算周长"""
        return 2 * self.pi * self._radius
    
    def __str__(self):
        return f"圆形(半径: {self._radius})"

# 创建圆形
circle = Circle(5)
print(f"\n圆形: {circle}")
print(f"  面积: {circle.area:.2f}")
print(f"  周长: {circle.circumference:.2f}")

# 修改半径
circle.radius = 3
print(f"\n修改半径后: {circle}")
print(f"  面积: {circle.area:.2f}")
print(f"  周长: {circle.circumference:.2f}")

class Student2:
    """改进的学生类"""
    
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self._subjects = {}
    
    def add_subject(self, subject, grade):
        """添加科目成绩"""
        if not (0 <= grade <= 100):
            raise ValueError("成绩必须在0-100之间")
        self._subjects[subject] = grade
        print(f"已添加 {subject}: {grade}分")
    
    def get_average(self):
        """计算平均成绩"""
        if not self._subjects:
            return 0
        return sum(self._subjects.values()) / len(self._subjects)
    
    def get_gpa(self):
        """计算GPA（简化版）"""
        if not self._subjects:
            return 0.0
        
        total_points = 0
        for grade in self._subjects.values():
            if grade >= 90:
                points = 4.0
            elif grade >= 80:
                points = 3.0
            elif grade >= 70:
                points = 2.0
            elif grade >= 60:
                points = 1.0
            else:
                points = 0.0
            total_points += points
        
        return total_points / len(self._subjects)
    
    def __str__(self):
        return f"学生: {self.name} (学号: {self.student_id})"

# 创建改进的学生
student = Student2("王五", "2024003")
student.add_subject("数学", 95)
student.add_subject("英语", 88)
student.add_subject("物理", 92)

print(f"\n{student}")
print(f"平均成绩: {student.get_average():.1f}")
print(f"GPA: {student.get_gpa():.2f}")

print("\n" + "="*50)
print("类的基础概念教程完成！")
print("="*50)
