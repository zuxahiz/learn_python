#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python数据结构教程 - 线性数据结构

本文件实现和介绍基本的线性数据结构：
栈(Stack)、队列(Queue)、双端队列(Deque)、链表(LinkedList)
"""

from typing import Any, Optional, List
from collections import deque

print("="*60)
print("Python线性数据结构教程")
print("="*60)

# 1. 栈 (Stack) - LIFO (后进先出)
print("\n1. 栈 (Stack) - LIFO")
print("-" * 40)

class Stack:
    """栈的实现 - 基于列表"""
    
    def __init__(self):
        self._items = []
    
    def push(self, item: Any) -> None:
        """入栈"""
        self._items.append(item)
    
    def pop(self) -> Any:
        """出栈"""
        if self.is_empty():
            raise IndexError("栈为空")
        return self._items.pop()
    
    def peek(self) -> Any:
        """查看栈顶元素"""
        if self.is_empty():
            raise IndexError("栈为空")
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """检查栈是否为空"""
        return len(self._items) == 0
    
    def size(self) -> int:
        """获取栈的大小"""
        return len(self._items)
    
    def __str__(self) -> str:
        return f"Stack({self._items})"

# 栈的使用示例
print("栈的基本操作:")
stack = Stack()

# 入栈
for i in [1, 2, 3, 4, 5]:
    stack.push(i)
    print(f"  入栈 {i}: {stack}")

print(f"栈顶元素: {stack.peek()}")
print(f"栈大小: {stack.size()}")

# 出栈
while not stack.is_empty():
    item = stack.pop()
    print(f"  出栈 {item}: {stack}")

# 栈的应用：括号匹配
def is_balanced_parentheses(expression: str) -> bool:
    """检查括号是否平衡"""
    stack = Stack()
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in expression:
        if char in pairs:  # 开括号
            stack.push(char)
        elif char in pairs.values():  # 闭括号
            if stack.is_empty():
                return False
            if pairs[stack.pop()] != char:
                return False
    
    return stack.is_empty()

print(f"\n括号匹配应用:")
test_expressions = [
    "((()))",
    "({[]})",
    "((])",
    "(((",
    "{[()()]}"
]

for expr in test_expressions:
    result = is_balanced_parentheses(expr)
    print(f"  '{expr}': {'平衡' if result else '不平衡'}")

# 2. 队列 (Queue) - FIFO (先进先出)
print("\n2. 队列 (Queue) - FIFO")
print("-" * 40)

class Queue:
    """队列的实现 - 基于列表"""
    
    def __init__(self):
        self._items = []
    
    def enqueue(self, item: Any) -> None:
        """入队"""
        self._items.insert(0, item)
    
    def dequeue(self) -> Any:
        """出队"""
        if self.is_empty():
            raise IndexError("队列为空")
        return self._items.pop()
    
    def front(self) -> Any:
        """查看队首元素"""
        if self.is_empty():
            raise IndexError("队列为空")
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """检查队列是否为空"""
        return len(self._items) == 0
    
    def size(self) -> int:
        """获取队列大小"""
        return len(self._items)
    
    def __str__(self) -> str:
        return f"Queue({self._items[::-1]})"  # 反转显示，队首在左

# 队列的使用示例
print("队列的基本操作:")
queue = Queue()

# 入队
for i in ['A', 'B', 'C', 'D']:
    queue.enqueue(i)
    print(f"  入队 {i}: {queue}")

print(f"队首元素: {queue.front()}")

# 出队
while not queue.is_empty():
    item = queue.dequeue()
    print(f"  出队 {item}: {queue}")

# 优化的队列实现 - 使用collections.deque
class OptimizedQueue:
    """优化的队列实现 - 基于deque"""
    
    def __init__(self):
        self._items = deque()
    
    def enqueue(self, item: Any) -> None:
        """入队 - O(1)"""
        self._items.appendleft(item)
    
    def dequeue(self) -> Any:
        """出队 - O(1)"""
        if self.is_empty():
            raise IndexError("队列为空")
        return self._items.pop()
    
    def front(self) -> Any:
        """查看队首元素"""
        if self.is_empty():
            raise IndexError("队列为空")
        return self._items[-1]
    
    def is_empty(self) -> bool:
        return len(self._items) == 0
    
    def size(self) -> int:
        return len(self._items)
    
    def __str__(self) -> str:
        return f"OptimizedQueue({list(reversed(self._items))})"

print(f"\n优化队列性能对比:")
import time

# 性能测试
def test_queue_performance(queue_class, n=10000):
    """测试队列性能"""
    q = queue_class()
    
    start_time = time.time()
    for i in range(n):
        q.enqueue(i)
    for i in range(n):
        q.dequeue()
    end_time = time.time()
    
    return end_time - start_time

basic_time = test_queue_performance(Queue, 1000)
optimized_time = test_queue_performance(OptimizedQueue, 1000)

print(f"  基础队列用时: {basic_time:.4f}秒")
print(f"  优化队列用时: {optimized_time:.4f}秒")
print(f"  性能提升: {basic_time/optimized_time:.2f}倍")

# 3. 双端队列 (Deque)
print("\n3. 双端队列 (Deque)")
print("-" * 40)

class Deque:
    """双端队列的实现"""
    
    def __init__(self):
        self._items = []
    
    def add_front(self, item: Any) -> None:
        """在前端添加元素"""
        self._items.append(item)
    
    def add_rear(self, item: Any) -> None:
        """在后端添加元素"""
        self._items.insert(0, item)
    
    def remove_front(self) -> Any:
        """从前端移除元素"""
        if self.is_empty():
            raise IndexError("双端队列为空")
        return self._items.pop()
    
    def remove_rear(self) -> Any:
        """从后端移除元素"""
        if self.is_empty():
            raise IndexError("双端队列为空")
        return self._items.pop(0)
    
    def front(self) -> Any:
        """查看前端元素"""
        if self.is_empty():
            raise IndexError("双端队列为空")
        return self._items[-1]
    
    def rear(self) -> Any:
        """查看后端元素"""
        if self.is_empty():
            raise IndexError("双端队列为空")
        return self._items[0]
    
    def is_empty(self) -> bool:
        return len(self._items) == 0
    
    def size(self) -> int:
        return len(self._items)
    
    def __str__(self) -> str:
        return f"Deque({self._items[::-1]})"

# 双端队列使用示例
print("双端队列的基本操作:")
dq = Deque()

# 从前端添加
dq.add_front(1)
dq.add_front(2)
print(f"  前端添加 1, 2: {dq}")

# 从后端添加
dq.add_rear(3)
dq.add_rear(4)
print(f"  后端添加 3, 4: {dq}")

print(f"  前端元素: {dq.front()}")
print(f"  后端元素: {dq.rear()}")

# 双端队列应用：回文检查
def is_palindrome_deque(text: str) -> bool:
    """使用双端队列检查回文"""
    dq = Deque()
    
    # 将字符添加到双端队列
    for char in text.lower():
        if char.isalpha():
            dq.add_rear(char)
    
    # 从两端比较字符
    while dq.size() > 1:
        if dq.remove_front() != dq.remove_rear():
            return False
    
    return True

print(f"\n使用双端队列检查回文:")
test_words = ["radar", "hello", "level", "python", "madam"]
for word in test_words:
    result = is_palindrome_deque(word)
    print(f"  '{word}': {'是回文' if result else '不是回文'}")

# 4. 链表 (Linked List)
print("\n4. 链表 (Linked List)")
print("-" * 40)

class ListNode:
    """链表节点"""
    
    def __init__(self, data: Any):
        self.data = data
        self.next: Optional['ListNode'] = None
    
    def __str__(self) -> str:
        return str(self.data)

class LinkedList:
    """单向链表的实现"""
    
    def __init__(self):
        self.head: Optional[ListNode] = None
        self._size = 0
    
    def append(self, data: Any) -> None:
        """在末尾添加元素"""
        new_node = ListNode(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1
    
    def prepend(self, data: Any) -> None:
        """在开头添加元素"""
        new_node = ListNode(data)
        new_node.next = self.head
        self.head = new_node
        self._size += 1
    
    def insert(self, index: int, data: Any) -> None:
        """在指定位置插入元素"""
        if index < 0 or index > self._size:
            raise IndexError("索引超出范围")
        
        if index == 0:
            self.prepend(data)
            return
        
        new_node = ListNode(data)
        current = self.head
        for _ in range(index - 1):
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        self._size += 1
    
    def delete(self, data: Any) -> bool:
        """删除指定数据的第一个节点"""
        if not self.head:
            return False
        
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return True
        
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        
        return False
    
    def find(self, data: Any) -> int:
        """查找数据的索引"""
        current = self.head
        index = 0
        
        while current:
            if current.data == data:
                return index
            current = current.next
            index += 1
        
        return -1
    
    def get(self, index: int) -> Any:
        """获取指定索引的元素"""
        if index < 0 or index >= self._size:
            raise IndexError("索引超出范围")
        
        current = self.head
        for _ in range(index):
            current = current.next
        
        return current.data
    
    def size(self) -> int:
        """获取链表大小"""
        return self._size
    
    def is_empty(self) -> bool:
        """检查链表是否为空"""
        return self.head is None
    
    def to_list(self) -> List[Any]:
        """转换为Python列表"""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def __str__(self) -> str:
        return f"LinkedList({self.to_list()})"
    
    def __len__(self) -> int:
        return self._size

# 链表使用示例
print("链表的基本操作:")
linked_list = LinkedList()

# 添加元素
for i in [1, 2, 3, 4, 5]:
    linked_list.append(i)
print(f"  添加元素: {linked_list}")

# 在开头添加
linked_list.prepend(0)
print(f"  开头添加 0: {linked_list}")

# 在指定位置插入
linked_list.insert(3, 2.5)
print(f"  位置3插入2.5: {linked_list}")

# 查找元素
index = linked_list.find(3)
print(f"  查找元素3的索引: {index}")

# 获取元素
element = linked_list.get(2)
print(f"  索引2的元素: {element}")

# 删除元素
success = linked_list.delete(2.5)
print(f"  删除2.5: {success}, 结果: {linked_list}")

# 5. 双向链表 (Doubly Linked List)
print("\n5. 双向链表 (Doubly Linked List)")
print("-" * 40)

class DoublyListNode:
    """双向链表节点"""
    
    def __init__(self, data: Any):
        self.data = data
        self.next: Optional['DoublyListNode'] = None
        self.prev: Optional['DoublyListNode'] = None

class DoublyLinkedList:
    """双向链表的实现"""
    
    def __init__(self):
        self.head: Optional[DoublyListNode] = None
        self.tail: Optional[DoublyListNode] = None
        self._size = 0
    
    def append(self, data: Any) -> None:
        """在末尾添加元素"""
        new_node = DoublyListNode(data)
        
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        self._size += 1
    
    def prepend(self, data: Any) -> None:
        """在开头添加元素"""
        new_node = DoublyListNode(data)
        
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        
        self._size += 1
    
    def delete(self, data: Any) -> bool:
        """删除指定数据的节点"""
        current = self.head
        
        while current:
            if current.data == data:
                # 更新前一个节点的next指针
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                
                # 更新后一个节点的prev指针
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                
                self._size -= 1
                return True
            
            current = current.next
        
        return False
    
    def to_list_forward(self) -> List[Any]:
        """从头到尾遍历"""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def to_list_backward(self) -> List[Any]:
        """从尾到头遍历"""
        result = []
        current = self.tail
        while current:
            result.append(current.data)
            current = current.prev
        return result
    
    def size(self) -> int:
        return self._size
    
    def __str__(self) -> str:
        return f"DoublyLinkedList({self.to_list_forward()})"

# 双向链表使用示例
print("双向链表的基本操作:")
dll = DoublyLinkedList()

# 添加元素
for i in ['A', 'B', 'C', 'D']:
    dll.append(i)
print(f"  添加元素: {dll}")

# 在开头添加
dll.prepend('Z')
print(f"  开头添加 Z: {dll}")

# 正向遍历
print(f"  正向遍历: {dll.to_list_forward()}")

# 反向遍历
print(f"  反向遍历: {dll.to_list_backward()}")

# 删除元素
dll.delete('B')
print(f"  删除 B: {dll}")

# 6. 性能对比分析
print("\n6. 性能对比分析")
print("-" * 40)

def performance_comparison():
    """比较不同数据结构的性能"""
    import time
    
    n = 1000
    
    # 测试Python列表
    start = time.time()
    py_list = []
    for i in range(n):
        py_list.append(i)
    for i in range(n):
        py_list.pop(0)  # 从开头删除，O(n)
    list_time = time.time() - start
    
    # 测试自定义链表
    start = time.time()
    linked = LinkedList()
    for i in range(n):
        linked.append(i)
    for i in range(n):
        if not linked.is_empty():
            linked.delete(linked.get(0))  # 删除第一个元素
    linked_time = time.time() - start
    
    # 测试deque
    start = time.time()
    dq = deque()
    for i in range(n):
        dq.append(i)
    for i in range(n):
        if dq:
            dq.popleft()  # 从左侧删除，O(1)
    deque_time = time.time() - start
    
    print(f"性能对比 (n={n}):")
    print(f"  Python列表: {list_time:.4f}秒")
    print(f"  自定义链表: {linked_time:.4f}秒")
    print(f"  collections.deque: {deque_time:.4f}秒")

performance_comparison()

# 7. 实际应用案例
print("\n7. 实际应用案例")
print("-" * 40)

# 浏览器历史记录系统
class BrowserHistory:
    """浏览器历史记录系统"""
    
    def __init__(self):
        self.history = []
        self.current_index = -1
    
    def visit(self, url: str) -> None:
        """访问新网页"""
        # 删除当前位置之后的历史记录
        self.history = self.history[:self.current_index + 1]
        self.history.append(url)
        self.current_index += 1
    
    def back(self) -> Optional[str]:
        """后退"""
        if self.current_index > 0:
            self.current_index -= 1
            return self.history[self.current_index]
        return None
    
    def forward(self) -> Optional[str]:
        """前进"""
        if self.current_index < len(self.history) - 1:
            self.current_index += 1
            return self.history[self.current_index]
        return None
    
    def current_page(self) -> Optional[str]:
        """当前页面"""
        if 0 <= self.current_index < len(self.history):
            return self.history[self.current_index]
        return None
    
    def get_history(self) -> List[str]:
        """获取历史记录"""
        return self.history.copy()

# 测试浏览器历史记录
print("浏览器历史记录系统:")
browser = BrowserHistory()

# 访问网页
pages = ["google.com", "github.com", "stackoverflow.com", "python.org"]
for page in pages:
    browser.visit(page)
    print(f"  访问: {page}")

print(f"  当前页面: {browser.current_page()}")
print(f"  历史记录: {browser.get_history()}")

# 后退操作
print(f"  后退到: {browser.back()}")
print(f"  再后退到: {browser.back()}")

# 前进操作
print(f"  前进到: {browser.forward()}")

# 访问新页面（会清除后续历史）
browser.visit("docs.python.org")
print(f"  访问新页面后的历史: {browser.get_history()}")

print("\n" + "="*60)
print("线性数据结构教程完成！")
print("="*60)

print("\n📚 总结:")
print("  - 栈：LIFO，适用于函数调用、表达式求值")
print("  - 队列：FIFO，适用于任务调度、广度优先搜索") 
print("  - 双端队列：两端都可操作，适用于滑动窗口问题")
print("  - 链表：动态大小，适用于频繁插入删除的场景")
print("  - 选择合适的数据结构对性能至关重要！")
