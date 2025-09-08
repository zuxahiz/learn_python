#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python3基础语法教程 - 异常处理

本文件介绍Python中的异常处理机制：try/except/else/finally、
自定义异常、异常链、调试技巧等
"""

import traceback
import logging
import sys

print("="*50)
print("Python3 异常处理教程")
print("="*50)

# 1. 基本异常处理
print("\n1. 基本异常处理")
print("-" * 30)

# 不处理异常的情况（会导致程序崩溃）
def divide_without_handling(a, b):
    """不处理异常的除法"""
    return a / b

print("不处理异常的示例:")
try:
    result = divide_without_handling(10, 2)
    print(f"10 / 2 = {result}")
    
    # 这会导致异常
    result = divide_without_handling(10, 0)
    print(f"10 / 0 = {result}")  # 这行不会执行
except ZeroDivisionError as e:
    print(f"捕获到除零错误: {e}")

# 基本try-except结构
def safe_divide(a, b):
    """安全的除法函数"""
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("错误: 除数不能为零")
        return None

print(f"\n安全除法测试:")
print(f"safe_divide(10, 2) = {safe_divide(10, 2)}")
print(f"safe_divide(10, 0) = {safe_divide(10, 0)}")

# 2. 常见异常类型
print("\n2. 常见异常类型")
print("-" * 30)

def demonstrate_exceptions():
    """演示各种常见异常"""
    
    # TypeError - 类型错误
    try:
        result = "字符串" + 123
    except TypeError as e:
        print(f"TypeError: {e}")
    
    # ValueError - 值错误
    try:
        number = int("不是数字")
    except ValueError as e:
        print(f"ValueError: {e}")
    
    # IndexError - 索引错误
    try:
        my_list = [1, 2, 3]
        value = my_list[10]
    except IndexError as e:
        print(f"IndexError: {e}")
    
    # KeyError - 键错误
    try:
        my_dict = {"name": "张三", "age": 25}
        value = my_dict["不存在的键"]
    except KeyError as e:
        print(f"KeyError: {e}")
    
    # AttributeError - 属性错误
    try:
        my_string = "hello"
        my_string.nonexistent_method()
    except AttributeError as e:
        print(f"AttributeError: {e}")
    
    # NameError - 名称错误
    try:
        print(undefined_variable)
    except NameError as e:
        print(f"NameError: {e}")

demonstrate_exceptions()

# 3. 多重异常处理
print("\n3. 多重异常处理")
print("-" * 30)

def process_user_input(user_input):
    """处理用户输入的函数"""
    try:
        # 尝试转换为数字
        number = float(user_input)
        
        # 尝试除法运算
        result = 100 / number
        
        # 尝试访问列表
        my_list = [1, 2, 3, 4, 5]
        index = int(number)
        value = my_list[index]
        
        return {
            "success": True,
            "division_result": result,
            "list_value": value
        }
        
    except ValueError:
        return {"success": False, "error": "输入不是有效数字"}
    except ZeroDivisionError:
        return {"success": False, "error": "不能除以零"}
    except IndexError:
        return {"success": False, "error": "列表索引超出范围"}
    except Exception as e:
        return {"success": False, "error": f"未知错误: {e}"}

# 测试多重异常处理
test_inputs = ["2", "0", "abc", "10", "-1"]
print("多重异常处理测试:")
for inp in test_inputs:
    result = process_user_input(inp)
    print(f"输入 '{inp}': {result}")

# 4. 异常的else和finally子句
print("\n4. else和finally子句")
print("-" * 30)

def file_operation_demo(filename):
    """演示else和finally的使用"""
    file_handle = None
    try:
        print(f"尝试打开文件: {filename}")
        file_handle = open(filename, 'r', encoding='utf-8')
        content = file_handle.read()
        print(f"文件读取成功，内容长度: {len(content)}")
        
    except FileNotFoundError:
        print(f"文件 {filename} 不存在")
    except PermissionError:
        print(f"没有权限访问文件 {filename}")
    else:
        # 只有在没有异常时才执行
        print("文件操作成功完成")
        return content
    finally:
        # 无论是否有异常都会执行
        if file_handle and not file_handle.closed:
            file_handle.close()
            print("文件已关闭")
        print("finally块执行完毕")

# 创建测试文件
with open("test_file.txt", "w", encoding="utf-8") as f:
    f.write("这是测试文件内容")

print("测试存在的文件:")
file_operation_demo("test_file.txt")

print("\n测试不存在的文件:")
file_operation_demo("不存在的文件.txt")

# 5. 自定义异常
print("\n5. 自定义异常")
print("-" * 30)

class CustomError(Exception):
    """基础自定义异常"""
    pass

class ValidationError(CustomError):
    """验证错误"""
    def __init__(self, message, field_name=None):
        super().__init__(message)
        self.field_name = field_name

class BusinessLogicError(CustomError):
    """业务逻辑错误"""
    def __init__(self, message, error_code=None):
        super().__init__(message)
        self.error_code = error_code

def validate_age(age):
    """年龄验证函数"""
    if not isinstance(age, (int, float)):
        raise ValidationError("年龄必须是数字", "age")
    
    if age < 0:
        raise ValidationError("年龄不能为负数", "age")
    
    if age > 150:
        raise ValidationError("年龄不能超过150岁", "age")
    
    return True

def process_order(quantity, price):
    """处理订单的业务逻辑"""
    if quantity <= 0:
        raise BusinessLogicError("订单数量必须大于0", "INVALID_QUANTITY")
    
    if price <= 0:
        raise BusinessLogicError("价格必须大于0", "INVALID_PRICE")
    
    total = quantity * price
    
    if total > 10000:
        raise BusinessLogicError("订单金额超过限制", "AMOUNT_EXCEEDED")
    
    return total

# 测试自定义异常
print("自定义异常测试:")

# 测试年龄验证
test_ages = [25, -5, 200, "abc"]
for age in test_ages:
    try:
        validate_age(age)
        print(f"年龄 {age} 验证通过")
    except ValidationError as e:
        print(f"验证失败: {e} (字段: {e.field_name})")

# 测试业务逻辑
test_orders = [(5, 100), (-1, 50), (100, 200)]
for qty, price in test_orders:
    try:
        total = process_order(qty, price)
        print(f"订单 {qty}x{price} 处理成功，总金额: {total}")
    except BusinessLogicError as e:
        print(f"业务错误: {e} (错误码: {e.error_code})")

# 6. 异常链和上下文
print("\n6. 异常链和上下文")
print("-" * 30)

def process_data(data_string):
    """演示异常链的使用"""
    try:
        # 第一步：解析JSON
        import json
        data = json.loads(data_string)
        
        # 第二步：验证数据
        if "value" not in data:
            raise KeyError("缺少必需的'value'字段")
        
        # 第三步：处理数值
        result = 100 / data["value"]
        return result
        
    except json.JSONDecodeError as e:
        # 使用raise...from创建异常链
        raise ValidationError("JSON格式错误") from e
    except (KeyError, ZeroDivisionError) as e:
        # 不破坏原始异常信息
        raise BusinessLogicError(f"数据处理失败: {str(e)}") from e

# 测试异常链
test_data = ['{"value": 5}', '无效的JSON', '{"other": 10}', '{"value": 0}']
for data in test_data:
    try:
        result = process_data(data)
        print(f"处理成功: {data} -> {result}")
    except (ValidationError, BusinessLogicError) as e:
        print(f"处理失败: {data}")
        print(f"  错误: {e}")
        if e.__cause__:
            print(f"  原因: {e.__cause__}")

# 7. 异常信息和调试
print("\n7. 异常信息和调试")
print("-" * 30)

def debug_function():
    """演示调试信息的获取"""
    def level3():
        raise ValueError("这是第三层的错误")
    
    def level2():
        level3()
    
    def level1():
        level2()
    
    try:
        level1()
    except ValueError as e:
        print("异常调试信息:")
        print(f"异常类型: {type(e).__name__}")
        print(f"异常消息: {str(e)}")
        
        # 打印完整的追踪信息
        print("\n完整追踪信息:")
        traceback.print_exc()
        
        # 获取追踪信息作为字符串
        tb_str = traceback.format_exc()
        print(f"\n追踪信息字符串长度: {len(tb_str)}")

debug_function()

# 8. 日志记录和异常
print("\n8. 日志记录和异常")
print("-" * 30)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

def logged_function(x, y):
    """带日志记录的函数"""
    try:
        logger.info(f"开始计算: {x} / {y}")
        result = x / y
        logger.info(f"计算成功: {result}")
        return result
    except ZeroDivisionError:
        logger.error("除零错误", exc_info=True)
        raise
    except Exception as e:
        logger.error(f"未预期的错误: {e}", exc_info=True)
        raise

# 测试带日志的函数
print("带日志的函数测试:")
try:
    logged_function(10, 2)
    logged_function(10, 0)
except ZeroDivisionError:
    print("异常已被处理")

# 9. 上下文管理器和异常
print("\n9. 上下文管理器和异常")
print("-" * 30)

class ManagedResource:
    """演示上下文管理器的异常处理"""
    
    def __init__(self, name):
        self.name = name
        self.is_open = False
    
    def __enter__(self):
        print(f"打开资源: {self.name}")
        self.is_open = True
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        print(f"关闭资源: {self.name}")
        self.is_open = False
        
        if exc_type:
            print(f"在上下文中发生异常: {exc_type.__name__}: {exc_value}")
            # 返回False表示不抑制异常
            return False
    
    def do_work(self):
        if not self.is_open:
            raise RuntimeError("资源未打开")
        print(f"使用资源: {self.name}")

# 正常使用上下文管理器
print("正常使用:")
with ManagedResource("数据库连接") as resource:
    resource.do_work()

# 异常情况下使用上下文管理器
print("\n异常情况:")
try:
    with ManagedResource("文件句柄") as resource:
        resource.do_work()
        raise ValueError("模拟的错误")
except ValueError as e:
    print(f"捕获异常: {e}")

# 10. 异常处理最佳实践
print("\n10. 异常处理最佳实践")
print("-" * 30)

# 实践1: 具体异常处理
def best_practice_example():
    """异常处理最佳实践示例"""
    
    # 好的做法：捕获具体的异常
    def good_exception_handling(data):
        try:
            return int(data)
        except ValueError:
            logger.warning(f"无法转换为整数: {data}")
            return None
        except TypeError:
            logger.error(f"类型错误: {type(data)}")
            return None
    
    # 不好的做法：捕获所有异常
    def bad_exception_handling(data):
        try:
            return int(data)
        except:  # 不推荐
            return None
    
    # 测试
    test_values = ["123", "abc", None, 45.6]
    for value in test_values:
        good_result = good_exception_handling(value)
        print(f"输入 {value}: {good_result}")

best_practice_example()

# 11. 实践练习
print("\n11. 实践练习")
print("-" * 30)

# 练习1: 网络请求模拟器
class NetworkError(Exception):
    """网络错误"""
    pass

class TimeoutError(NetworkError):
    """超时错误"""
    pass

class ConnectionError(NetworkError):
    """连接错误"""
    pass

def simulate_network_request(url, timeout=5):
    """模拟网络请求"""
    import random
    
    # 模拟各种情况
    rand = random.random()
    
    if rand < 0.1:
        raise ConnectionError(f"无法连接到 {url}")
    elif rand < 0.2:
        raise TimeoutError(f"请求 {url} 超时")
    elif rand < 0.3:
        raise NetworkError(f"网络错误: {url}")
    else:
        return f"成功从 {url} 获取数据"

def robust_network_client(urls, max_retries=3):
    """健壮的网络客户端"""
    results = {}
    
    for url in urls:
        for attempt in range(max_retries):
            try:
                result = simulate_network_request(url)
                results[url] = {"success": True, "data": result}
                logger.info(f"成功请求 {url}")
                break
                
            except TimeoutError as e:
                logger.warning(f"超时 (尝试 {attempt + 1}/{max_retries}): {e}")
                if attempt == max_retries - 1:
                    results[url] = {"success": False, "error": "超时"}
                    
            except ConnectionError as e:
                logger.error(f"连接错误: {e}")
                results[url] = {"success": False, "error": "连接失败"}
                break
                
            except NetworkError as e:
                logger.error(f"网络错误: {e}")
                results[url] = {"success": False, "error": "网络故障"}
                break
    
    return results

# 测试网络客户端
test_urls = ["http://api1.example.com", "http://api2.example.com", "http://api3.example.com"]
network_results = robust_network_client(test_urls)

print("网络请求结果:")
for url, result in network_results.items():
    if result["success"]:
        print(f"✓ {url}: {result['data']}")
    else:
        print(f"✗ {url}: {result['error']}")

# 练习2: 数据验证系统
class ValidationError(Exception):
    """验证错误基类"""
    pass

class DataValidator:
    """数据验证器"""
    
    @staticmethod
    def validate_email(email):
        """验证邮箱格式"""
        if not isinstance(email, str):
            raise ValidationError("邮箱必须是字符串")
        
        if "@" not in email or "." not in email:
            raise ValidationError("邮箱格式不正确")
        
        return True
    
    @staticmethod
    def validate_age(age):
        """验证年龄"""
        if not isinstance(age, (int, float)):
            raise ValidationError("年龄必须是数字")
        
        if not (0 <= age <= 150):
            raise ValidationError("年龄必须在0-150之间")
        
        return True
    
    @staticmethod
    def validate_phone(phone):
        """验证电话号码"""
        if not isinstance(phone, str):
            raise ValidationError("电话号码必须是字符串")
        
        # 简单的电话验证
        if len(phone) < 10:
            raise ValidationError("电话号码长度不足")
        
        return True

def validate_user_data(user_data):
    """验证用户数据"""
    errors = {}
    
    # 验证各个字段
    for field, value in user_data.items():
        try:
            if field == "email":
                DataValidator.validate_email(value)
            elif field == "age":
                DataValidator.validate_age(value)
            elif field == "phone":
                DataValidator.validate_phone(value)
        except ValidationError as e:
            errors[field] = str(e)
    
    return errors

# 测试数据验证
test_users = [
    {"email": "test@example.com", "age": 25, "phone": "1234567890"},
    {"email": "invalid_email", "age": -5, "phone": "123"},
    {"email": 123, "age": "abc", "phone": None}
]

print("\n用户数据验证:")
for i, user in enumerate(test_users, 1):
    validation_errors = validate_user_data(user)
    if validation_errors:
        print(f"用户 {i} 验证失败:")
        for field, error in validation_errors.items():
            print(f"  {field}: {error}")
    else:
        print(f"用户 {i} 验证通过")

# 清理测试文件
import os
if os.path.exists("test_file.txt"):
    os.remove("test_file.txt")

print("\n" + "="*50)
print("异常处理教程完成！")
print("="*50)
