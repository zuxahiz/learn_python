#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI开发核心库 - Matplotlib数据可视化

本文件介绍Matplotlib在AI和数据科学中的应用，包括：
基础绘图、统计图表、3D可视化、动画制作、AI模型可视化等
"""

# 检查Matplotlib安装
try:
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    import matplotlib.animation as animation
    from mpl_toolkits.mplot3d import Axes3D
    import numpy as np
    import pandas as pd
    import seaborn as sns
    from sklearn.datasets import make_classification, make_regression, load_iris, load_digits
    from sklearn.cluster import KMeans
    from sklearn.decomposition import PCA
    from sklearn.linear_model import LinearRegression
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.neural_network import MLPClassifier
    import warnings
    warnings.filterwarnings('ignore')
    
    print(f"✅ Matplotlib版本: {plt.matplotlib.__version__}")
    print(f"✅ 所有依赖库导入成功")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install matplotlib seaborn scikit-learn")
    exit(1)

print("="*70)
print("Matplotlib数据可视化在AI中的应用")
print("="*70)

# 设置中文字体和图形样式
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.style.use('default')

# 1. 基础绘图和样式设置
print("\n1. 基础绘图和样式设置")
print("-" * 50)

def basic_plotting_examples():
    """基础绘图示例"""
    
    # 创建示例数据
    x = np.linspace(0, 10, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)
    y3 = np.sin(x) * np.cos(x)
    
    # 创建子图
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('基础绘图示例大全', fontsize=16, fontweight='bold')
    
    # 线性图
    axes[0, 0].plot(x, y1, 'b-', label='sin(x)', linewidth=2)
    axes[0, 0].plot(x, y2, 'r--', label='cos(x)', linewidth=2)
    axes[0, 0].set_title('线性图')
    axes[0, 0].set_xlabel('X轴')
    axes[0, 0].set_ylabel('Y轴')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 散点图
    np.random.seed(42)
    x_scatter = np.random.randn(200)
    y_scatter = 2 * x_scatter + np.random.randn(200)
    colors = np.random.rand(200)
    sizes = 1000 * np.random.rand(200)
    
    scatter = axes[0, 1].scatter(x_scatter, y_scatter, c=colors, s=sizes, alpha=0.6, cmap='viridis')
    axes[0, 1].set_title('彩色散点图')
    axes[0, 1].set_xlabel('X轴')
    axes[0, 1].set_ylabel('Y轴')
    plt.colorbar(scatter, ax=axes[0, 1])
    
    # 柱状图
    categories = ['类别A', '类别B', '类别C', '类别D', '类别E']
    values = [23, 17, 35, 29, 12]
    bars = axes[1, 0].bar(categories, values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
    axes[1, 0].set_title('柱状图')
    axes[1, 0].set_ylabel('数值')
    
    # 在柱子上添加数值标签
    for bar, value in zip(bars, values):
        height = bar.get_height()
        axes[1, 0].text(bar.get_x() + bar.get_width()/2., height + 0.5,
                        f'{value}', ha='center', va='bottom')
    
    # 饼图
    labels = ['部分1', '部分2', '部分3', '部分4']
    sizes = [30, 25, 20, 25]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    explode = (0, 0.1, 0, 0)  # 突出显示第二部分
    
    axes[1, 1].pie(sizes, explode=explode, labels=labels, colors=colors,
                   autopct='%1.1f%%', shadow=True, startangle=90)
    axes[1, 1].set_title('饼图')
    
    plt.tight_layout()
    plt.savefig('basic_plotting_examples.png', dpi=300, bbox_inches='tight')
    print("✅ 基础绘图示例已保存为 basic_plotting_examples.png")
    plt.show()
    plt.close()

# 运行基础绘图示例
basic_plotting_examples()

# 2. AI数据集可视化
print("\n2. AI数据集可视化")
print("-" * 50)

def visualize_ai_datasets():
    """可视化常用AI数据集"""
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('AI数据集可视化示例', fontsize=16, fontweight='bold')
    
    # 1. 鸢尾花数据集 - 分类问题
    iris = load_iris()
    iris_df = pd.DataFrame(iris.data, columns=iris.feature_names)
    iris_df['species'] = iris.target
    
    # 散点图矩阵的一部分
    species_names = ['Setosa', 'Versicolor', 'Virginica']
    colors = ['red', 'green', 'blue']
    
    for i, (species, color) in enumerate(zip(species_names, colors)):
        mask = iris_df['species'] == i
        axes[0, 0].scatter(iris_df[mask]['sepal length (cm)'], 
                          iris_df[mask]['sepal width (cm)'], 
                          c=color, label=species, alpha=0.7, s=50)
    
    axes[0, 0].set_title('鸢尾花数据集 - 花萼特征')
    axes[0, 0].set_xlabel('花萼长度 (cm)')
    axes[0, 0].set_ylabel('花萼宽度 (cm)')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 手写数字数据集 - 图像数据
    digits = load_digits()
    # 显示前16个数字
    for i in range(16):
        ax = plt.subplot(4, 4, i + 1)
        plt.imshow(digits.images[i], cmap='gray')
        plt.title(f'数字: {digits.target[i]}')
        plt.axis('off')
    
    # 在主图中显示一个数字作为示例
    axes[0, 1].imshow(digits.images[0], cmap='gray')
    axes[0, 1].set_title(f'手写数字示例: {digits.target[0]}')
    axes[0, 1].axis('off')
    
    # 3. 合成分类数据集
    X_class, y_class = make_classification(n_samples=300, n_features=2, n_redundant=0, 
                                          n_informative=2, n_clusters_per_class=1, 
                                          random_state=42)
    
    scatter = axes[0, 2].scatter(X_class[:, 0], X_class[:, 1], c=y_class, 
                                cmap='viridis', alpha=0.7, s=50)
    axes[0, 2].set_title('合成分类数据集')
    axes[0, 2].set_xlabel('特征1')
    axes[0, 2].set_ylabel('特征2')
    plt.colorbar(scatter, ax=axes[0, 2])
    
    # 4. 回归数据集
    X_reg, y_reg = make_regression(n_samples=100, n_features=1, noise=20, random_state=42)
    
    # 拟合线性回归
    lr = LinearRegression()
    lr.fit(X_reg, y_reg)
    y_pred = lr.predict(X_reg)
    
    axes[1, 0].scatter(X_reg, y_reg, alpha=0.7, label='实际数据')
    axes[1, 0].plot(X_reg, y_pred, 'r-', linewidth=2, label='回归线')
    axes[1, 0].set_title('线性回归数据集')
    axes[1, 0].set_xlabel('特征')
    axes[1, 0].set_ylabel('目标值')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 5. 聚类数据可视化
    # 生成聚类数据
    from sklearn.datasets import make_blobs
    X_cluster, y_cluster = make_blobs(n_samples=300, centers=4, cluster_std=0.60, 
                                     random_state=42)
    
    # K-means聚类
    kmeans = KMeans(n_clusters=4, random_state=42)
    y_kmeans = kmeans.fit_predict(X_cluster)
    
    axes[1, 1].scatter(X_cluster[:, 0], X_cluster[:, 1], c=y_kmeans, 
                      cmap='viridis', alpha=0.7, s=50)
    
    # 绘制聚类中心
    centers = kmeans.cluster_centers_
    axes[1, 1].scatter(centers[:, 0], centers[:, 1], c='red', marker='x', 
                      s=200, linewidths=3, label='聚类中心')
    axes[1, 1].set_title('K-means聚类结果')
    axes[1, 1].set_xlabel('特征1')
    axes[1, 1].set_ylabel('特征2')
    axes[1, 1].legend()
    
    # 6. 特征重要性可视化
    # 使用决策树获取特征重要性
    feature_names = ['特征1', '特征2', '特征3', '特征4', '特征5']
    importances = [0.35, 0.25, 0.20, 0.15, 0.05]
    
    y_pos = np.arange(len(feature_names))
    bars = axes[1, 2].barh(y_pos, importances, color='skyblue')
    axes[1, 2].set_yticks(y_pos)
    axes[1, 2].set_yticklabels(feature_names)
    axes[1, 2].set_xlabel('重要性')
    axes[1, 2].set_title('特征重要性')
    
    # 在条形图上添加数值
    for i, (bar, importance) in enumerate(zip(bars, importances)):
        width = bar.get_width()
        axes[1, 2].text(width + 0.01, bar.get_y() + bar.get_height()/2, 
                        f'{importance:.2f}', ha='left', va='center')
    
    plt.tight_layout()
    plt.savefig('ai_datasets_visualization.png', dpi=300, bbox_inches='tight')
    print("✅ AI数据集可视化已保存为 ai_datasets_visualization.png")
    plt.show()
    plt.close()

# 运行AI数据集可视化
visualize_ai_datasets()

# 3. 模型性能可视化
print("\n3. 模型性能可视化")
print("-" * 50)

def visualize_model_performance():
    """可视化机器学习模型性能"""
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('机器学习模型性能可视化', fontsize=16, fontweight='bold')
    
    # 1. 学习曲线
    epochs = np.arange(1, 101)
    train_loss = 2.0 * np.exp(-epochs/20) + 0.1 + 0.05 * np.random.randn(100)
    val_loss = 2.2 * np.exp(-epochs/25) + 0.15 + 0.08 * np.random.randn(100)
    
    axes[0, 0].plot(epochs, train_loss, 'b-', label='训练损失', linewidth=2)
    axes[0, 0].plot(epochs, val_loss, 'r-', label='验证损失', linewidth=2)
    axes[0, 0].set_title('训练过程中的损失变化')
    axes[0, 0].set_xlabel('训练轮数')
    axes[0, 0].set_ylabel('损失值')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 混淆矩阵
    from sklearn.metrics import confusion_matrix
    import itertools
    
    # 生成模拟的混淆矩阵
    cm = np.array([[85, 3, 2], [4, 78, 8], [1, 6, 83]])
    classes = ['类别A', '类别B', '类别C']
    
    im = axes[0, 1].imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
    axes[0, 1].set_title('混淆矩阵')
    tick_marks = np.arange(len(classes))
    axes[0, 1].set_xticks(tick_marks)
    axes[0, 1].set_xticklabels(classes)
    axes[0, 1].set_yticks(tick_marks)
    axes[0, 1].set_yticklabels(classes)
    
    # 添加数值标签
    thresh = cm.max() / 2.
    for i, j in itertools.product(range(cm.shape[0]), range(cm.shape[1])):
        axes[0, 1].text(j, i, format(cm[i, j], 'd'),
                       horizontalalignment="center",
                       color="white" if cm[i, j] > thresh else "black")
    
    axes[0, 1].set_ylabel('真实标签')
    axes[0, 1].set_xlabel('预测标签')
    
    # 3. ROC曲线
    from sklearn.metrics import roc_curve, auc
    
    # 生成模拟ROC数据
    fpr = np.array([0, 0.1, 0.15, 0.3, 0.4, 0.7, 1.0])
    tpr = np.array([0, 0.5, 0.7, 0.8, 0.85, 0.95, 1.0])
    roc_auc = auc(fpr, tpr)
    
    axes[0, 2].plot(fpr, tpr, color='darkorange', lw=2, 
                   label=f'ROC曲线 (AUC = {roc_auc:.2f})')
    axes[0, 2].plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', 
                   label='随机分类器')
    axes[0, 2].set_xlim([0.0, 1.0])
    axes[0, 2].set_ylim([0.0, 1.05])
    axes[0, 2].set_xlabel('假正率')
    axes[0, 2].set_ylabel('真正率')
    axes[0, 2].set_title('ROC曲线')
    axes[0, 2].legend(loc="lower right")
    axes[0, 2].grid(True, alpha=0.3)
    
    # 4. 特征分布比较
    np.random.seed(42)
    class_0 = np.random.normal(2, 1, 1000)
    class_1 = np.random.normal(4, 1.2, 1000)
    
    axes[1, 0].hist(class_0, bins=50, alpha=0.7, label='类别0', color='blue', density=True)
    axes[1, 0].hist(class_1, bins=50, alpha=0.7, label='类别1', color='red', density=True)
    axes[1, 0].set_title('不同类别的特征分布')
    axes[1, 0].set_xlabel('特征值')
    axes[1, 0].set_ylabel('密度')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 5. 模型对比
    models = ['逻辑回归', '随机森林', '支持向量机', '神经网络', 'XGBoost']
    accuracy = [0.82, 0.89, 0.85, 0.91, 0.93]
    precision = [0.80, 0.87, 0.83, 0.89, 0.91]
    recall = [0.78, 0.85, 0.81, 0.88, 0.90]
    
    x = np.arange(len(models))
    width = 0.25
    
    bars1 = axes[1, 1].bar(x - width, accuracy, width, label='准确率', color='skyblue')
    bars2 = axes[1, 1].bar(x, precision, width, label='精确率', color='lightgreen')
    bars3 = axes[1, 1].bar(x + width, recall, width, label='召回率', color='lightcoral')
    
    axes[1, 1].set_xlabel('模型')
    axes[1, 1].set_ylabel('分数')
    axes[1, 1].set_title('不同模型性能对比')
    axes[1, 1].set_xticks(x)
    axes[1, 1].set_xticklabels(models, rotation=45, ha='right')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    # 添加数值标签
    def add_value_labels(bars):
        for bar in bars:
            height = bar.get_height()
            axes[1, 1].text(bar.get_x() + bar.get_width()/2., height + 0.01,
                           f'{height:.2f}', ha='center', va='bottom')
    
    add_value_labels(bars1)
    add_value_labels(bars2)
    add_value_labels(bars3)
    
    # 6. 降维可视化 (PCA)
    # 生成高维数据
    X_high_dim, y_high_dim = make_classification(n_samples=300, n_features=10, 
                                                n_informative=3, n_redundant=3,
                                                n_clusters_per_class=1, random_state=42)
    
    # PCA降维到2D
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_high_dim)
    
    scatter = axes[1, 2].scatter(X_pca[:, 0], X_pca[:, 1], c=y_high_dim, 
                                cmap='viridis', alpha=0.7, s=50)
    axes[1, 2].set_title(f'PCA降维可视化\n解释方差比: {pca.explained_variance_ratio_.sum():.2f}')
    axes[1, 2].set_xlabel(f'第一主成分 ({pca.explained_variance_ratio_[0]:.2f})')
    axes[1, 2].set_ylabel(f'第二主成分 ({pca.explained_variance_ratio_[1]:.2f})')
    plt.colorbar(scatter, ax=axes[1, 2])
    
    plt.tight_layout()
    plt.savefig('model_performance_visualization.png', dpi=300, bbox_inches='tight')
    print("✅ 模型性能可视化已保存为 model_performance_visualization.png")
    plt.show()
    plt.close()

# 运行模型性能可视化
visualize_model_performance()

# 4. 深度学习可视化
print("\n4. 深度学习可视化")
print("-" * 50)

def visualize_deep_learning():
    """深度学习相关可视化"""
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('深度学习可视化示例', fontsize=16, fontweight='bold')
    
    # 1. 激活函数可视化
    x = np.linspace(-5, 5, 1000)
    
    # 定义激活函数
    def sigmoid(x):
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))
    
    def tanh(x):
        return np.tanh(x)
    
    def relu(x):
        return np.maximum(0, x)
    
    def leaky_relu(x, alpha=0.01):
        return np.where(x > 0, x, alpha * x)
    
    # 绘制激活函数
    axes[0, 0].plot(x, sigmoid(x), label='Sigmoid', linewidth=2)
    axes[0, 0].plot(x, tanh(x), label='Tanh', linewidth=2)
    axes[0, 0].plot(x, relu(x), label='ReLU', linewidth=2)
    axes[0, 0].plot(x, leaky_relu(x), label='Leaky ReLU', linewidth=2)
    
    axes[0, 0].set_title('常用激活函数')
    axes[0, 0].set_xlabel('输入值')
    axes[0, 0].set_ylabel('输出值')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].axhline(y=0, color='k', linestyle='-', alpha=0.3)
    axes[0, 0].axvline(x=0, color='k', linestyle='-', alpha=0.3)
    
    # 2. 神经网络架构可视化
    ax = axes[0, 1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.set_title('简单神经网络架构')
    ax.axis('off')
    
    # 绘制神经元
    layer_sizes = [4, 6, 4, 2]
    layer_positions = [1, 3.5, 6, 8.5]
    neuron_positions = {}
    
    colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow']
    
    for layer_idx, (size, x_pos) in enumerate(zip(layer_sizes, layer_positions)):
        neuron_positions[layer_idx] = []
        y_positions = np.linspace(1, 7, size)
        
        for neuron_idx, y_pos in enumerate(y_positions):
            circle = plt.Circle((x_pos, y_pos), 0.2, color=colors[layer_idx], 
                              alpha=0.8, zorder=3)
            ax.add_patch(circle)
            neuron_positions[layer_idx].append((x_pos, y_pos))
    
    # 绘制连接线
    for layer_idx in range(len(layer_sizes) - 1):
        for start_pos in neuron_positions[layer_idx]:
            for end_pos in neuron_positions[layer_idx + 1]:
                ax.plot([start_pos[0], end_pos[0]], [start_pos[1], end_pos[1]], 
                       'gray', alpha=0.3, linewidth=0.5, zorder=1)
    
    # 添加标签
    layer_labels = ['输入层\n(4个神经元)', '隐藏层1\n(6个神经元)', 
                   '隐藏层2\n(4个神经元)', '输出层\n(2个神经元)']
    for label, x_pos in zip(layer_labels, layer_positions):
        ax.text(x_pos, 0.3, label, ha='center', va='center', fontsize=10, 
               bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    # 3. 损失函数可视化
    epochs = np.arange(1, 101)
    
    # 模拟不同优化器的收敛过程
    sgd_loss = 2.0 * (1.05) ** (-epochs/10) + 0.1 + 0.05 * np.sin(epochs/5)
    adam_loss = 2.0 * (1.08) ** (-epochs/8) + 0.08 + 0.02 * np.sin(epochs/10)
    rmsprop_loss = 2.0 * (1.06) ** (-epochs/9) + 0.12 + 0.03 * np.sin(epochs/7)
    
    axes[1, 0].plot(epochs, sgd_loss, label='SGD', linewidth=2, alpha=0.8)
    axes[1, 0].plot(epochs, adam_loss, label='Adam', linewidth=2, alpha=0.8)
    axes[1, 0].plot(epochs, rmsprop_loss, label='RMSprop', linewidth=2, alpha=0.8)
    
    axes[1, 0].set_title('不同优化器的收敛过程')
    axes[1, 0].set_xlabel('训练轮数')
    axes[1, 0].set_ylabel('损失值')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].set_yscale('log')
    
    # 4. 卷积操作可视化
    ax = axes[1, 1]
    ax.set_title('卷积操作示例')
    ax.axis('off')
    
    # 创建简单的输入矩阵和卷积核
    input_matrix = np.random.rand(5, 5)
    kernel = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]])
    
    # 绘制输入矩阵
    im1 = ax.imshow(input_matrix, cmap='viridis', extent=[0, 5, 0, 5])
    ax.text(2.5, -0.5, '输入特征图 (5×5)', ha='center', fontsize=12)
    
    # 绘制卷积核
    ax2 = ax.inset_axes([0.7, 0.7, 0.25, 0.25])
    im2 = ax2.imshow(kernel, cmap='RdBu', vmin=-1, vmax=1)
    ax2.set_title('卷积核 (3×3)', fontsize=10)
    ax2.set_xticks([])
    ax2.set_yticks([])
    
    # 添加箭头和说明
    ax.annotate('卷积操作', xy=(3.5, 2.5), xytext=(6, 4),
               arrowprops=dict(arrowstyle='->', lw=2, color='red'),
               fontsize=12, color='red', weight='bold')
    
    plt.tight_layout()
    plt.savefig('deep_learning_visualization.png', dpi=300, bbox_inches='tight')
    print("✅ 深度学习可视化已保存为 deep_learning_visualization.png")
    plt.show()
    plt.close()

# 运行深度学习可视化
visualize_deep_learning()

# 5. 3D可视化
print("\n5. 3D可视化")
print("-" * 50)

def create_3d_visualizations():
    """创建3D可视化"""
    
    fig = plt.figure(figsize=(18, 12))
    fig.suptitle('3D数据可视化示例', fontsize=16, fontweight='bold')
    
    # 1. 3D散点图
    ax1 = fig.add_subplot(2, 3, 1, projection='3d')
    
    # 生成3D数据
    n = 300
    x = np.random.randn(n)
    y = np.random.randn(n)
    z = x + y + np.random.randn(n) * 0.3
    colors = x + y
    
    scatter = ax1.scatter(x, y, z, c=colors, cmap='viridis', alpha=0.6, s=50)
    ax1.set_title('3D散点图')
    ax1.set_xlabel('X轴')
    ax1.set_ylabel('Y轴')
    ax1.set_zlabel('Z轴')
    
    # 2. 3D表面图
    ax2 = fig.add_subplot(2, 3, 2, projection='3d')
    
    x = np.linspace(-5, 5, 50)
    y = np.linspace(-5, 5, 50)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(np.sqrt(X**2 + Y**2))
    
    surf = ax2.plot_surface(X, Y, Z, cmap='coolwarm', alpha=0.8)
    ax2.set_title('3D表面图')
    ax2.set_xlabel('X轴')
    ax2.set_ylabel('Y轴')
    ax2.set_zlabel('Z轴')
    
    # 3. 3D线框图
    ax3 = fig.add_subplot(2, 3, 3, projection='3d')
    
    wireframe = ax3.plot_wireframe(X, Y, Z, alpha=0.6)
    ax3.set_title('3D线框图')
    ax3.set_xlabel('X轴')
    ax3.set_ylabel('Y轴')
    ax3.set_zlabel('Z轴')
    
    # 4. 3D等高线图
    ax4 = fig.add_subplot(2, 3, 4, projection='3d')
    
    contours = ax4.contour(X, Y, Z, levels=15, cmap='viridis')
    ax4.set_title('3D等高线图')
    ax4.set_xlabel('X轴')
    ax4.set_ylabel('Y轴')
    ax4.set_zlabel('Z轴')
    
    # 5. 3D柱状图
    ax5 = fig.add_subplot(2, 3, 5, projection='3d')
    
    # 创建3D柱状图数据
    x_bar = np.arange(5)
    y_bar = np.arange(4)
    x_bar, y_bar = np.meshgrid(x_bar, y_bar)
    x_bar = x_bar.flatten()
    y_bar = y_bar.flatten()
    z_bar = np.zeros_like(x_bar)
    
    dx = dy = 0.8
    dz = np.random.rand(20) * 10
    
    ax5.bar3d(x_bar, y_bar, z_bar, dx, dy, dz, color='skyblue', alpha=0.8)
    ax5.set_title('3D柱状图')
    ax5.set_xlabel('X轴')
    ax5.set_ylabel('Y轴')
    ax5.set_zlabel('高度')
    
    # 6. 决策边界3D可视化
    ax6 = fig.add_subplot(2, 3, 6, projection='3d')
    
    # 生成分类数据
    np.random.seed(42)
    n_samples = 200
    X_3d = np.random.randn(n_samples, 2)
    y_3d = (X_3d[:, 0]**2 + X_3d[:, 1]**2 > 1).astype(int)
    
    # 绘制数据点
    colors = ['red', 'blue']
    for i in range(2):
        mask = y_3d == i
        ax6.scatter(X_3d[mask, 0], X_3d[mask, 1], 
                   np.zeros(mask.sum()), 
                   c=colors[i], alpha=0.6, s=50, label=f'类别{i}')
    
    # 绘制决策边界
    xx, yy = np.meshgrid(np.linspace(-3, 3, 30), np.linspace(-3, 3, 30))
    zz = xx**2 + yy**2 - 1
    
    ax6.plot_surface(xx, yy, zz, alpha=0.3, color='green')
    ax6.set_title('3D决策边界')
    ax6.set_xlabel('特征1')
    ax6.set_ylabel('特征2')
    ax6.set_zlabel('决策函数值')
    ax6.legend()
    
    plt.tight_layout()
    plt.savefig('3d_visualizations.png', dpi=300, bbox_inches='tight')
    print("✅ 3D可视化已保存为 3d_visualizations.png")
    plt.show()
    plt.close()

# 运行3D可视化
create_3d_visualizations()

# 6. 动画和交互可视化
print("\n6. 动画和交互可视化")
print("-" * 50)

def create_animated_visualizations():
    """创建动画可视化"""
    
    print("创建动画示例...")
    
    # 1. 梯度下降动画
    def gradient_descent_animation():
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # 定义目标函数 (简单的二次函数)
        def objective_function(x, y):
            return (x - 2)**2 + (y - 1)**2
        
        # 创建网格
        x = np.linspace(-1, 5, 100)
        y = np.linspace(-2, 4, 100)
        X, Y = np.meshgrid(x, y)
        Z = objective_function(X, Y)
        
        # 绘制等高线
        contours = ax.contour(X, Y, Z, levels=20, alpha=0.6)
        ax.clabel(contours, inline=True, fontsize=8)
        
        # 梯度下降路径
        def gradient(x, y):
            return np.array([2*(x-2), 2*(y-1)])
        
        # 初始点
        x_start, y_start = 0, 3
        learning_rate = 0.1
        path_x, path_y = [x_start], [y_start]
        
        # 模拟梯度下降
        x_current, y_current = x_start, y_start
        for i in range(50):
            grad = gradient(x_current, y_current)
            x_current -= learning_rate * grad[0]
            y_current -= learning_rate * grad[1]
            path_x.append(x_current)
            path_y.append(y_current)
        
        # 绘制路径
        ax.plot(path_x, path_y, 'ro-', linewidth=2, markersize=6, alpha=0.7, label='梯度下降路径')
        ax.plot(path_x[0], path_y[0], 'go', markersize=10, label='起始点')
        ax.plot(path_x[-1], path_y[-1], 'bo', markersize=10, label='终点')
        ax.plot(2, 1, 'r*', markersize=15, label='全局最优点')
        
        ax.set_title('梯度下降优化过程')
        ax.set_xlabel('参数1')
        ax.set_ylabel('参数2')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.savefig('gradient_descent_path.png', dpi=300, bbox_inches='tight')
        plt.show()
        plt.close()
        
        print("✅ 梯度下降路径已保存为 gradient_descent_path.png")
    
    gradient_descent_animation()
    
    # 2. 聚类过程可视化
    def clustering_process_visualization():
        """可视化K-means聚类过程"""
        
        # 生成数据
        np.random.seed(42)
        from sklearn.datasets import make_blobs
        X, _ = make_blobs(n_samples=300, centers=3, cluster_std=1.5, random_state=42)
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('K-means聚类过程可视化', fontsize=16, fontweight='bold')
        
        # 初始化聚类中心
        np.random.seed(0)
        centers = np.random.randn(3, 2) * 2
        
        iterations = [0, 1, 3, 5, 10, 20]
        
        for idx, n_iter in enumerate(iterations):
            ax = axes[idx // 3, idx % 3]
            
            # 运行K-means指定次数
            kmeans = KMeans(n_clusters=3, init=centers, max_iter=n_iter, random_state=42)
            if n_iter > 0:
                kmeans.fit(X)
                labels = kmeans.labels_
                final_centers = kmeans.cluster_centers_
            else:
                labels = np.zeros(len(X))
                final_centers = centers
            
            # 绘制数据点
            scatter = ax.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', alpha=0.6, s=50)
            
            # 绘制聚类中心
            ax.scatter(final_centers[:, 0], final_centers[:, 1], 
                      c='red', marker='x', s=200, linewidths=3, label='聚类中心')
            
            ax.set_title(f'迭代 {n_iter}')
            ax.set_xlabel('特征1')
            ax.set_ylabel('特征2')
            ax.grid(True, alpha=0.3)
            
            if idx == 0:
                ax.legend()
        
        plt.tight_layout()
        plt.savefig('kmeans_clustering_process.png', dpi=300, bbox_inches='tight')
        plt.show()
        plt.close()
        
        print("✅ K-means聚类过程已保存为 kmeans_clustering_process.png")
    
    clustering_process_visualization()

# 运行动画可视化
create_animated_visualizations()

# 7. 高级可视化技巧
print("\n7. 高级可视化技巧")
print("-" * 50)

def advanced_visualization_techniques():
    """高级可视化技巧"""
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('高级可视化技巧示例', fontsize=16, fontweight='bold')
    
    # 1. 小提琴图 - 显示分布
    np.random.seed(42)
    data1 = np.random.normal(0, 1, 1000)
    data2 = np.random.gamma(2, 1, 1000)
    data3 = np.random.exponential(1, 1000)
    
    violin_data = [data1, data2, data3]
    violin_labels = ['正态分布', 'Gamma分布', '指数分布']
    
    violins = axes[0, 0].violinplot(violin_data, positions=[1, 2, 3], 
                                   showmeans=True, showmedians=True)
    axes[0, 0].set_title('小提琴图 - 分布比较')
    axes[0, 0].set_xlabel('分布类型')
    axes[0, 0].set_ylabel('数值')
    axes[0, 0].set_xticks([1, 2, 3])
    axes[0, 0].set_xticklabels(violin_labels)
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 热力图
    # 生成相关性矩阵
    features = ['特征1', '特征2', '特征3', '特征4', '特征5']
    correlation_matrix = np.random.rand(5, 5)
    correlation_matrix = (correlation_matrix + correlation_matrix.T) / 2  # 对称化
    np.fill_diagonal(correlation_matrix, 1)  # 对角线为1
    
    im = axes[0, 1].imshow(correlation_matrix, cmap='coolwarm', vmin=-1, vmax=1)
    axes[0, 1].set_title('特征相关性热力图')
    axes[0, 1].set_xticks(range(len(features)))
    axes[0, 1].set_yticks(range(len(features)))
    axes[0, 1].set_xticklabels(features)
    axes[0, 1].set_yticklabels(features)
    
    # 添加相关系数标签
    for i in range(len(features)):
        for j in range(len(features)):
            text = axes[0, 1].text(j, i, f'{correlation_matrix[i, j]:.2f}',
                                  ha="center", va="center", color="black" if abs(correlation_matrix[i, j]) < 0.5 else "white")
    
    plt.colorbar(im, ax=axes[0, 1])
    
    # 3. 雷达图
    from math import pi
    
    categories = ['速度', '准确性', '内存使用', '可解释性', '训练时间']
    models_radar = {
        '线性回归': [3, 4, 5, 5, 5],
        '随机森林': [4, 5, 3, 3, 3],
        '神经网络': [5, 5, 2, 1, 1]
    }
    
    # 计算角度
    N = len(categories)
    angles = [n / float(N) * 2 * pi for n in range(N)]
    angles += angles[:1]
    
    ax = plt.subplot(2, 3, 3, projection='polar')
    
    colors = ['blue', 'red', 'green']
    for i, (model, values) in enumerate(models_radar.items()):
        values += values[:1]  # 闭合图形
        ax.plot(angles, values, 'o-', linewidth=2, label=model, color=colors[i])
        ax.fill(angles, values, alpha=0.25, color=colors[i])
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories)
    ax.set_ylim(0, 6)
    ax.set_title('模型性能雷达图')
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
    
    # 4. 箱线图组合
    np.random.seed(42)
    box_data = []
    for i in range(5):
        data = np.random.normal(i*2, 1, 100)
        box_data.append(data)
    
    bp = axes[1, 0].boxplot(box_data, patch_artist=True, labels=['组1', '组2', '组3', '组4', '组5'])
    
    # 自定义箱线图颜色
    colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow', 'lightpink']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    
    axes[1, 0].set_title('多组数据箱线图')
    axes[1, 0].set_xlabel('组别')
    axes[1, 0].set_ylabel('数值')
    axes[1, 0].grid(True, alpha=0.3)
    
    # 5. 误差条图
    x = np.arange(5)
    y = [20, 35, 30, 35, 27]
    errors = [2, 3, 4, 1, 2]
    
    bars = axes[1, 1].bar(x, y, yerr=errors, capsize=5, 
                         color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'],
                         alpha=0.8)
    axes[1, 1].set_title('带误差条的柱状图')
    axes[1, 1].set_xlabel('类别')
    axes[1, 1].set_ylabel('数值')
    axes[1, 1].set_xticks(x)
    axes[1, 1].set_xticklabels(['A', 'B', 'C', 'D', 'E'])
    axes[1, 1].grid(True, alpha=0.3)
    
    # 添加数值标签
    for i, (bar, val, err) in enumerate(zip(bars, y, errors)):
        height = bar.get_height()
        axes[1, 1].text(bar.get_x() + bar.get_width()/2., height + err + 0.5,
                       f'{val}±{err}', ha='center', va='bottom')
    
    # 6. 双Y轴图
    x = np.linspace(0, 10, 100)
    y1 = np.sin(x)
    y2 = np.exp(x/5)
    
    ax1 = axes[1, 2]
    ax2 = ax1.twinx()
    
    line1 = ax1.plot(x, y1, 'b-', label='sin(x)', linewidth=2)
    line2 = ax2.plot(x, y2, 'r-', label='exp(x/5)', linewidth=2)
    
    ax1.set_xlabel('X轴')
    ax1.set_ylabel('sin(x)', color='b')
    ax2.set_ylabel('exp(x/5)', color='r')
    ax1.set_title('双Y轴图')
    
    # 合并图例
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc='upper left')
    
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('advanced_visualization_techniques.png', dpi=300, bbox_inches='tight')
    print("✅ 高级可视化技巧已保存为 advanced_visualization_techniques.png")
    plt.show()
    plt.close()

# 运行高级可视化技巧
advanced_visualization_techniques()

# 8. 清理临时文件
print("\n8. 清理临时文件")
print("-" * 50)

import os
temp_files = [
    'basic_plotting_examples.png',
    'ai_datasets_visualization.png', 
    'model_performance_visualization.png',
    'deep_learning_visualization.png',
    '3d_visualizations.png',
    'gradient_descent_path.png',
    'kmeans_clustering_process.png',
    'advanced_visualization_techniques.png'
]

print("清理生成的图片文件...")
for file in temp_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  已删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

# 9. Matplotlib最佳实践总结
print("\n9. Matplotlib最佳实践总结")
print("-" * 50)

best_practices = [
    "🎨 选择合适的图表类型表达数据关系",
    "🌈 使用颜色映射和色彩搭配提高可读性", 
    "📏 合理设置图表尺寸和字体大小",
    "📊 添加标题、标签和图例增强理解",
    "🔍 使用网格线和参考线辅助阅读",
    "📈 多子图布局展示复杂数据关系",
    "🎯 交互式可视化提升用户体验",
    "💾 保存高质量图片用于论文和报告",
    "🎭 动画展示数据变化过程",
    "🔬 3D可视化展示高维数据结构"
]

application_areas = [
    "📊 数据探索性分析（EDA）",
    "🤖 机器学习模型可视化",
    "📈 训练过程监控和调试",
    "🎯 模型性能评估展示",
    "🧠 神经网络架构可视化", 
    "📉 损失函数和优化过程",
    "🌐 高维数据降维可视化",
    "🎪 科学论文和技术报告",
    "📱 交互式数据仪表板",
    "🎬 教学演示和概念解释"
]

print("Matplotlib可视化最佳实践:")
for practice in best_practices:
    print(f"  {practice}")

print(f"\n在AI和数据科学中的应用领域:")
for area in application_areas:
    print(f"  {area}")

print("\n" + "="*70)
print("Matplotlib数据可视化教程完成！")
print("="*70)

print("\n🎯 关键要点:")
print("  - Matplotlib是Python最重要的可视化库")
print("  - 掌握基础绘图是数据科学的必备技能")
print("  - 可视化是理解数据和模型的重要手段")
print("  - 选择合适的图表类型至关重要")
print("  - 3D和动画可视化适用于复杂数据展示")
print("  - 良好的可视化设计提升沟通效果")
print("  - 在AI项目中可视化贯穿始终")
