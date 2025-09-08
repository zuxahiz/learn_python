#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python单元测试和测试驱动开发

本文件介绍Python中的测试框架和测试最佳实践，包括：
unittest、pytest、doctest、TDD开发模式、测试覆盖率等
"""

import unittest
import doctest
import sys
import os
from unittest.mock import Mock, patch, MagicMock
import tempfile
import json

print("="*70)
print("Python单元测试和测试驱动开发")
print("="*70)

# ============================================================================
# 1. unittest框架基础
# ============================================================================
print("\n🧪 1. unittest框架基础")
print("-" * 50)

# 被测试的类和函数
class Calculator:
    """计算器类 - 用于测试演示"""
    
    def add(self, a, b):
        """加法运算"""
        return a + b
    
    def subtract(self, a, b):
        """减法运算"""
        return a - b
    
    def multiply(self, a, b):
        """乘法运算"""
        return a * b
    
    def divide(self, a, b):
        """除法运算"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def factorial(self, n):
        """阶乘计算"""
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        return n * self.factorial(n - 1)

class BankAccount:
    """银行账户类 - 用于演示状态测试"""
    
    def __init__(self, initial_balance=0):
        self.balance = initial_balance
        self.transactions = []
    
    def deposit(self, amount):
        """存款"""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        self.transactions.append(f"Deposit: +{amount}")
        return self.balance
    
    def withdraw(self, amount):
        """取款"""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.transactions.append(f"Withdrawal: -{amount}")
        return self.balance
    
    def get_balance(self):
        """获取余额"""
        return self.balance

