#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python机器学习入门 - Scikit-learn基础

本文件介绍使用Scikit-learn进行机器学习的基础知识，包括：
数据加载、模型训练、预测、评估等核心概念和实际应用
"""

# 检查并安装必要的库
try:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn import datasets, model_selection, metrics
    from sklearn.linear_model import LinearRegression, LogisticRegression
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.svm import SVC
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler, LabelEncoder
    from sklearn.model_selection import train_test_split, cross_val_score
    import seaborn as sns
    
    print("✅ 所有必要的库已导入成功")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install numpy pandas matplotlib scikit-learn seaborn")
    exit(1)

print("="*60)
print("Python机器学习入门 - Scikit-learn基础")
print("="*60)

# 设置中文字体（如果需要）
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 1. 数据集加载和探索
print("\n1. 数据集加载和探索")
print("-" * 40)

# 加载经典的鸢尾花数据集
iris = datasets.load_iris()
print("鸢尾花数据集信息:")
print(f"特征数量: {iris.data.shape[1]}")
print(f"样本数量: {iris.data.shape[0]}")
print(f"目标类别: {list(iris.target_names)}")
print(f"特征名称: {list(iris.feature_names)}")

# 转换为DataFrame方便操作
iris_df = pd.DataFrame(iris.data, columns=iris.feature_names)
iris_df['target'] = iris.target
iris_df['species'] = iris_df['target'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})

print(f"\n数据集前5行:")
print(iris_df.head())

print(f"\n数据集基本统计信息:")
print(iris_df.describe())

# 2. 数据可视化
print("\n2. 数据可视化")
print("-" * 40)

# 创建图形
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
fig.suptitle('鸢尾花数据集可视化', fontsize=16)

# 散点图：花瓣长度 vs 花瓣宽度
axes[0, 0].scatter(iris_df['petal length (cm)'], iris_df['petal width (cm)'], 
                   c=iris_df['target'], cmap='viridis', alpha=0.7)
axes[0, 0].set_xlabel('花瓣长度 (cm)')
axes[0, 0].set_ylabel('花瓣宽度 (cm)')
axes[0, 0].set_title('花瓣长度 vs 宽度')

# 散点图：花萼长度 vs 花萼宽度
axes[0, 1].scatter(iris_df['sepal length (cm)'], iris_df['sepal width (cm)'], 
                   c=iris_df['target'], cmap='viridis', alpha=0.7)
axes[0, 1].set_xlabel('花萼长度 (cm)')
axes[0, 1].set_ylabel('花萼宽度 (cm)')
axes[0, 1].set_title('花萼长度 vs 宽度')

# 箱线图：花瓣长度分布
species_data = [iris_df[iris_df['species'] == species]['petal length (cm)'].values 
                for species in ['setosa', 'versicolor', 'virginica']]
axes[1, 0].boxplot(species_data, labels=['setosa', 'versicolor', 'virginica'])
axes[1, 0].set_ylabel('花瓣长度 (cm)')
axes[1, 0].set_title('不同品种的花瓣长度分布')

# 相关性热力图
correlation_matrix = iris_df.iloc[:, :-2].corr()
im = axes[1, 1].imshow(correlation_matrix, cmap='coolwarm', aspect='auto')
axes[1, 1].set_xticks(range(len(correlation_matrix.columns)))
axes[1, 1].set_yticks(range(len(correlation_matrix.columns)))
axes[1, 1].set_xticklabels(correlation_matrix.columns, rotation=45)
axes[1, 1].set_yticklabels(correlation_matrix.columns)
axes[1, 1].set_title('特征相关性矩阵')

plt.tight_layout()
plt.savefig('iris_visualization.png', dpi=300, bbox_inches='tight')
print("✅ 可视化图表已保存为 iris_visualization.png")

# 3. 数据预处理
print("\n3. 数据预处理")
print("-" * 40)

# 分离特征和目标变量
X = iris.data
y = iris.target

print(f"特征矩阵形状: {X.shape}")
print(f"目标向量形状: {y.shape}")

# 数据标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print(f"标准化前特征均值: {X.mean(axis=0)}")
print(f"标准化后特征均值: {X_scaled.mean(axis=0)}")
print(f"标准化前特征标准差: {X.std(axis=0)}")
print(f"标准化后特征标准差: {X_scaled.std(axis=0)}")

# 4. 分类任务 - 监督学习
print("\n4. 分类任务 - 监督学习")
print("-" * 40)

# 数据分割
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.3, random_state=42, stratify=y
)

print(f"训练集大小: {X_train.shape[0]}")
print(f"测试集大小: {X_test.shape[0]}")

# 定义多个分类器
classifiers = {
    "逻辑回归": LogisticRegression(random_state=42),
    "决策树": DecisionTreeClassifier(random_state=42),
    "随机森林": RandomForestClassifier(n_estimators=100, random_state=42),
    "支持向量机": SVC(random_state=42)
}

# 训练和评估所有分类器
results = {}

for name, classifier in classifiers.items():
    print(f"\n训练 {name}...")
    
    # 训练模型
    classifier.fit(X_train, y_train)
    
    # 预测
    y_pred = classifier.predict(X_test)
    
    # 评估指标
    accuracy = metrics.accuracy_score(y_test, y_pred)
    precision = metrics.precision_score(y_test, y_pred, average='weighted')
    recall = metrics.recall_score(y_test, y_pred, average='weighted')
    f1 = metrics.f1_score(y_test, y_pred, average='weighted')
    
    results[name] = {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1
    }
    
    print(f"  准确率: {accuracy:.4f}")
    print(f"  精确率: {precision:.4f}")
    print(f"  召回率: {recall:.4f}")
    print(f"  F1分数: {f1:.4f}")
    
    # 混淆矩阵
    cm = metrics.confusion_matrix(y_test, y_pred)
    print(f"  混淆矩阵:\n{cm}")

# 5. 交叉验证
print("\n5. 交叉验证")
print("-" * 40)

for name, classifier in classifiers.items():
    # 5折交叉验证
    cv_scores = cross_val_score(classifier, X_scaled, y, cv=5, scoring='accuracy')
    
    print(f"{name}:")
    print(f"  交叉验证得分: {cv_scores}")
    print(f"  平均准确率: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")

# 6. 特征重要性分析
print("\n6. 特征重要性分析")
print("-" * 40)

# 使用随机森林分析特征重要性
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

feature_importance = pd.DataFrame({
    'feature': iris.feature_names,
    'importance': rf.feature_importances_
}).sort_values('importance', ascending=False)

print("特征重要性排序:")
for _, row in feature_importance.iterrows():
    print(f"  {row['feature']}: {row['importance']:.4f}")

# 7. 回归任务示例
print("\n7. 回归任务示例")
print("-" * 40)

# 生成回归数据
from sklearn.datasets import make_regression

X_reg, y_reg = make_regression(n_samples=100, n_features=1, noise=10, random_state=42)

# 分割数据
X_reg_train, X_reg_test, y_reg_train, y_reg_test = train_test_split(
    X_reg, y_reg, test_size=0.3, random_state=42
)

# 线性回归
lr = LinearRegression()
lr.fit(X_reg_train, y_reg_train)

# 预测
y_reg_pred = lr.predict(X_reg_test)

# 评估回归模型
mse = metrics.mean_squared_error(y_reg_test, y_reg_pred)
rmse = np.sqrt(mse)
mae = metrics.mean_absolute_error(y_reg_test, y_reg_pred)
r2 = metrics.r2_score(y_reg_test, y_reg_pred)

print(f"线性回归结果:")
print(f"  均方误差 (MSE): {mse:.4f}")
print(f"  均方根误差 (RMSE): {rmse:.4f}")
print(f"  平均绝对误差 (MAE): {mae:.4f}")
print(f"  R² 决定系数: {r2:.4f}")

# 8. 无监督学习 - 聚类
print("\n8. 无监督学习 - 聚类")
print("-" * 40)

# K-means聚类
kmeans = KMeans(n_clusters=3, random_state=42)
cluster_labels = kmeans.fit_predict(X_scaled)

# 评估聚类效果
silhouette = metrics.silhouette_score(X_scaled, cluster_labels)
ari = metrics.adjusted_rand_score(y, cluster_labels)

print(f"K-means聚类结果:")
print(f"  轮廓系数: {silhouette:.4f}")
print(f"  调整兰德指数: {ari:.4f}")

# 聚类结果可视化
plt.figure(figsize=(12, 5))

# 真实标签
plt.subplot(1, 2, 1)
plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=y, cmap='viridis', alpha=0.7)
plt.title('真实标签')
plt.xlabel('第一个特征 (标准化)')
plt.ylabel('第二个特征 (标准化)')

# 聚类结果
plt.subplot(1, 2, 2)
plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=cluster_labels, cmap='viridis', alpha=0.7)
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], 
           c='red', marker='x', s=200, linewidths=3, label='聚类中心')
plt.title('K-means聚类结果')
plt.xlabel('第一个特征 (标准化)')
plt.ylabel('第二个特征 (标准化)')
plt.legend()

plt.tight_layout()
plt.savefig('clustering_results.png', dpi=300, bbox_inches='tight')
print("✅ 聚类结果图已保存为 clustering_results.png")

# 9. 模型保存和加载
print("\n9. 模型保存和加载")
print("-" * 40)

import joblib

# 保存最佳模型
best_model = classifiers["随机森林"]
joblib.dump(best_model, 'best_iris_model.pkl')
print("✅ 模型已保存为 best_iris_model.pkl")

# 加载模型
loaded_model = joblib.load('best_iris_model.pkl')

# 验证加载的模型
test_prediction = loaded_model.predict(X_test[:5])
print(f"加载模型的测试预测: {test_prediction}")
print(f"真实标签: {y_test[:5]}")

# 10. 实际应用示例
print("\n10. 实际应用示例 - 新样本预测")
print("-" * 40)

# 创建新的样本数据
new_samples = np.array([
    [5.1, 3.5, 1.4, 0.2],  # 类似 setosa
    [6.2, 2.8, 4.8, 1.8],  # 类似 versicolor
    [7.2, 3.0, 5.8, 2.2]   # 类似 virginica
])

# 标准化新样本
new_samples_scaled = scaler.transform(new_samples)

# 预测
predictions = loaded_model.predict(new_samples_scaled)
probabilities = loaded_model.predict_proba(new_samples_scaled)

print("新样本预测结果:")
for i, (sample, pred, prob) in enumerate(zip(new_samples, predictions, probabilities)):
    predicted_species = iris.target_names[pred]
    confidence = prob.max()
    
    print(f"  样本 {i+1}: {sample}")
    print(f"    预测类别: {predicted_species}")
    print(f"    置信度: {confidence:.4f}")
    print(f"    各类别概率: {dict(zip(iris.target_names, prob))}")
    print()

# 11. 模型性能对比总结
print("\n11. 模型性能对比总结")
print("-" * 40)

results_df = pd.DataFrame(results).T
print("所有模型性能对比:")
print(results_df.round(4))

# 找出最佳模型
best_model_name = results_df['accuracy'].idxmax()
print(f"\n🏆 最佳模型: {best_model_name}")
print(f"   准确率: {results_df.loc[best_model_name, 'accuracy']:.4f}")

# 12. 学习建议和最佳实践
print("\n12. 学习建议和最佳实践")
print("-" * 40)

tips = [
    "🎯 数据质量比算法选择更重要",
    "📊 始终进行数据探索和可视化",
    "🔄 使用交叉验证避免过拟合",
    "⚖️ 注意数据平衡性问题",
    "📈 选择合适的评估指标",
    "🛠️ 特征工程往往比复杂模型更有效",
    "💾 保存训练好的模型便于部署",
    "🔍 理解模型的可解释性",
    "🚀 从简单模型开始，逐步复杂化",
    "📚 持续学习新的算法和技术"
]

print("机器学习最佳实践:")
for tip in tips:
    print(f"  {tip}")

# 13. 下一步学习方向
print("\n13. 下一步学习方向")
print("-" * 40)

next_steps = {
    "深度学习": ["TensorFlow", "PyTorch", "神经网络", "CNN", "RNN"],
    "高级算法": ["XGBoost", "LightGBM", "CatBoost", "集成方法"],
    "专业领域": ["NLP", "计算机视觉", "推荐系统", "时间序列"],
    "部署工具": ["Flask", "FastAPI", "Docker", "云平台"],
    "大数据": ["Spark", "Dask", "分布式机器学习"]
}

print("推荐学习路径:")
for area, technologies in next_steps.items():
    print(f"  {area}: {', '.join(technologies)}")

# 清理临时文件
import os
temp_files = ['iris_visualization.png', 'clustering_results.png', 'best_iris_model.pkl']
print(f"\n🧹 清理临时文件...")
for file in temp_files:
    if os.path.exists(file):
        os.remove(file)
        print(f"  已删除: {file}")

print("\n" + "="*60)
print("Scikit-learn基础教程完成！")
print("="*60)
print("🎉 恭喜！你已经掌握了机器学习的基础知识")
print("💡 继续探索更多AI应用，成为数据科学专家！")
