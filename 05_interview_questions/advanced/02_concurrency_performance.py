#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python并发和性能优化面试题

本文件包含Python并发编程和性能优化相关的高级面试题，包括：
多线程、多进程、异步编程、性能分析、内存优化等
"""

import threading
import multiprocessing
import asyncio
import time
import sys
import gc
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from typing import List, Callable, Any, Optional
from dataclasses import dataclass
from collections import deque
import weakref
import functools
import cProfile
import tracemalloc

print("="*70)
print("Python并发和性能优化面试题")
print("="*70)

# ============================================================================
# 1. 多线程编程
# ============================================================================
print("\n🧵 1. 多线程编程")
print("-" * 50)

def threading_concepts():
    """多线程相关面试题"""
    
    print("Q1: GIL（全局解释器锁）的影响")
    
    import threading
    import time
    
    def cpu_bound_task(n):
        """CPU密集型任务"""
        count = 0
        for i in range(n):
            count += i * i
        return count
    
    def io_bound_task(duration):
        """IO密集型任务"""
        time.sleep(duration)
        return f"IO任务完成，耗时{duration}秒"
    
    def measure_time(func, *args):
        """测量执行时间"""
        start_time = time.perf_counter()
        result = func(*args)
        end_time = time.perf_counter()
        return result, end_time - start_time
    
    def run_sequential_cpu(task_count=4):
        """串行执行CPU任务"""
        results = []
        for i in range(task_count):
            result = cpu_bound_task(1000000)
            results.append(result)
        return results
    
    def run_threaded_cpu(task_count=4):
        """多线程执行CPU任务"""
        results = []
        threads = []
        
        def worker(n, results_list, index):
            result = cpu_bound_task(n)
            results_list[index] = result
        
        results = [None] * task_count
        
        for i in range(task_count):
            thread = threading.Thread(target=worker, args=(1000000, results, i))
            threads.append(thread)
            thread.start()
        
        for thread in threads:
            thread.join()
        
        return results
    
    def run_threaded_io(task_count=4):
        """多线程执行IO任务"""
        results = []
        threads = []
        
        def worker(duration, results_list):
            result = io_bound_task(duration)
            results_list.append(result)
        
        for i in range(task_count):
            thread = threading.Thread(target=worker, args=(0.5, results))
            threads.append(thread)
            thread.start()
        
        for thread in threads:
            thread.join()
        
        return results
    
    # 演示GIL的影响
    print("  GIL影响演示:")
    
    # CPU密集型任务
    _, seq_time = measure_time(run_sequential_cpu, 4)
    _, threaded_cpu_time = measure_time(run_threaded_cpu, 4)
    
    print(f"    CPU任务 - 串行: {seq_time:.2f}秒")
    print(f"    CPU任务 - 多线程: {threaded_cpu_time:.2f}秒")
    print(f"    多线程加速比: {seq_time/threaded_cpu_time:.2f}x")
    
    # IO密集型任务
    def run_sequential_io(task_count=4):
        results = []
        for i in range(task_count):
            result = io_bound_task(0.5)
            results.append(result)
        return results
    
    _, seq_io_time = measure_time(run_sequential_io, 4)
    _, threaded_io_time = measure_time(run_threaded_io, 4)
    
    print(f"    IO任务 - 串行: {seq_io_time:.2f}秒")
    print(f"    IO任务 - 多线程: {threaded_io_time:.2f}秒")
    print(f"    多线程加速比: {seq_io_time/threaded_io_time:.2f}x")
    
    print("\nQ2: 线程同步机制")
    
    class ThreadSafeCounter:
        """线程安全计数器"""
        
        def __init__(self):
            self._value = 0
            self._lock = threading.Lock()
            self._rlock = threading.RLock()
            self._condition = threading.Condition()
            self._event = threading.Event()
        
        def increment(self):
            """使用Lock的线程安全增加"""
            with self._lock:
                self._value += 1
        
        def increment_unsafe(self):
            """非线程安全的增加"""
            self._value += 1
        
        def get_value(self):
            with self._lock:
                return self._value
        
        def reset(self):
            with self._lock:
                self._value = 0
        
        def wait_for_threshold(self, threshold):
            """等待达到阈值"""
            with self._condition:
                while self._value < threshold:
                    self._condition.wait()
                return self._value
        
        def increment_and_notify(self):
            """增加并通知等待的线程"""
            with self._condition:
                self._value += 1
                self._condition.notify_all()
        
        def set_ready(self):
            """设置事件"""
            self._event.set()
        
        def wait_ready(self, timeout=None):
            """等待事件"""
            return self._event.wait(timeout)
    
    # 演示线程同步
    print("  线程同步演示:")
    
    counter = ThreadSafeCounter()
    unsafe_counter = ThreadSafeCounter()
    
    def increment_worker(counter_obj, count, safe=True):
        for _ in range(count):
            if safe:
                counter_obj.increment()
            else:
                counter_obj.increment_unsafe()
    
    # 线程安全vs非安全对比
    threads = []
    for i in range(10):
        safe_thread = threading.Thread(target=increment_worker, 
                                     args=(counter, 1000, True))
        unsafe_thread = threading.Thread(target=increment_worker, 
                                        args=(unsafe_counter, 1000, False))
        threads.extend([safe_thread, unsafe_thread])
    
    for thread in threads:
        thread.start()
    
    for thread in threads:
        thread.join()
    
    print(f"    线程安全计数器: {counter.get_value()} (期望: 10000)")
    print(f"    非安全计数器: {unsafe_counter.get_value()} (期望: 10000)")
    
    # 条件变量演示
    condition_counter = ThreadSafeCounter()
    
    def waiter():
        print("      等待计数器达到5...")
        result = condition_counter.wait_for_threshold(5)
        print(f"      计数器达到阈值: {result}")
    
    def incrementer():
        for i in range(6):
            time.sleep(0.1)
            condition_counter.increment_and_notify()
            print(f"      增加到: {condition_counter.get_value()}")
    
    print("    条件变量演示:")
    waiter_thread = threading.Thread(target=waiter)
    incrementer_thread = threading.Thread(target=incrementer)
    
    waiter_thread.start()
    time.sleep(0.05)  # 确保waiter先运行
    incrementer_thread.start()
    
    waiter_thread.join()
    incrementer_thread.join()
    
    print("\nQ3: 线程池的使用")
    
    def network_request(url_id, delay):
        """模拟网络请求"""
        time.sleep(delay)
        return f"请求{url_id}完成，延迟{delay}秒"
    
    def process_data(data_id):
        """模拟数据处理"""
        time.sleep(0.2)
        return f"数据{data_id}处理完成"
    
    # 演示ThreadPoolExecutor
    print("  线程池演示:")
    
    urls = [(i, 0.3) for i in range(8)]
    
    # 串行执行
    start_time = time.perf_counter()
    serial_results = [network_request(url_id, delay) for url_id, delay in urls]
    serial_time = time.perf_counter() - start_time
    
    # 并行执行
    start_time = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        parallel_results = list(executor.map(lambda x: network_request(*x), urls))
    parallel_time = time.perf_counter() - start_time
    
    print(f"    串行执行: {serial_time:.2f}秒")
    print(f"    并行执行(4线程): {parallel_time:.2f}秒")
    print(f"    加速比: {serial_time/parallel_time:.2f}x")
    
    # 使用submit和as_completed
    print("    异步提交任务:")
    with ThreadPoolExecutor(max_workers=3) as executor:
        future_to_id = {executor.submit(process_data, i): i for i in range(5)}
        
        for future in as_completed(future_to_id):
            data_id = future_to_id[future]
            try:
                result = future.result()
                print(f"      {result}")
            except Exception as e:
                print(f"      任务{data_id}失败: {e}")

# 运行多线程概念
threading_concepts()

# ============================================================================
# 2. 多进程编程
# ============================================================================
print("\n\n🔄 2. 多进程编程")
print("-" * 50)

def multiprocessing_concepts():
    """多进程相关面试题"""
    
    print("Q4: 多进程vs多线程")
    
    def cpu_intensive_task(n):
        """CPU密集型任务"""
        result = 0
        for i in range(n):
            result += i * i
        return result
    
    def compare_approaches():
        """比较不同并发方法"""
        task_count = 4
        n = 2000000
        
        # 串行执行
        start_time = time.perf_counter()
        serial_results = [cpu_intensive_task(n) for _ in range(task_count)]
        serial_time = time.perf_counter() - start_time
        
        # 多线程执行
        start_time = time.perf_counter()
        with ThreadPoolExecutor(max_workers=4) as executor:
            thread_results = list(executor.map(cpu_intensive_task, [n] * task_count))
        thread_time = time.perf_counter() - start_time
        
        # 多进程执行
        start_time = time.perf_counter()
        with ProcessPoolExecutor(max_workers=4) as executor:
            process_results = list(executor.map(cpu_intensive_task, [n] * task_count))
        process_time = time.perf_counter() - start_time
        
        return {
            "串行": serial_time,
            "多线程": thread_time, 
            "多进程": process_time,
            "结果一致": serial_results == thread_results == process_results
        }
    
    # 比较不同方法
    print("  并发方法比较:")
    comparison = compare_approaches()
    
    for method, exec_time in comparison.items():
        if method != "结果一致":
            print(f"    {method}: {exec_time:.2f}秒")
    
    print(f"    结果一致性: {comparison['结果一致']}")
    
    base_time = comparison['串行']
    print(f"    多线程加速比: {base_time/comparison['多线程']:.2f}x")
    print(f"    多进程加速比: {base_time/comparison['多进程']:.2f}x")
    
    print("\nQ5: 进程间通信")
    
    def demonstrate_ipc():
        """演示进程间通信"""
        
        # Queue示例
        def producer(queue, items):
            for item in items:
                queue.put(f"产品_{item}")
                time.sleep(0.1)
            queue.put("STOP")
        
        def consumer(queue, consumer_id):
            results = []
            while True:
                item = queue.get()
                if item == "STOP":
                    queue.put("STOP")  # 传递停止信号
                    break
                results.append(f"消费者{consumer_id}处理{item}")
                time.sleep(0.05)
            return results
        
        # 使用Queue进行通信
        print("    Queue通信:")
        queue = multiprocessing.Queue()
        
        # 启动生产者进程
        producer_process = multiprocessing.Process(
            target=producer, args=(queue, range(5))
        )
        producer_process.start()
        
        # 模拟消费（在主进程中）
        consumed_items = []
        while True:
            try:
                item = queue.get(timeout=1)
                if item == "STOP":
                    break
                consumed_items.append(item)
                print(f"      消费: {item}")
            except:
                break
        
        producer_process.join()
        print(f"      总消费: {len(consumed_items)}个物品")
        
        # Pipe示例
        print("    Pipe通信:")
        
        def sender(conn, messages):
            for msg in messages:
                conn.send(f"消息: {msg}")
                time.sleep(0.1)
            conn.close()
        
        def receiver(conn):
            received = []
            try:
                while True:
                    msg = conn.recv()
                    received.append(msg)
                    print(f"      接收: {msg}")
            except EOFError:
                pass
            return received
        
        parent_conn, child_conn = multiprocessing.Pipe()
        
        sender_process = multiprocessing.Process(
            target=sender, args=(child_conn, ["Hello", "World", "Python"])
        )
        sender_process.start()
        
        # 在主进程中接收
        received_messages = []
        try:
            while True:
                msg = parent_conn.recv()
                received_messages.append(msg)
                print(f"      主进程接收: {msg}")
        except EOFError:
            pass
        
        sender_process.join()
        
        # 共享内存示例
        print("    共享内存:")
        
        def worker(shared_array, start_idx, count):
            for i in range(count):
                shared_array[start_idx + i] = (start_idx + i) ** 2
        
        # 创建共享数组
        shared_array = multiprocessing.Array('i', 10)
        processes = []
        
        # 启动多个进程操作共享内存
        for i in range(2):
            p = multiprocessing.Process(
                target=worker, args=(shared_array, i*5, 5)
            )
            p.start()
            processes.append(p)
        
        for p in processes:
            p.join()
        
        print(f"      共享数组结果: {list(shared_array[:])}")
    
    # 运行IPC演示
    try:
        demonstrate_ipc()
    except Exception as e:
        print(f"    IPC演示出错: {e}")

# 运行多进程概念
multiprocessing_concepts()

# ============================================================================
# 3. 异步编程
# ============================================================================
print("\n\n⚡ 3. 异步编程")
print("-" * 50)

def async_programming():
    """异步编程相关面试题"""
    
    print("Q6: async/await基础")
    
    async def fetch_data(url, delay):
        """模拟异步获取数据"""
        print(f"    开始获取 {url}")
        await asyncio.sleep(delay)
        return f"来自{url}的数据"
    
    async def process_data(data):
        """模拟异步处理数据"""
        print(f"    处理数据: {data}")
        await asyncio.sleep(0.2)
        return f"已处理: {data}"
    
    async def async_pipeline():
        """异步流水线"""
        # 并发获取数据
        tasks = [
            fetch_data("api1.example.com", 1.0),
            fetch_data("api2.example.com", 0.8),
            fetch_data("api3.example.com", 1.2)
        ]
        
        results = await asyncio.gather(*tasks)
        print(f"    获取到 {len(results)} 个结果")
        
        # 串行处理数据
        processed_results = []
        for result in results:
            processed = await process_data(result)
            processed_results.append(processed)
        
        return processed_results
    
    async def run_async_demo():
        print("  异步编程演示:")
        
        start_time = time.perf_counter()
        results = await async_pipeline()
        end_time = time.perf_counter()
        
        print(f"    处理完成，耗时: {end_time - start_time:.2f}秒")
        for result in results:
            print(f"      {result}")
    
    # 运行异步演示
    try:
        asyncio.run(run_async_demo())
    except Exception as e:
        print(f"    异步演示出错: {e}")
    
    print("\nQ7: 异步上下文管理器和迭代器")
    
    class AsyncResource:
        """异步资源管理器"""
        
        def __init__(self, name):
            self.name = name
            self.connected = False
        
        async def __aenter__(self):
            """异步上下文进入"""
            print(f"      连接到资源: {self.name}")
            await asyncio.sleep(0.1)  # 模拟连接时间
            self.connected = True
            return self
        
        async def __aexit__(self, exc_type, exc_val, exc_tb):
            """异步上下文退出"""
            print(f"      断开资源: {self.name}")
            await asyncio.sleep(0.1)  # 模拟断开时间
            self.connected = False
        
        async def operation(self):
            """异步操作"""
            if self.connected:
                await asyncio.sleep(0.2)
                return f"在{self.name}上执行操作"
            else:
                raise RuntimeError("资源未连接")
    
    class AsyncCounter:
        """异步迭代器"""
        
        def __init__(self, start, end, delay=0.1):
            self.current = start
            self.end = end
            self.delay = delay
        
        def __aiter__(self):
            return self
        
        async def __anext__(self):
            if self.current < self.end:
                await asyncio.sleep(self.delay)
                value = self.current
                self.current += 1
                return value
            else:
                raise StopAsyncIteration
    
    async def async_context_demo():
        print("    异步上下文管理器:")
        
        async with AsyncResource("数据库") as db:
            result = await db.operation()
            print(f"      {result}")
        
        print("    异步迭代器:")
        async for num in AsyncCounter(1, 4, 0.2):
            print(f"      计数: {num}")
    
    # 运行异步上下文演示
    try:
        asyncio.run(async_context_demo())
    except Exception as e:
        print(f"    异步上下文演示出错: {e}")
    
    print("\nQ8: 异步队列和信号量")
    
    async def async_producer(queue, producer_id, item_count):
        """异步生产者"""
        for i in range(item_count):
            item = f"生产者{producer_id}_物品{i}"
            await queue.put(item)
            print(f"      生产: {item}")
            await asyncio.sleep(0.1)
    
    async def async_consumer(queue, consumer_id, semaphore):
        """异步消费者"""
        consumed_items = []
        
        while True:
            try:
                # 使用信号量限制并发
                async with semaphore:
                    item = await asyncio.wait_for(queue.get(), timeout=2.0)
                    print(f"      消费者{consumer_id}获取: {item}")
                    await asyncio.sleep(0.2)  # 模拟处理时间
                    consumed_items.append(item)
                    queue.task_done()
            except asyncio.TimeoutError:
                print(f"      消费者{consumer_id}超时退出")
                break
        
        return consumed_items
    
    async def async_queue_demo():
        print("    异步队列和信号量:")
        
        # 创建队列和信号量
        queue = asyncio.Queue(maxsize=5)
        semaphore = asyncio.Semaphore(2)  # 最多2个消费者同时工作
        
        # 创建任务
        producers = [
            asyncio.create_task(async_producer(queue, i, 3))
            for i in range(2)
        ]
        
        consumers = [
            asyncio.create_task(async_consumer(queue, i, semaphore))
            for i in range(3)
        ]
        
        # 等待生产者完成
        await asyncio.gather(*producers)
        print("      所有生产者完成")
        
        # 等待队列清空
        await queue.join()
        
        # 取消消费者任务
        for consumer in consumers:
            consumer.cancel()
        
        # 等待消费者结束
        try:
            await asyncio.gather(*consumers, return_exceptions=True)
        except asyncio.CancelledError:
            pass
        
        print("      队列演示完成")
    
    # 运行异步队列演示
    try:
        asyncio.run(async_queue_demo())
    except Exception as e:
        print(f"    异步队列演示出错: {e}")

# 运行异步编程
async_programming()

# ============================================================================
# 4. 性能分析和优化
# ============================================================================
print("\n\n📊 4. 性能分析和优化")
print("-" * 50)

def performance_optimization():
    """性能分析和优化面试题"""
    
    print("Q9: 性能分析工具")
    
    def fibonacci_recursive(n):
        """递归斐波那契（低效）"""
        if n <= 1:
            return n
        return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)
    
    def fibonacci_iterative(n):
        """迭代斐波那契（高效）"""
        if n <= 1:
            return n
        
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
    @functools.lru_cache(maxsize=None)
    def fibonacci_memoized(n):
        """记忆化斐波那契"""
        if n <= 1:
            return n
        return fibonacci_memoized(n-1) + fibonacci_memoized(n-2)
    
    def profile_functions():
        """性能分析演示"""
        import cProfile
        import pstats
        import io
        
        print("    性能分析对比:")
        
        # 测试不同实现
        n = 35
        
        # 递归版本（会很慢）
        print(f"      计算斐波那契数列第{n}项:")
        
        # 使用time测量
        start_time = time.perf_counter()
        result_iterative = fibonacci_iterative(n)
        iterative_time = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        result_memoized = fibonacci_memoized(n)
        memoized_time = time.perf_counter() - start_time
        
        print(f"        迭代版本: {result_iterative}, 耗时: {iterative_time:.6f}秒")
        print(f"        记忆化版本: {result_memoized}, 耗时: {memoized_time:.6f}秒")
        
        # 使用cProfile分析（仅测试小数值避免太慢）
        print(f"      cProfile分析 (n=25):")
        
        def profile_target():
            fibonacci_iterative(25)
            fibonacci_memoized(25)
        
        pr = cProfile.Profile()
        pr.enable()
        profile_target()
        pr.disable()
        
        # 获取统计信息
        s = io.StringIO()
        ps = pstats.Stats(pr, stream=s)
        ps.sort_stats('cumulative').print_stats(5)  # 显示前5个函数
        
        profile_output = s.getvalue()
        print("        " + "\n        ".join(profile_output.split('\n')[:8]))
    
    # 运行性能分析
    profile_functions()
    
    print("\nQ10: 内存优化")
    
    class MemoryOptimization:
        """内存优化示例"""
        
        def __init__(self):
            self.data = []
        
        def demonstrate_slots(self):
            """__slots__的内存优化"""
            
            class RegularClass:
                def __init__(self, x, y):
                    self.x = x
                    self.y = y
            
            class SlottedClass:
                __slots__ = ['x', 'y']
                
                def __init__(self, x, y):
                    self.x = x
                    self.y = y
            
            # 创建大量对象对比内存使用
            regular_objects = [RegularClass(i, i*2) for i in range(1000)]
            slotted_objects = [SlottedClass(i, i*2) for i in range(1000)]
            
            # 估算内存使用（简化）
            regular_size = sys.getsizeof(regular_objects[0].__dict__) * len(regular_objects)
            slotted_size = sys.getsizeof(slotted_objects[0]) * len(slotted_objects)
            
            print(f"      常规类内存使用: ~{regular_size} bytes")
            print(f"      __slots__类内存使用: ~{slotted_size} bytes")
            print(f"      内存节省: ~{(regular_size-slotted_size)/regular_size*100:.1f}%")
        
        def demonstrate_generators(self):
            """生成器的内存优化"""
            
            def create_list(n):
                """创建列表（占用内存）"""
                return [i * i for i in range(n)]
            
            def create_generator(n):
                """创建生成器（延迟计算）"""
                return (i * i for i in range(n))
            
            n = 10000
            
            # 列表方式
            number_list = create_list(n)
            list_size = sys.getsizeof(number_list)
            
            # 生成器方式
            number_generator = create_generator(n)
            generator_size = sys.getsizeof(number_generator)
            
            print(f"      列表大小: {list_size} bytes")
            print(f"      生成器大小: {generator_size} bytes") 
            print(f"      内存节省: {(list_size-generator_size)/list_size*100:.1f}%")
            
            # 验证功能一致性
            list_sum = sum(number_list)
            generator_sum = sum(create_generator(n))  # 重新创建因为已消耗
            print(f"      计算结果一致: {list_sum == generator_sum}")
        
        def demonstrate_weak_references(self):
            """弱引用避免循环引用"""
            
            class Parent:
                def __init__(self, name):
                    self.name = name
                    self.children = []
                
                def add_child(self, child):
                    self.children.append(child)
                    child.parent = self  # 可能造成循环引用
            
            class ChildWithWeakRef:
                def __init__(self, name, parent=None):
                    self.name = name
                    self._parent_ref = weakref.ref(parent) if parent else None
                
                @property
                def parent(self):
                    if self._parent_ref:
                        return self._parent_ref()
                    return None
                
                @parent.setter
                def parent(self, value):
                    self._parent_ref = weakref.ref(value) if value else None
            
            # 创建对象
            parent = Parent("父节点")
            child = ChildWithWeakRef("子节点")
            parent.add_child(child)
            
            print(f"      父节点: {parent.name}")
            print(f"      子节点: {child.name}")
            print(f"      子节点的父节点: {child.parent.name if child.parent else '已回收'}")
            
            # 删除父节点引用
            parent_name = parent.name
            del parent
            
            # 强制垃圾回收
            gc.collect()
            
            print(f"      删除父节点后，子节点的父节点: {child.parent.name if child.parent else '已回收'}")
    
    # 演示内存优化
    print("  内存优化演示:")
    optimizer = MemoryOptimization()
    
    print("    __slots__优化:")
    optimizer.demonstrate_slots()
    
    print("    生成器优化:")
    optimizer.demonstrate_generators()
    
    print("    弱引用优化:")
    optimizer.demonstrate_weak_references()
    
    print("\nQ11: 算法优化")
    
    def algorithm_optimization():
        """算法优化示例"""
        
        def find_duplicates_naive(arr):
            """朴素查找重复（O(n²)）"""
            duplicates = []
            for i in range(len(arr)):
                for j in range(i + 1, len(arr)):
                    if arr[i] == arr[j] and arr[i] not in duplicates:
                        duplicates.append(arr[i])
            return duplicates
        
        def find_duplicates_optimized(arr):
            """优化查找重复（O(n)）"""
            seen = set()
            duplicates = set()
            
            for item in arr:
                if item in seen:
                    duplicates.add(item)
                else:
                    seen.add(item)
            
            return list(duplicates)
        
        def sort_naive(arr):
            """冒泡排序（O(n²)）"""
            arr = arr.copy()
            n = len(arr)
            for i in range(n):
                for j in range(0, n - i - 1):
                    if arr[j] > arr[j + 1]:
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]
            return arr
        
        def sort_optimized(arr):
            """使用内置排序（O(n log n)）"""
            return sorted(arr)
        
        # 测试算法优化
        test_data = list(range(1000)) + list(range(500, 1500))  # 包含重复
        
        print("    算法优化对比:")
        
        # 查找重复元素
        start_time = time.perf_counter()
        naive_duplicates = find_duplicates_naive(test_data[:200])  # 小数据量避免太慢
        naive_time = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        optimized_duplicates = find_duplicates_optimized(test_data)
        optimized_time = time.perf_counter() - start_time
        
        print(f"      查找重复 - 朴素算法: {naive_time:.6f}秒")
        print(f"      查找重复 - 优化算法: {optimized_time:.6f}秒")
        print(f"      结果一致: {set(naive_duplicates) == set(optimized_duplicates[:len(naive_duplicates)])}")
        
        # 排序比较
        import random
        random_data = test_data.copy()
        random.shuffle(random_data)
        
        start_time = time.perf_counter()
        naive_sorted = sort_naive(random_data[:100])  # 小数据量
        naive_sort_time = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        optimized_sorted = sort_optimized(random_data)
        optimized_sort_time = time.perf_counter() - start_time
        
        print(f"      排序 - 冒泡排序: {naive_sort_time:.6f}秒")
        print(f"      排序 - 内置排序: {optimized_sort_time:.6f}秒")
        print(f"      性能提升: {naive_sort_time/optimized_sort_time:.1f}x")
    
    # 运行算法优化演示
    algorithm_optimization()

# 运行性能优化
performance_optimization()

# ============================================================================
# 5. 并发和性能面试技巧总结
# ============================================================================
print("\n\n🎯 5. 并发和性能面试技巧总结")
print("-" * 50)

def concurrency_performance_tips():
    """并发和性能面试技巧总结"""
    
    print("🏆 并发编程面试要点:")
    
    concurrency_concepts = {
        "GIL理解": [
            "GIL限制真正的多线程并发",
            "IO密集型任务受益于多线程",
            "CPU密集型任务需要多进程",
            "异步编程适合高并发IO"
        ],
        "同步机制": [
            "Lock：基本互斥锁",
            "RLock：可重入锁",
            "Condition：条件变量",
            "Semaphore：信号量",
            "Event：事件同步"
        ],
        "进程通信": [
            "Queue：线程/进程安全队列",
            "Pipe：双向通信管道",
            "共享内存：高性能数据共享",
            "Manager：复杂对象共享"
        ],
        "异步编程": [
            "async/await：协程定义和等待",
            "asyncio.gather：并发执行",
            "异步上下文管理器",
            "异步迭代器"
        ]
    }
    
    for category, items in concurrency_concepts.items():
        print(f"\n{category}:")
        for item in items:
            print(f"  • {item}")
    
    print("\n💡 性能优化策略:")
    
    optimization_strategies = [
        "🔍 性能分析：使用cProfile找出瓶颈",
        "⚡ 算法优化：选择合适的时间复杂度",
        "💾 内存优化：__slots__、生成器、弱引用",
        "🚀 并发处理：根据任务类型选择并发模型",
        "📊 数据结构：选择合适的内置数据结构",
        "🔄 缓存策略：functools.lru_cache等",
        "🎯 热点优化：优化关键路径代码",
        "📈 监控测量：持续监控性能指标"
    ]
    
    for strategy in optimization_strategies:
        print(f"  {strategy}")
    
    print("\n🔥 高频面试问题:")
    
    hot_questions = [
        "解释Python的GIL及其对多线程的影响",
        "什么时候使用多线程vs多进程vs异步？",
        "如何避免线程安全问题？",
        "Python中有哪些同步原语？",
        "如何进行性能分析和优化？",
        "生成器如何节省内存？",
        "async/await的工作原理",
        "如何处理CPU密集型任务的并发？"
    ]
    
    for i, question in enumerate(hot_questions, 1):
        print(f"  {i}. {question}")
    
    print("\n📋 最佳实践:")
    
    best_practices = [
        "选择合适的并发模型（线程/进程/异步）",
        "避免过度优化，先测量后优化",
        "使用线程池和进程池管理资源",
        "正确处理异常和资源清理",
        "理解不同数据结构的性能特征",
        "使用生成器处理大数据集",
        "合理使用缓存和记忆化",
        "监控内存使用和垃圾回收"
    ]
    
    for practice in best_practices:
        print(f"  ✓ {practice}")
    
    print("\n⚠️  常见陷阱:")
    
    common_pitfalls = [
        "忽略GIL对多线程性能的影响",
        "在CPU密集型任务中使用多线程",
        "忘记处理线程同步问题",
        "不正确的异常处理导致资源泄漏",
        "过早优化而不是先分析瓶颈",
        "不理解生成器的一次性消耗特性",
        "循环引用导致的内存泄漏",
        "阻塞操作影响异步性能"
    ]
    
    for pitfall in common_pitfalls:
        print(f"  ⚠️  {pitfall}")

# 运行并发和性能技巧总结
concurrency_performance_tips()

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎉 Python并发和性能优化面试题完成！")
    print("="*70)
    
    print("\n📊 内容覆盖:")
    coverage = [
        "✅ 多线程：GIL影响、同步机制、线程池使用",
        "✅ 多进程：CPU密集型处理、进程间通信、资源共享",
        "✅ 异步编程：async/await、异步上下文、异步队列",
        "✅ 性能分析：cProfile使用、内存优化、算法优化",
        "✅ 最佳实践：并发模型选择、性能监控、常见陷阱",
        "✅ 面试技巧：核心概念、高频问题、答题策略"
    ]
    
    for item in coverage:
        print(f"  {item}")
    
    print("\n💪 并发性能全掌握，高级面试不发怵！")