# unittest测试类
class TestCalculator(unittest.TestCase):
    """计算器测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.calc = Calculator()
        print(f"    设置测试: {self._testMethodName}")
    
    def tearDown(self):
        """测试后清理"""
        print(f"    清理测试: {self._testMethodName}")
    
    def test_add(self):
        """测试加法"""
        result = self.calc.add(3, 4)
        self.assertEqual(result, 7)
        self.assertIsInstance(result, (int, float))
    
    def test_subtract(self):
        """测试减法"""
        self.assertEqual(self.calc.subtract(10, 6), 4)
        self.assertEqual(self.calc.subtract(1, 1), 0)
        self.assertEqual(self.calc.subtract(0, 5), -5)
    
    def test_multiply(self):
        """测试乘法"""
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(-2, 5), -10)
        self.assertEqual(self.calc.multiply(0, 100), 0)
    
    def test_divide(self):
        """测试除法"""
        self.assertEqual(self.calc.divide(8, 2), 4)
        self.assertAlmostEqual(self.calc.divide(1, 3), 0.3333, places=4)
    
    def test_divide_by_zero(self):
        """测试除零异常"""
        with self.assertRaises(ValueError) as context:
            self.calc.divide(10, 0)
        self.assertIn("Cannot divide by zero", str(context.exception))
    
    def test_factorial(self):
        """测试阶乘"""
        self.assertEqual(self.calc.factorial(0), 1)
        self.assertEqual(self.calc.factorial(1), 1)
        self.assertEqual(self.calc.factorial(5), 120)
    
    def test_factorial_negative(self):
        """测试负数阶乘异常"""
        with self.assertRaises(ValueError):
            self.calc.factorial(-1)
    
    @unittest.skip("暂时跳过这个测试")
    def test_skip_example(self):
        """跳过测试示例"""
        pass
    
    @unittest.expectedFailure
    def test_expected_failure(self):
        """预期失败测试"""
        self.assertEqual(1, 2, "这个测试预期会失败")

class TestBankAccount(unittest.TestCase):
    """银行账户测试类"""
    
    def setUp(self):
        """每个测试前都创建新的账户"""
        self.account = BankAccount(100)  # 初始余额100
    
    def test_initial_balance(self):
        """测试初始余额"""
        self.assertEqual(self.account.get_balance(), 100)
    
    def test_deposit(self):
        """测试存款"""
        new_balance = self.account.deposit(50)
        self.assertEqual(new_balance, 150)
        self.assertEqual(self.account.get_balance(), 150)
    
    def test_withdraw(self):
        """测试取款"""
        new_balance = self.account.withdraw(30)
        self.assertEqual(new_balance, 70)
        self.assertEqual(self.account.get_balance(), 70)
    
    def test_withdraw_insufficient_funds(self):
        """测试余额不足"""
        with self.assertRaises(ValueError) as context:
            self.account.withdraw(200)
        self.assertIn("Insufficient funds", str(context.exception))
    
    def test_multiple_transactions(self):
        """测试多次交易"""
        self.account.deposit(50)   # 100 + 50 = 150
        self.account.withdraw(30)  # 150 - 30 = 120
        self.account.deposit(20)   # 120 + 20 = 140
        
        self.assertEqual(self.account.get_balance(), 140)
        self.assertEqual(len(self.account.transactions), 3)

def run_unittest_demo():
    """运行unittest演示"""
    print("运行unittest测试套件:")
    
    # 创建测试套件
    suite = unittest.TestSuite()
    
    # 添加测试
    suite.addTest(TestCalculator('test_add'))
    suite.addTest(TestCalculator('test_divide_by_zero'))
    suite.addTest(TestBankAccount('test_deposit'))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print(f"\n运行了 {result.testsRun} 个测试")
    print(f"失败: {len(result.failures)}")
    print(f"错误: {len(result.errors)}")
    return result

# ============================================================================
# 2. Mock和测试替身
# ============================================================================
print("\n\n🎭 2. Mock和测试替身")
print("-" * 50)

class EmailService:
    """邮件服务类"""
    
    def send_email(self, to, subject, body):
        """发送邮件 - 在测试中需要mock"""
        # 实际实现中会连接邮件服务器
        print(f"发送邮件到 {to}: {subject}")
        return {"status": "sent", "message_id": "12345"}

class UserService:
    """用户服务类 - 依赖邮件服务"""
    
    def __init__(self, email_service):
        self.email_service = email_service
        self.users = {}
    
    def register_user(self, username, email):
        """用户注册"""
        if username in self.users:
            raise ValueError("User already exists")
        
        self.users[username] = {"email": email, "active": False}
        
        # 发送激活邮件
        result = self.email_service.send_email(
            email, 
            "Welcome!", 
            "Please activate your account"
        )
        
        return result["status"] == "sent"
    
    def get_user(self, username):
        """获取用户信息"""
        return self.users.get(username)

class TestUserService(unittest.TestCase):
    """用户服务测试 - 使用Mock"""
    
    def setUp(self):
        """设置mock邮件服务"""
        self.mock_email_service = Mock(spec=EmailService)
        self.user_service = UserService(self.mock_email_service)
    
    def test_register_user_success(self):
        """测试用户注册成功"""
        # 设置mock返回值
        self.mock_email_service.send_email.return_value = {
            "status": "sent", 
            "message_id": "test123"
        }
        
        # 执行测试
        result = self.user_service.register_user("alice", "alice@example.com")
        
        # 验证结果
        self.assertTrue(result)
        self.assertIn("alice", self.user_service.users)
        
        # 验证mock被正确调用
        self.mock_email_service.send_email.assert_called_once_with(
            "alice@example.com",
            "Welcome!",
            "Please activate your account"
        )
    
    def test_register_user_email_failure(self):
        """测试邮件发送失败"""
        # 模拟邮件发送失败
        self.mock_email_service.send_email.return_value = {
            "status": "failed",
            "error": "Network error"
        }
        
        result = self.user_service.register_user("bob", "bob@example.com")
        
        # 即使邮件失败，用户也应该被注册（业务逻辑决定）
        self.assertFalse(result)
        self.assertIn("bob", self.user_service.users)
    
    @patch('builtins.print')  # Mock print函数
    def test_email_service_print(self, mock_print):
        """测试打印输出"""
        email_service = EmailService()
        email_service.send_email("test@example.com", "Test", "Body")
        
        mock_print.assert_called_with("发送邮件到 test@example.com: Test")

def mock_demo():
    """Mock演示"""
    print("Mock和测试替身演示:")
    
    # 创建测试套件
    suite = unittest.TestSuite()
    suite.addTest(TestUserService('test_register_user_success'))
    suite.addTest(TestUserService('test_register_user_email_failure'))
    
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)

# ============================================================================
# 3. doctest文档测试
# ============================================================================
print("\n\n📚 3. doctest文档测试")
print("-" * 50)

def factorial(n):
    """
    计算n的阶乘
    
    Examples:
        >>> factorial(0)
        1
        >>> factorial(1)
        1
        >>> factorial(5)
        120
        >>> factorial(-1)
        Traceback (most recent call last):
            ...
        ValueError: Factorial not defined for negative numbers
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def is_prime(n):
    """
    检查一个数是否为质数
    
    Examples:
        >>> is_prime(2)
        True
        >>> is_prime(3)
        True
        >>> is_prime(4)
        False
        >>> is_prime(17)
        True
        >>> is_prime(1)
        False
        >>> is_prime(0)
        False
        >>> is_prime(-5)
        False
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def doctest_demo():
    """运行doctest演示"""
    print("运行doctest测试:")
    
    # 测试当前模块的docstring
    import __main__
    result = doctest.testmod(__main__, verbose=True)
    
    print(f"\nDoctest结果: {result.attempted} 个测试, {result.failed} 个失败")
    
    return result

# ============================================================================
# 4. 测试覆盖率
# ============================================================================
print("\n\n📊 4. 测试覆盖率和测试最佳实践")
print("-" * 50)

def test_coverage_demo():
    """测试覆盖率演示"""
    print("测试覆盖率最佳实践:")
    
    best_practices = [
        "🎯 测试覆盖率目标: 80%以上",
        "📝 每个函数都要有对应的测试",
        "🔥 重点测试边界条件和异常情况",
        "🚀 测试业务逻辑的关键路径",
        "🔄 使用持续集成自动运行测试",
        "📈 定期检查和提高测试覆盖率",
        "🎨 保持测试代码的清洁和可维护性"
    ]
    
    for practice in best_practices:
        print(f"  {practice}")
    
    print("\n常用测试覆盖率工具:")
    tools = [
        "coverage.py - Python标准覆盖率工具",
        "pytest-cov - pytest的覆盖率插件",
        "codecov - 在线覆盖率服务",
        "coveralls - GitHub集成覆盖率服务"
    ]
    
    for tool in tools:
        print(f"  • {tool}")

# ============================================================================
# 5. 测试驱动开发 (TDD)
# ============================================================================
print("\n\n🔴 5. 测试驱动开发 (TDD)")
print("-" * 50)

def tdd_demo():
    """TDD开发流程演示"""
    print("测试驱动开发 (TDD) 流程:")
    
    tdd_cycle = [
        "🔴 Red - 写一个失败的测试",
        "🟢 Green - 写最少的代码让测试通过", 
        "🔵 Refactor - 重构代码保持测试通过",
        "🔄 Repeat - 重复这个循环"
    ]
    
    for step in tdd_cycle:
        print(f"  {step}")
    
    print("\nTDD的优势:")
    advantages = [
        "确保代码有测试覆盖",
        "促进简单设计",
        "提供快速反馈",
        "增强重构信心",
        "改善代码质量",
        "作为活文档"
    ]
    
    for advantage in advantages:
        print(f"  ✓ {advantage}")

# TDD示例：开发一个字符串工具类
class TestStringUtils(unittest.TestCase):
    """字符串工具测试 - TDD示例"""
    
    def test_reverse_string(self):
        """测试字符串反转 - 先写测试"""
        utils = StringUtils()
        self.assertEqual(utils.reverse("hello"), "olleh")
        self.assertEqual(utils.reverse(""), "")
        self.assertEqual(utils.reverse("a"), "a")
    
    def test_is_palindrome(self):
        """测试回文检测"""
        utils = StringUtils()
        self.assertTrue(utils.is_palindrome("level"))
        self.assertTrue(utils.is_palindrome("A man a plan a canal Panama"))
        self.assertFalse(utils.is_palindrome("hello"))
        self.assertTrue(utils.is_palindrome(""))

class StringUtils:
    """字符串工具类 - TDD实现"""
    
    def reverse(self, s):
        """反转字符串"""
        return s[::-1]
    
    def is_palindrome(self, s):
        """检查是否为回文"""
        # 清理字符串：移除空格并转为小写
        cleaned = ''.join(char.lower() for char in s if char.isalnum())
        return cleaned == cleaned[::-1]

# ============================================================================
# 6. 测试工具集成
# ============================================================================
print("\n\n🛠️ 6. 测试工具集成")
print("-" * 50)

def testing_tools_demo():
    """测试工具演示"""
    print("Python测试生态系统:")
    
    frameworks = {
        "unittest": "Python内置测试框架",
        "pytest": "功能强大的第三方测试框架",
        "nose2": "unittest的扩展",
        "doctest": "文档字符串测试"
    }
    
    print("测试框架:")
    for framework, description in frameworks.items():
        print(f"  • {framework}: {description}")
    
    tools = {
        "mock": "创建测试替身",
        "coverage": "代码覆盖率分析", 
        "tox": "多环境测试",
        "hypothesis": "基于属性的测试",
        "factory_boy": "测试数据工厂",
        "responses": "HTTP请求mock"
    }
    
    print("\n测试工具:")
    for tool, description in tools.items():
        print(f"  • {tool}: {description}")

def integration_test_demo():
    """集成测试演示"""
    print("\n集成测试示例:")
    
    # 文件操作集成测试
    class TestFileOperations(unittest.TestCase):
        
        def setUp(self):
            """创建临时文件"""
            self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False)
            self.temp_file.write('{"name": "test", "value": 123}')
            self.temp_file.close()
        
        def tearDown(self):
            """清理临时文件"""
            os.unlink(self.temp_file.name)
        
        def test_json_file_processing(self):
            """测试JSON文件处理"""
            # 读取文件
            with open(self.temp_file.name, 'r') as f:
                data = json.load(f)
            
            # 验证数据
            self.assertEqual(data['name'], 'test')
            self.assertEqual(data['value'], 123)
            
            # 修改数据
            data['value'] = 456
            
            # 写回文件
            with open(self.temp_file.name, 'w') as f:
                json.dump(data, f)
            
            # 验证修改
            with open(self.temp_file.name, 'r') as f:
                updated_data = json.load(f)
            
            self.assertEqual(updated_data['value'], 456)
    
    # 运行集成测试
    suite = unittest.TestSuite()
    suite.addTest(TestFileOperations('test_json_file_processing'))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result

# ============================================================================
# 7. 主程序
# ============================================================================

if __name__ == "__main__":
    print("🧪 Python测试完整教程")
    
    # 1. unittest基础演示
    print("\n" + "="*50)
    print("1. unittest基础测试")
    run_unittest_demo()
    
    # 2. Mock演示
    print("\n" + "="*50) 
    print("2. Mock测试")
    mock_demo()
    
    # 3. doctest演示
    print("\n" + "="*50)
    print("3. doctest测试")
    doctest_demo()
    
    # 4. 测试覆盖率
    print("\n" + "="*50)
    print("4. 测试覆盖率")
    test_coverage_demo()
    
    # 5. TDD演示
    print("\n" + "="*50)
    print("5. 测试驱动开发")
    tdd_demo()
    
    # TDD测试运行
    tdd_suite = unittest.TestSuite()
    tdd_suite.addTest(TestStringUtils('test_reverse_string'))
    tdd_suite.addTest(TestStringUtils('test_is_palindrome'))
    
    print("\nTDD示例测试:")
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(tdd_suite)
    
    # 6. 测试工具
    print("\n" + "="*50)
    print("6. 测试工具生态")
    testing_tools_demo()
    
    # 7. 集成测试
    print("\n" + "="*50)
    print("7. 集成测试")
    integration_test_demo()
    
    print("\n" + "="*70)
    print("🎉 Python测试教程完成！")
    print("="*70)
    
    print("\n🎯 测试最佳实践总结:")
    final_tips = [
        "遵循AAA模式：Arrange, Act, Assert",
        "每个测试只测试一个功能点",
        "使用描述性的测试名称", 
        "保持测试的独立性和幂等性",
        "测试边界条件和异常情况",
        "保持测试代码简洁清晰",
        "持续运行测试，快速反馈",
        "将测试作为代码质量的保证"
    ]
    
    for tip in final_tips:
        print(f"  ✓ {tip}")
    
    print("\n💪 编写测试让代码更可靠！")
