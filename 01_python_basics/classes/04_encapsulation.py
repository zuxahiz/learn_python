#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3面向对象编程 - 封装

本文件介绍Python中的封装概念：访问控制、属性管理、
getter/setter方法、property装饰器等封装技术
"""

print("="*50)
print("Python3 封装教程")
print("="*50)

# 1. 基本封装概念
print("\n1. 基本封装概念")
print("-" * 30)

class BankAccount:
    """银行账户类 - 演示基本封装"""
    
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number  # 公共属性
        self._balance = initial_balance       # 受保护属性
        self.__pin = "1234"                   # 私有属性
        self.__transaction_history = []       # 私有属性
    
    def deposit(self, amount):
        """存款方法"""
        if amount > 0:
            self._balance += amount
            self.__transaction_history.append(f"存款: +{amount}")
            print(f"存款成功，当前余额: {self._balance}")
        else:
            print("存款金额必须大于0")
    
    def withdraw(self, amount, pin):
        """取款方法"""
        if not self.__verify_pin(pin):
            print("PIN码错误")
            return False
        
        if amount <= 0:
            print("取款金额必须大于0")
            return False
        
        if amount > self._balance:
            print("余额不足")
            return False
        
        self._balance -= amount
        self.__transaction_history.append(f"取款: -{amount}")
        print(f"取款成功，当前余额: {self._balance}")
        return True
    
    def get_balance(self, pin):
        """查询余额"""
        if self.__verify_pin(pin):
            return self._balance
        else:
            print("PIN码错误")
            return None
    
    def __verify_pin(self, pin):
        """私有方法：验证PIN码"""
        return pin == self.__pin
    
    def change_pin(self, old_pin, new_pin):
        """修改PIN码"""
        if self.__verify_pin(old_pin):
            self.__pin = new_pin
            print("PIN码修改成功")
        else:
            print("原PIN码错误")
    
    def get_transaction_history(self, pin):
        """获取交易历史"""
        if self.__verify_pin(pin):
            return self.__transaction_history.copy()
        else:
            print("PIN码错误")
            return []

# 测试封装
account = BankAccount("123456789", 1000)
print(f"账户号: {account.account_number}")

# 正常操作
account.deposit(500)
account.withdraw(200, "1234")
print(f"余额: {account.get_balance('1234')}")

# 错误操作
account.withdraw(100, "wrong_pin")

# 访问属性演示
print(f"\n访问属性演示:")
print(f"公共属性 account_number: {account.account_number}")
print(f"受保护属性 _balance: {account._balance}")  # 可以访问，但不推荐

# 尝试访问私有属性
try:
    print(account.__pin)  # 这会失败
except AttributeError:
    print("无法直接访问私有属性 __pin")

# 通过名称修饰访问（不推荐）
print(f"名称修饰访问: {account._BankAccount__pin}")

# 2. Property装饰器
print("\n2. Property装饰器")
print("-" * 30)

class Temperature:
    """温度类 - 演示property装饰器"""
    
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
            raise ValueError("温度不能低于绝对零度(-273.15°C)")
        self._celsius = value
    
    @celsius.deleter
    def celsius(self, value):
        """删除温度（重置为0）"""
        print("温度已重置")
        self._celsius = 0
    
    @property
    def fahrenheit(self):
        """获取华氏温度"""
        return self._celsius * 9/5 + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """设置华氏温度"""
        self.celsius = (value - 32) * 5/9
    
    @property
    def kelvin(self):
        """获取开尔文温度"""
        return self._celsius + 273.15
    
    @kelvin.setter
    def kelvin(self, value):
        """设置开尔文温度"""
        self.celsius = value - 273.15

# 测试property装饰器
temp = Temperature(25)
print(f"初始温度: {temp.celsius}°C")
print(f"华氏温度: {temp.fahrenheit}°F")
print(f"开尔文温度: {temp.kelvin}K")

# 修改温度
temp.fahrenheit = 100
print(f"设置华氏温度100°F后:")
print(f"摄氏温度: {temp.celsius:.1f}°C")

temp.kelvin = 300
print(f"设置开尔文温度300K后:")
print(f"摄氏温度: {temp.celsius:.1f}°C")

# 验证输入
try:
    temp.celsius = -300  # 这会抛出异常
except ValueError as e:
    print(f"温度验证错误: {e}")

# 3. 描述符（Descriptor）
print("\n3. 描述符（Descriptor）")
print("-" * 30)

class ValidatedAttribute:
    """验证属性描述符"""
    
    def __init__(self, validation_func, error_msg):
        self.validation_func = validation_func
        self.error_msg = error_msg
        self.name = None
    
    def __set_name__(self, owner, name):
        self.name = f"_{name}"
    
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.name, None)
    
    def __set__(self, obj, value):
        if not self.validation_func(value):
            raise ValueError(self.error_msg)
        setattr(obj, self.name, value)

class Person:
    """人员类 - 使用描述符验证"""
    
    # 使用描述符
    age = ValidatedAttribute(
        lambda x: isinstance(x, int) and 0 <= x <= 150,
        "年龄必须是0-150之间的整数"
    )
    
    name = ValidatedAttribute(
        lambda x: isinstance(x, str) and len(x.strip()) > 0,
        "姓名必须是非空字符串"
    )
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"Person(name='{self.name}', age={self.age})"

# 测试描述符
person = Person("张三", 25)
print(f"创建人员: {person}")

# 修改属性
person.age = 30
print(f"修改年龄后: {person}")

# 验证错误
try:
    person.age = 200  # 这会抛出异常
except ValueError as e:
    print(f"年龄验证错误: {e}")

try:
    person.name = ""  # 这会抛出异常
except ValueError as e:
    print(f"姓名验证错误: {e}")

# 4. 数据类与封装
print("\n4. 数据类与封装")
print("-" * 30)

from dataclasses import dataclass, field
from typing import List

@dataclass
class Product:
    """产品数据类"""
    name: str
    price: float = field()
    category: str = "未分类"
    _stock: int = field(default=0, repr=False)  # 私有字段
    _sales_history: List[int] = field(default_factory=list, repr=False)
    
    def __post_init__(self):
        """初始化后处理"""
        if self.price < 0:
            raise ValueError("价格不能为负数")
    
    @property
    def stock(self):
        """库存属性"""
        return self._stock
    
    @stock.setter
    def stock(self, value):
        """设置库存"""
        if value < 0:
            raise ValueError("库存不能为负数")
        self._stock = value
    
    def sell(self, quantity):
        """销售产品"""
        if quantity <= 0:
            raise ValueError("销售数量必须大于0")
        if quantity > self._stock:
            raise ValueError("库存不足")
        
        self._stock -= quantity
        self._sales_history.append(quantity)
        return f"售出 {quantity} 个 {self.name}"
    
    def restock(self, quantity):
        """补充库存"""
        if quantity <= 0:
            raise ValueError("补充数量必须大于0")
        self._stock += quantity
        return f"补充库存 {quantity} 个"
    
    def get_total_sales(self):
        """获取总销量"""
        return sum(self._sales_history)

# 测试数据类
product = Product("笔记本电脑", 5999.0, "电子产品")
product.stock = 50

print(f"产品信息: {product}")
print(product.sell(5))
print(product.restock(10))
print(f"当前库存: {product.stock}")
print(f"总销量: {product.get_total_sales()}")

# 5. 单例模式封装
print("\n5. 单例模式封装")
print("-" * 30)

class Singleton:
    """单例模式基类"""
    _instances = {}
    
    def __new__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__new__(cls)
        return cls._instances[cls]

class DatabaseConnection(Singleton):
    """数据库连接单例"""
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self._connection_string = "默认数据库连接"
            self._is_connected = False
            self.initialized = True
    
    def connect(self, connection_string):
        """连接数据库"""
        self._connection_string = connection_string
        self._is_connected = True
        print(f"连接到数据库: {connection_string}")
    
    def disconnect(self):
        """断开连接"""
        self._is_connected = False
        print("数据库连接已断开")
    
    @property
    def is_connected(self):
        """检查连接状态"""
        return self._is_connected
    
    def execute_query(self, query):
        """执行查询"""
        if not self._is_connected:
            raise RuntimeError("未连接到数据库")
        return f"执行查询: {query}"

# 测试单例模式
db1 = DatabaseConnection()
db2 = DatabaseConnection()

print(f"db1 is db2: {db1 is db2}")  # True

db1.connect("mysql://localhost:3306/test")
print(f"db2连接状态: {db2.is_connected}")  # True

# 6. 上下文管理器封装
print("\n6. 上下文管理器封装")
print("-" * 30)

class FileManager:
    """文件管理器 - 演示上下文管理器"""
    
    def __init__(self, filename, mode='r'):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        """进入上下文"""
        print(f"打开文件: {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_value, traceback):
        """退出上下文"""
        if self.file:
            print(f"关闭文件: {self.filename}")
            self.file.close()
        
        if exc_type:
            print(f"处理异常: {exc_type.__name__}: {exc_value}")
            return False  # 不抑制异常

# 使用上下文管理器
try:
    with FileManager("test.txt", "w") as f:
        f.write("测试内容")
        # 文件会自动关闭
except FileNotFoundError:
    print("文件操作失败")

# 7. 访问控制装饰器
print("\n7. 访问控制装饰器")
print("-" * 30)

def private_method(func):
    """私有方法装饰器"""
    def wrapper(self, *args, **kwargs):
        # 获取调用栈信息
        import inspect
        frame = inspect.currentframe().f_back
        caller_class = frame.f_locals.get('self').__class__
        
        # 检查是否从同一个类内部调用
        if caller_class != self.__class__:
            raise AttributeError(f"'{func.__name__}' 是私有方法")
        
        return func(self, *args, **kwargs)
    return wrapper

def require_auth(func):
    """需要认证的装饰器"""
    def wrapper(self, *args, **kwargs):
        if not getattr(self, '_authenticated', False):
            raise PermissionError("需要先进行认证")
        return func(self, *args, **kwargs)
    return wrapper

class SecureService:
    """安全服务类"""
    
    def __init__(self):
        self._authenticated = False
        self._secret_data = "机密信息"
    
    def login(self, username, password):
        """登录认证"""
        if username == "admin" and password == "secret":
            self._authenticated = True
            print("登录成功")
        else:
            print("登录失败")
    
    def logout(self):
        """登出"""
        self._authenticated = False
        print("已登出")
    
    @require_auth
    def get_secret_data(self):
        """获取机密数据"""
        return self._secret_data
    
    @private_method
    def _internal_process(self):
        """内部处理方法"""
        return "内部处理完成"
    
    def public_method(self):
        """公共方法"""
        return self._internal_process()

# 测试访问控制
service = SecureService()

# 未认证访问
try:
    service.get_secret_data()
except PermissionError as e:
    print(f"访问被拒绝: {e}")

# 认证后访问
service.login("admin", "secret")
print(f"机密数据: {service.get_secret_data()}")

# 公共方法可以调用私有方法
print(service.public_method())

# 8. 实际应用：购物车系统
print("\n8. 实际应用：购物车系统")
print("-" * 40)

class ShoppingCart:
    """购物车类 - 综合封装示例"""
    
    def __init__(self, customer_id):
        self._customer_id = customer_id
        self._items = {}  # {product_id: {'name': str, 'price': float, 'quantity': int}}
        self._discount_rate = 0.0
        self.__total_value = 0.0
    
    @property
    def customer_id(self):
        """客户ID（只读）"""
        return self._customer_id
    
    @property
    def item_count(self):
        """商品种类数量"""
        return len(self._items)
    
    @property
    def total_quantity(self):
        """商品总数量"""
        return sum(item['quantity'] for item in self._items.values())
    
    def add_item(self, product_id, name, price, quantity=1):
        """添加商品"""
        if quantity <= 0:
            raise ValueError("数量必须大于0")
        if price < 0:
            raise ValueError("价格不能为负数")
        
        if product_id in self._items:
            self._items[product_id]['quantity'] += quantity
        else:
            self._items[product_id] = {
                'name': name,
                'price': price,
                'quantity': quantity
            }
        
        self.__update_total()
        print(f"添加商品: {name} x{quantity}")
    
    def remove_item(self, product_id):
        """移除商品"""
        if product_id in self._items:
            removed_item = self._items.pop(product_id)
            self.__update_total()
            print(f"移除商品: {removed_item['name']}")
        else:
            print("商品不在购物车中")
    
    def update_quantity(self, product_id, new_quantity):
        """更新商品数量"""
        if product_id not in self._items:
            raise KeyError("商品不在购物车中")
        
        if new_quantity <= 0:
            self.remove_item(product_id)
        else:
            old_quantity = self._items[product_id]['quantity']
            self._items[product_id]['quantity'] = new_quantity
            self.__update_total()
            print(f"更新数量: {self._items[product_id]['name']} {old_quantity} -> {new_quantity}")
    
    def apply_discount(self, rate):
        """应用折扣"""
        if not 0 <= rate <= 1:
            raise ValueError("折扣率必须在0-1之间")
        self._discount_rate = rate
        self.__update_total()
        print(f"应用折扣: {rate*100}%")
    
    def __update_total(self):
        """私有方法：更新总价"""
        subtotal = sum(
            item['price'] * item['quantity'] 
            for item in self._items.values()
        )
        self.__total_value = subtotal * (1 - self._discount_rate)
    
    def get_total(self):
        """获取总价"""
        return self.__total_value
    
    def get_items_summary(self):
        """获取商品摘要"""
        summary = []
        for product_id, item in self._items.items():
            summary.append(
                f"{item['name']}: ¥{item['price']} x{item['quantity']} = ¥{item['price'] * item['quantity']}"
            )
        return summary
    
    def clear(self):
        """清空购物车"""
        self._items.clear()
        self.__update_total()
        print("购物车已清空")

# 测试购物车系统
cart = ShoppingCart("user123")

# 添加商品
cart.add_item("p001", "Python编程书", 59.9, 2)
cart.add_item("p002", "机械键盘", 299.0, 1)
cart.add_item("p003", "鼠标", 89.0, 1)

# 查看购物车
print(f"\n购物车摘要 (客户: {cart.customer_id}):")
for item in cart.get_items_summary():
    print(f"  {item}")

print(f"商品种类: {cart.item_count}")
print(f"总数量: {cart.total_quantity}")
print(f"总价: ¥{cart.get_total():.2f}")

# 应用折扣
cart.apply_discount(0.1)  # 10%折扣
print(f"折扣后总价: ¥{cart.get_total():.2f}")

# 更新数量
cart.update_quantity("p001", 3)
print(f"更新后总价: ¥{cart.get_total():.2f}")

print("\n" + "="*50)
print("封装教程完成！")
print("="*50)
