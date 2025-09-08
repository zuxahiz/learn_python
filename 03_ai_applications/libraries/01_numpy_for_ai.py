#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI开发核心库 - NumPy科学计算

本文件介绍NumPy在AI开发中的核心应用，包括：
数组操作、数学计算、线性代数、统计分析等
"""

# 检查NumPy安装
try:
    import numpy as np
    import matplotlib.pyplot as plt
    print(f"✅ NumPy版本: {np.__version__}")
except ImportError:
    print("❌ NumPy未安装，请运行: pip install numpy matplotlib")
    exit(1)

print("="*60)
print("NumPy在AI开发中的应用")
print("="*60)

# 1. NumPy数组基础
print("\n1. NumPy数组基础")
print("-" * 40)

# 创建数组
print("创建数组:")
arr1d = np.array([1, 2, 3, 4, 5])
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
arr3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

print(f"  一维数组: {arr1d}")
print(f"  二维数组:\n{arr2d}")
print(f"  三维数组形状: {arr3d.shape}")

# 数组属性
print(f"\n数组属性:")
print(f"  形状 (shape): {arr2d.shape}")
print(f"  维度 (ndim): {arr2d.ndim}")
print(f"  元素类型 (dtype): {arr2d.dtype}")
print(f"  元素个数 (size): {arr2d.size}")
print(f"  内存大小 (bytes): {arr2d.nbytes}")

# 创建特殊数组
print(f"\n创建特殊数组:")
zeros = np.zeros((3, 4))
ones = np.ones((2, 3))
identity = np.eye(3)
random_array = np.random.random((2, 3))
arange_array = np.arange(0, 10, 2)
linspace_array = np.linspace(0, 1, 5)

print(f"  零数组:\n{zeros}")
print(f"  一数组:\n{ones}")
print(f"  单位矩阵:\n{identity}")
print(f"  随机数组:\n{random_array}")
print(f"  等差数列: {arange_array}")
print(f"  等间距数列: {linspace_array}")

# 2. 数组操作和索引
print("\n2. 数组操作和索引")
print("-" * 40)

# 基本索引
arr = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [9, 10, 11, 12]])

print(f"原数组:\n{arr}")
print(f"  元素 [1,2]: {arr[1, 2]}")
print(f"  第一行: {arr[0, :]}")
print(f"  第二列: {arr[:, 1]}")
print(f"  子数组:\n{arr[0:2, 1:3]}")

# 布尔索引
print(f"\n布尔索引:")
mask = arr > 6
print(f"  大于6的元素: {arr[mask]}")
print(f"  条件索引: {arr[arr % 2 == 0]}")  # 偶数

# 花式索引
print(f"\n花式索引:")
indices = [0, 2]
print(f"  选择行0和2:\n{arr[indices]}")
print(f"  选择特定位置: {arr[[0, 1, 2], [1, 2, 3]]}")

# 3. 数学运算
print("\n3. 数学运算")
print("-" * 40)

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(f"矩阵a:\n{a}")
print(f"矩阵b:\n{b}")

# 基本运算（元素级）
print(f"\n元素级运算:")
print(f"  加法: a + b =\n{a + b}")
print(f"  乘法: a * b =\n{a * b}")
print(f"  幂运算: a ** 2 =\n{a ** 2}")

# 数学函数
print(f"\n数学函数:")
x = np.array([0, np.pi/4, np.pi/2, np.pi])
print(f"  角度: {x}")
print(f"  sin值: {np.sin(x)}")
print(f"  cos值: {np.cos(x)}")
print(f"  exp值: {np.exp([1, 2, 3])}")
print(f"  log值: {np.log([1, np.e, np.e**2])}")

# 4. 线性代数
print("\n4. 线性代数")
print("-" * 40)

# 矩阵运算
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"矩阵A:\n{A}")
print(f"矩阵B:\n{B}")

# 矩阵乘法
print(f"\n矩阵运算:")
print(f"  矩阵乘法 A @ B =\n{A @ B}")
print(f"  转置 A.T =\n{A.T}")

# 矩阵分解
print(f"\n矩阵分解:")
try:
    inv_A = np.linalg.inv(A)
    print(f"  逆矩阵:\n{inv_A}")
    print(f"  验证: A @ inv(A) =\n{A @ inv_A}")
except np.linalg.LinAlgError:
    print("  矩阵不可逆")

# 特征值和特征向量
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"  特征值: {eigenvalues}")
print(f"  特征向量:\n{eigenvectors}")

# SVD分解
U, s, Vt = np.linalg.svd(A)
print(f"  SVD分解:")
print(f"    U矩阵:\n{U}")
print(f"    奇异值: {s}")
print(f"    V^T矩阵:\n{Vt}")

# 5. 统计分析
print("\n5. 统计分析")
print("-" * 40)

# 生成测试数据
np.random.seed(42)
data = np.random.normal(100, 15, 1000)  # 均值100，标准差15

print(f"统计指标:")
print(f"  均值: {np.mean(data):.2f}")
print(f"  中位数: {np.median(data):.2f}")
print(f"  标准差: {np.std(data):.2f}")
print(f"  方差: {np.var(data):.2f}")
print(f"  最小值: {np.min(data):.2f}")
print(f"  最大值: {np.max(data):.2f}")
print(f"  25%分位数: {np.percentile(data, 25):.2f}")
print(f"  75%分位数: {np.percentile(data, 75):.2f}")

# 相关性分析
x = np.random.randn(100)
y = 2 * x + np.random.randn(100) * 0.5  # y与x相关

correlation_matrix = np.corrcoef(x, y)
print(f"\n相关性分析:")
print(f"  相关系数矩阵:\n{correlation_matrix}")

# 6. 形状操作和广播
print("\n6. 形状操作和广播")
print("-" * 40)

# 形状操作
arr = np.arange(12)
print(f"原数组: {arr}")
print(f"重塑为(3,4):\n{arr.reshape(3, 4)}")
print(f"重塑为(2,2,3):\n{arr.reshape(2, 2, 3)}")

# 数组连接
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

print(f"\n数组连接:")
print(f"  垂直连接:\n{np.vstack((arr1, arr2))}")
print(f"  水平连接:\n{np.hstack((arr1, arr2))}")

# 广播机制
print(f"\n广播机制:")
a = np.array([[1, 2, 3],
              [4, 5, 6]])
b = np.array([10, 20, 30])

print(f"  矩阵a:\n{a}")
print(f"  向量b: {b}")
print(f"  广播相加:\n{a + b}")

# 7. AI中的实际应用
print("\n7. AI中的实际应用")
print("-" * 40)

# 应用1: 图像处理
print("应用1: 图像处理")
# 模拟灰度图像
image = np.random.randint(0, 256, (100, 100), dtype=np.uint8)
print(f"  图像形状: {image.shape}")
print(f"  像素值范围: {image.min()} - {image.max()}")

# 图像归一化
normalized_image = image / 255.0
print(f"  归一化后范围: {normalized_image.min():.3f} - {normalized_image.max():.3f}")

# 图像操作
flipped_image = np.flipud(image)  # 垂直翻转
rotated_image = np.rot90(image)   # 旋转90度
print(f"  翻转后形状: {flipped_image.shape}")
print(f"  旋转后形状: {rotated_image.shape}")

# 应用2: 特征工程
print(f"\n应用2: 特征工程")
# 模拟数据集
np.random.seed(42)
features = np.random.randn(1000, 5)  # 1000个样本，5个特征

print(f"  原始特征形状: {features.shape}")

# 标准化
mean = np.mean(features, axis=0)
std = np.std(features, axis=0)
standardized_features = (features - mean) / std

print(f"  标准化后均值: {np.mean(standardized_features, axis=0)}")
print(f"  标准化后标准差: {np.std(standardized_features, axis=0)}")

# 主成分分析（简化版）
print(f"\n应用3: 主成分分析")
# 计算协方差矩阵
cov_matrix = np.cov(standardized_features.T)
print(f"  协方差矩阵形状: {cov_matrix.shape}")

# 计算特征值和特征向量
eigenvals, eigenvects = np.linalg.eig(cov_matrix)
print(f"  特征值: {eigenvals}")

# 按特征值排序
idx = np.argsort(eigenvals)[::-1]
eigenvals_sorted = eigenvals[idx]
eigenvects_sorted = eigenvects[:, idx]

print(f"  主成分解释方差比: {eigenvals_sorted / np.sum(eigenvals_sorted)}")

# 8. 神经网络中的应用
print("\n8. 神经网络中的应用")
print("-" * 40)

# 激活函数实现
def sigmoid(x):
    """Sigmoid激活函数"""
    return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

def relu(x):
    """ReLU激活函数"""
    return np.maximum(0, x)

def softmax(x):
    """Softmax激活函数"""
    exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
    return exp_x / np.sum(exp_x, axis=-1, keepdims=True)

# 测试激活函数
x = np.linspace(-5, 5, 100)
sigmoid_output = sigmoid(x)
relu_output = relu(x)

print(f"激活函数测试:")
print(f"  输入范围: {x.min():.1f} 到 {x.max():.1f}")
print(f"  Sigmoid输出范围: {sigmoid_output.min():.3f} 到 {sigmoid_output.max():.3f}")
print(f"  ReLU输出范围: {relu_output.min():.1f} 到 {relu_output.max():.1f}")

# 简单的前向传播
def forward_pass(X, W1, b1, W2, b2):
    """简单的两层神经网络前向传播"""
    # 第一层
    z1 = np.dot(X, W1) + b1
    a1 = relu(z1)
    
    # 第二层
    z2 = np.dot(a1, W2) + b2
    a2 = sigmoid(z2)
    
    return a2

# 初始化权重和偏置
np.random.seed(42)
input_size, hidden_size, output_size = 4, 6, 1
W1 = np.random.randn(input_size, hidden_size) * 0.1
b1 = np.zeros((1, hidden_size))
W2 = np.random.randn(hidden_size, output_size) * 0.1
b2 = np.zeros((1, output_size))

# 测试前向传播
X_test = np.random.randn(10, input_size)
output = forward_pass(X_test, W1, b1, W2, b2)

print(f"\n神经网络测试:")
print(f"  输入形状: {X_test.shape}")
print(f"  输出形状: {output.shape}")
print(f"  输出范围: {output.min():.3f} 到 {output.max():.3f}")

# 9. 性能优化技巧
print("\n9. 性能优化技巧")
print("-" * 40)

import time

# 比较不同方法的性能
size = 1000

# 方法1: Python循环
def python_sum(arr):
    """Python循环求和"""
    total = 0
    for i in range(len(arr)):
        total += arr[i]
    return total

# 方法2: NumPy向量化
def numpy_sum(arr):
    """NumPy向量化求和"""
    return np.sum(arr)

# 性能测试
test_array = np.random.randn(size)

# Python循环
start_time = time.time()
for _ in range(1000):
    result1 = python_sum(test_array)
python_time = time.time() - start_time

# NumPy向量化
start_time = time.time()
for _ in range(1000):
    result2 = numpy_sum(test_array)
numpy_time = time.time() - start_time

print(f"性能对比 (1000次求和):")
print(f"  Python循环: {python_time:.4f}秒")
print(f"  NumPy向量化: {numpy_time:.4f}秒")
print(f"  性能提升: {python_time/numpy_time:.1f}倍")
print(f"  结果一致: {np.isclose(result1, result2)}")

# 内存使用优化
print(f"\n内存使用优化:")
# 原地操作
a = np.random.randn(1000)
b = np.random.randn(1000)

# 创建新数组
c = a + b
print(f"  创建新数组: c = a + b")

# 原地操作
a += b  # 等价于 np.add(a, b, out=a)
print(f"  原地操作: a += b")
print(f"  结果一致: {np.allclose(a, c)}")

# 10. 实战练习
print("\n10. 实战练习")
print("-" * 40)

# 练习1: 实现K-means聚类
def kmeans_simple(X, k, max_iters=100):
    """简单的K-means聚类实现"""
    # 随机初始化中心点
    centroids = X[np.random.choice(X.shape[0], k, replace=False)]
    
    for _ in range(max_iters):
        # 分配每个点到最近的中心
        distances = np.sqrt(((X - centroids[:, np.newaxis])**2).sum(axis=2))
        labels = np.argmin(distances, axis=0)
        
        # 更新中心点
        new_centroids = np.array([X[labels == i].mean(axis=0) for i in range(k)])
        
        # 检查收敛
        if np.allclose(centroids, new_centroids):
            break
        
        centroids = new_centroids
    
    return labels, centroids

# 测试K-means
np.random.seed(42)
# 生成测试数据
cluster1 = np.random.multivariate_normal([2, 2], [[1, 0], [0, 1]], 50)
cluster2 = np.random.multivariate_normal([-2, -2], [[1, 0], [0, 1]], 50)
X = np.vstack([cluster1, cluster2])

labels, centroids = kmeans_simple(X, k=2)
print(f"K-means聚类结果:")
print(f"  数据点数量: {X.shape[0]}")
print(f"  聚类中心:\n{centroids}")
print(f"  各类别点数: {np.bincount(labels)}")

# 练习2: 实现线性回归
def linear_regression(X, y):
    """使用正规方程实现线性回归"""
    # 添加偏置项
    X_with_bias = np.column_stack([np.ones(X.shape[0]), X])
    
    # 正规方程: θ = (X^T X)^(-1) X^T y
    theta = np.linalg.inv(X_with_bias.T @ X_with_bias) @ X_with_bias.T @ y
    
    return theta

# 生成线性回归测试数据
np.random.seed(42)
X_lr = np.random.randn(100, 1)
y_lr = 3 * X_lr.flatten() + 2 + np.random.randn(100) * 0.5

# 训练模型
theta = linear_regression(X_lr, y_lr)
print(f"\n线性回归结果:")
print(f"  真实参数: w=3, b=2")
print(f"  估计参数: w={theta[1]:.3f}, b={theta[0]:.3f}")

# 预测
X_test = np.array([[0], [1], [2]])
X_test_with_bias = np.column_stack([np.ones(X_test.shape[0]), X_test])
predictions = X_test_with_bias @ theta
print(f"  测试预测: {predictions}")

print("\n" + "="*60)
print("NumPy在AI开发中的应用教程完成！")
print("="*60)

print(f"\n🎯 关键要点:")
print(f"  - NumPy是AI/ML的基础，几乎所有库都基于它")
print(f"  - 向量化操作比Python循环快几十倍")
print(f"  - 掌握数组操作是深度学习的前提")
print(f"  - 线性代数运算是神经网络的核心")
print(f"  - 广播机制让代码更简洁高效")
print(f"  - 统计分析功能支持数据探索")
print(f"  - 内存优化对大规模数据很重要")
