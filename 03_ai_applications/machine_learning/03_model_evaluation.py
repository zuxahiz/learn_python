#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
机器学习模型评估与验证

本文件详细介绍机器学习模型的评估方法和验证技术，包括：
评估指标、交叉验证、模型选择、超参数调优、模型诊断等
"""

# 检查必要库的安装
try:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.model_selection import (
        train_test_split, cross_val_score, GridSearchCV, 
        RandomizedSearchCV, validation_curve, learning_curve,
        StratifiedKFold, KFold
    )
    from sklearn.metrics import (
        accuracy_score, precision_score, recall_score, f1_score,
        confusion_matrix, classification_report, roc_curve, auc,
        precision_recall_curve, mean_squared_error, mean_absolute_error,
        r2_score, silhouette_score
    )
    from sklearn.datasets import make_classification, make_regression, load_iris, load_wine
    from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
    from sklearn.linear_model import LogisticRegression, LinearRegression
    from sklearn.svm import SVC, SVR
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.naive_bayes import GaussianNB
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import Pipeline
    import warnings
    warnings.filterwarnings('ignore')
    
    print("✅ 所有必要库导入成功")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install scikit-learn pandas matplotlib seaborn")
    exit(1)

print("="*70)
print("机器学习模型评估与验证教程")
print("="*70)

# 设置随机种子
np.random.seed(42)

# 1. 分类问题评估指标
print("\n1. 分类问题评估指标")
print("-" * 50)

def classification_metrics_demo():
    """分类评估指标演示"""
    
    # 生成示例数据
    X, y = make_classification(n_samples=1000, n_features=20, n_informative=10,
                              n_redundant=10, n_classes=3, random_state=42)
    
    # 分割数据
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, 
                                                        random_state=42, stratify=y)
    
    # 训练多个模型
    models = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
        'SVM': SVC(probability=True, random_state=42),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Naive Bayes': GaussianNB(),
        'KNN': KNeighborsClassifier(n_neighbors=5)
    }
    
    # 训练模型并收集预测结果
    results = {}
    predictions = {}
    probabilities = {}
    
    for name, model in models.items():
        print(f"训练 {name}...")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        if hasattr(model, "predict_proba"):
            y_prob = model.predict_proba(X_test)
        else:
            y_prob = None
        
        predictions[name] = y_pred
        probabilities[name] = y_prob
        
        # 计算评估指标
        results[name] = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted'),
            'recall': recall_score(y_test, y_pred, average='weighted'),
            'f1': f1_score(y_test, y_pred, average='weighted')
        }
    
    # 创建结果表格
    results_df = pd.DataFrame(results).T
    print("\n模型性能对比:")
    print(results_df.round(4))
    
    # 可视化结果
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('分类模型评估指标对比', fontsize=16, fontweight='bold')
    
    # 1. 整体性能对比
    metrics = ['accuracy', 'precision', 'recall', 'f1']
    x = np.arange(len(list(models.keys())))
    width = 0.2
    
    for i, metric in enumerate(metrics):
        values = [results[model][metric] for model in models.keys()]
        axes[0, 0].bar(x + i*width, values, width, label=metric.capitalize(), alpha=0.8)
    
    axes[0, 0].set_xlabel('模型')
    axes[0, 0].set_ylabel('分数')
    axes[0, 0].set_title('各项指标对比')
    axes[0, 0].set_xticks(x + width * 1.5)
    axes[0, 0].set_xticklabels(list(models.keys()), rotation=45, ha='right')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 混淆矩阵（以最佳模型为例）
    best_model = max(results.keys(), key=lambda k: results[k]['f1'])
    cm = confusion_matrix(y_test, predictions[best_model])
    
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[0, 1])
    axes[0, 1].set_title(f'{best_model} - 混淆矩阵')
    axes[0, 1].set_xlabel('预测标签')
    axes[0, 1].set_ylabel('真实标签')
    
    # 3. ROC曲线（二分类化处理）
    # 使用一对多的方式绘制ROC曲线
    from sklearn.preprocessing import label_binarize
    from sklearn.multiclass import OneVsRestClassifier
    
    # 二值化标签
    y_test_bin = label_binarize(y_test, classes=[0, 1, 2])
    n_classes = y_test_bin.shape[1]
    
    # 使用Random Forest绘制ROC曲线
    rf_model = OneVsRestClassifier(RandomForestClassifier(n_estimators=100, random_state=42))
    rf_model.fit(X_train, y_train)
    y_score = rf_model.predict_proba(X_test)
    
    colors = ['blue', 'red', 'green']
    for i in range(n_classes):
        fpr, tpr, _ = roc_curve(y_test_bin[:, i], y_score[:, i])
        roc_auc = auc(fpr, tpr)
        axes[0, 2].plot(fpr, tpr, color=colors[i], lw=2,
                       label=f'类别 {i} (AUC = {roc_auc:.2f})')
    
    axes[0, 2].plot([0, 1], [0, 1], 'k--', lw=2)
    axes[0, 2].set_xlim([0.0, 1.0])
    axes[0, 2].set_ylim([0.0, 1.05])
    axes[0, 2].set_xlabel('假正率')
    axes[0, 2].set_ylabel('真正率')
    axes[0, 2].set_title('多类别ROC曲线')
    axes[0, 2].legend(loc="lower right")
    axes[0, 2].grid(True, alpha=0.3)
    
    # 4. 精确率-召回率曲线
    for i in range(n_classes):
        precision, recall, _ = precision_recall_curve(y_test_bin[:, i], y_score[:, i])
        axes[1, 0].plot(recall, precision, color=colors[i], lw=2,
                       label=f'类别 {i}')
    
    axes[1, 0].set_xlabel('召回率')
    axes[1, 0].set_ylabel('精确率')
    axes[1, 0].set_title('精确率-召回率曲线')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 5. 特征重要性（Random Forest）
    feature_importance = models['Random Forest'].feature_importances_
    feature_indices = np.argsort(feature_importance)[::-1][:10]
    
    axes[1, 1].bar(range(10), feature_importance[feature_indices])
    axes[1, 1].set_title('特征重要性 (Random Forest)')
    axes[1, 1].set_xlabel('特征索引')
    axes[1, 1].set_ylabel('重要性')
    axes[1, 1].set_xticks(range(10))
    axes[1, 1].set_xticklabels([f'特征{i}' for i in feature_indices], rotation=45)
    
    # 6. 模型复杂度对比
    model_complexity = {
        'Random Forest': 4,
        'Logistic Regression': 2,
        'SVM': 4,
        'Decision Tree': 3,
        'Naive Bayes': 1,
        'KNN': 2
    }
    
    x_models = list(models.keys())
    y_accuracy = [results[model]['accuracy'] for model in x_models]
    sizes = [model_complexity[model] * 100 for model in x_models]
    
    scatter = axes[1, 2].scatter(range(len(x_models)), y_accuracy, s=sizes, alpha=0.6, c=range(len(x_models)), cmap='viridis')
    axes[1, 2].set_xlabel('模型')
    axes[1, 2].set_ylabel('准确率')
    axes[1, 2].set_title('准确率 vs 模型复杂度')
    axes[1, 2].set_xticks(range(len(x_models)))
    axes[1, 2].set_xticklabels(x_models, rotation=45, ha='right')
    axes[1, 2].grid(True, alpha=0.3)
    
    # 添加图例说明
    for i, model in enumerate(x_models):
        axes[1, 2].annotate(f'复杂度: {model_complexity[model]}', 
                           (i, y_accuracy[i]), xytext=(5, 5), 
                           textcoords='offset points', fontsize=8)
    
    plt.tight_layout()
    plt.savefig('classification_metrics_comparison.png', dpi=300, bbox_inches='tight')
    print("✅ 分类指标对比已保存为 classification_metrics_comparison.png")
    plt.show()
    plt.close()
    
    return results_df

# 运行分类指标演示
classification_results = classification_metrics_demo()

# 2. 回归问题评估指标
print("\n2. 回归问题评估指标")
print("-" * 50)

def regression_metrics_demo():
    """回归评估指标演示"""
    
    # 生成示例数据
    X, y = make_regression(n_samples=1000, n_features=10, n_informative=5,
                          noise=0.1, random_state=42)
    
    # 分割数据
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # 训练多个回归模型
    from sklearn.ensemble import GradientBoostingRegressor
    from sklearn.neighbors import KNeighborsRegressor
    from sklearn.linear_model import Ridge, Lasso
    
    models = {
        'Linear Regression': LinearRegression(),
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
        'Gradient Boosting': GradientBoostingRegressor(random_state=42),
        'Ridge Regression': Ridge(alpha=1.0),
        'Lasso Regression': Lasso(alpha=1.0),
        'KNN': KNeighborsRegressor(n_neighbors=5),
        'SVR': SVR(kernel='rbf')
    }
    
    # 训练模型并收集结果
    results = {}
    predictions = {}
    
    for name, model in models.items():
        print(f"训练 {name}...")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        predictions[name] = y_pred
        
        # 计算回归评估指标
        results[name] = {
            'MSE': mean_squared_error(y_test, y_pred),
            'RMSE': np.sqrt(mean_squared_error(y_test, y_pred)),
            'MAE': mean_absolute_error(y_test, y_pred),
            'R²': r2_score(y_test, y_pred),
            'MAPE': np.mean(np.abs((y_test - y_pred) / y_test)) * 100
        }
    
    # 创建结果表格
    results_df = pd.DataFrame(results).T
    print("\n回归模型性能对比:")
    print(results_df.round(4))
    
    # 可视化结果
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('回归模型评估指标对比', fontsize=16, fontweight='bold')
    
    # 1. 各项指标对比
    metrics = ['MSE', 'RMSE', 'MAE', 'R²']
    x = np.arange(len(list(models.keys())))
    width = 0.2
    
    # 标准化指标以便比较（除了R²）
    normalized_results = results_df.copy()
    for metric in ['MSE', 'RMSE', 'MAE']:
        normalized_results[metric] = (normalized_results[metric] - normalized_results[metric].min()) / (normalized_results[metric].max() - normalized_results[metric].min())
    
    for i, metric in enumerate(metrics):
        if metric == 'R²':
            values = [results[model][metric] for model in models.keys()]
        else:
            values = [normalized_results.loc[model, metric] for model in models.keys()]
        axes[0, 0].bar(x + i*width, values, width, label=metric, alpha=0.8)
    
    axes[0, 0].set_xlabel('模型')
    axes[0, 0].set_ylabel('标准化分数 (R²为原值)')
    axes[0, 0].set_title('各项指标对比')
    axes[0, 0].set_xticks(x + width * 1.5)
    axes[0, 0].set_xticklabels(list(models.keys()), rotation=45, ha='right')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 预测值 vs 真实值（最佳模型）
    best_model = max(results.keys(), key=lambda k: results[k]['R²'])
    best_predictions = predictions[best_model]
    
    axes[0, 1].scatter(y_test, best_predictions, alpha=0.6)
    axes[0, 1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
    axes[0, 1].set_xlabel('真实值')
    axes[0, 1].set_ylabel('预测值')
    axes[0, 1].set_title(f'{best_model} - 预测vs真实')
    axes[0, 1].grid(True, alpha=0.3)
    
    # 添加R²值
    r2 = results[best_model]['R²']
    axes[0, 1].text(0.05, 0.95, f'R² = {r2:.3f}', transform=axes[0, 1].transAxes,
                   bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    # 3. 残差分析
    residuals = y_test - best_predictions
    axes[0, 2].scatter(best_predictions, residuals, alpha=0.6)
    axes[0, 2].axhline(y=0, color='r', linestyle='--')
    axes[0, 2].set_xlabel('预测值')
    axes[0, 2].set_ylabel('残差')
    axes[0, 2].set_title(f'{best_model} - 残差分析')
    axes[0, 2].grid(True, alpha=0.3)
    
    # 4. 残差分布
    axes[1, 0].hist(residuals, bins=30, alpha=0.7, edgecolor='black')
    axes[1, 0].set_xlabel('残差')
    axes[1, 0].set_ylabel('频数')
    axes[1, 0].set_title('残差分布')
    axes[1, 0].axvline(x=0, color='r', linestyle='--')
    axes[1, 0].grid(True, alpha=0.3)
    
    # 添加正态性统计
    from scipy import stats
    statistic, p_value = stats.normaltest(residuals)
    axes[1, 0].text(0.05, 0.95, f'正态性检验\np-value: {p_value:.4f}', 
                   transform=axes[1, 0].transAxes,
                   bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    # 5. 模型R²对比
    r2_scores = [results[model]['R²'] for model in models.keys()]
    colors = plt.cm.viridis(np.linspace(0, 1, len(models)))
    
    bars = axes[1, 1].bar(range(len(models)), r2_scores, color=colors, alpha=0.8)
    axes[1, 1].set_xlabel('模型')
    axes[1, 1].set_ylabel('R² 分数')
    axes[1, 1].set_title('R² 分数对比')
    axes[1, 1].set_xticks(range(len(models)))
    axes[1, 1].set_xticklabels(list(models.keys()), rotation=45, ha='right')
    axes[1, 1].grid(True, alpha=0.3)
    
    # 添加数值标签
    for bar, score in zip(bars, r2_scores):
        height = bar.get_height()
        axes[1, 1].text(bar.get_x() + bar.get_width()/2., height + 0.01,
                       f'{score:.3f}', ha='center', va='bottom')
    
    # 6. 误差分析
    mae_scores = [results[model]['MAE'] for model in models.keys()]
    rmse_scores = [results[model]['RMSE'] for model in models.keys()]
    
    axes[1, 2].scatter(mae_scores, rmse_scores, s=100, alpha=0.7, c=range(len(models)), cmap='viridis')
    
    for i, model in enumerate(models.keys()):
        axes[1, 2].annotate(model, (mae_scores[i], rmse_scores[i]), 
                           xytext=(5, 5), textcoords='offset points', fontsize=8)
    
    axes[1, 2].set_xlabel('MAE')
    axes[1, 2].set_ylabel('RMSE')
    axes[1, 2].set_title('MAE vs RMSE')
    axes[1, 2].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('regression_metrics_comparison.png', dpi=300, bbox_inches='tight')
    print("✅ 回归指标对比已保存为 regression_metrics_comparison.png")
    plt.show()
    plt.close()
    
    return results_df

# 运行回归指标演示
regression_results = regression_metrics_demo()

# 3. 交叉验证技术
print("\n3. 交叉验证技术")
print("-" * 50)

def cross_validation_demo():
    """交叉验证技术演示"""
    
    # 使用鸢尾花数据集
    iris = load_iris()
    X, y = iris.data, iris.target
    
    # 定义模型
    models = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
        'SVM': SVC(random_state=42),
        'Decision Tree': DecisionTreeClassifier(random_state=42)
    }
    
    # 不同的交叉验证方法
    cv_methods = {
        'K-Fold (k=5)': KFold(n_splits=5, shuffle=True, random_state=42),
        'K-Fold (k=10)': KFold(n_splits=10, shuffle=True, random_state=42),
        'Stratified K-Fold (k=5)': StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
        'Stratified K-Fold (k=10)': StratifiedKFold(n_splits=10, shuffle=True, random_state=42)
    }
    
    # 收集交叉验证结果
    cv_results = {}
    
    for cv_name, cv_method in cv_methods.items():
        cv_results[cv_name] = {}
        print(f"\n使用 {cv_name} 进行交叉验证:")
        
        for model_name, model in models.items():
            scores = cross_val_score(model, X, y, cv=cv_method, scoring='accuracy')
            cv_results[cv_name][model_name] = {
                'mean': scores.mean(),
                'std': scores.std(),
                'scores': scores
            }
            print(f"  {model_name}: {scores.mean():.4f} ± {scores.std():.4f}")
    
    # 可视化交叉验证结果
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('交叉验证结果对比', fontsize=16, fontweight='bold')
    
    # 1. 不同CV方法的平均性能对比
    cv_names = list(cv_methods.keys())
    model_names = list(models.keys())
    
    x = np.arange(len(model_names))
    width = 0.2
    
    for i, cv_name in enumerate(cv_names):
        means = [cv_results[cv_name][model]['mean'] for model in model_names]
        stds = [cv_results[cv_name][model]['std'] for model in model_names]
        
        axes[0, 0].bar(x + i*width, means, width, yerr=stds, 
                      label=cv_name, alpha=0.8, capsize=5)
    
    axes[0, 0].set_xlabel('模型')
    axes[0, 0].set_ylabel('准确率')
    axes[0, 0].set_title('不同交叉验证方法的性能对比')
    axes[0, 0].set_xticks(x + width * 1.5)
    axes[0, 0].set_xticklabels(model_names, rotation=45, ha='right')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 交叉验证分数分布（箱线图）
    cv_method = 'Stratified K-Fold (k=5)'
    all_scores = []
    labels = []
    
    for model_name in model_names:
        scores = cv_results[cv_method][model_name]['scores']
        all_scores.append(scores)
        labels.append(model_name)
    
    bp = axes[0, 1].boxplot(all_scores, labels=labels, patch_artist=True)
    axes[0, 1].set_title(f'{cv_method} - 分数分布')
    axes[0, 1].set_ylabel('准确率')
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].grid(True, alpha=0.3)
    
    # 自定义箱线图颜色
    colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    
    # 3. 学习曲线
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    train_sizes, train_scores, val_scores = learning_curve(
        model, X, y, cv=5, n_jobs=-1, 
        train_sizes=np.linspace(0.1, 1.0, 10),
        random_state=42
    )
    
    train_mean = np.mean(train_scores, axis=1)
    train_std = np.std(train_scores, axis=1)
    val_mean = np.mean(val_scores, axis=1)
    val_std = np.std(val_scores, axis=1)
    
    axes[1, 0].plot(train_sizes, train_mean, 'o-', color='blue', label='训练集')
    axes[1, 0].fill_between(train_sizes, train_mean - train_std, 
                           train_mean + train_std, alpha=0.1, color='blue')
    
    axes[1, 0].plot(train_sizes, val_mean, 'o-', color='red', label='验证集')
    axes[1, 0].fill_between(train_sizes, val_mean - val_std, 
                           val_mean + val_std, alpha=0.1, color='red')
    
    axes[1, 0].set_xlabel('训练样本数')
    axes[1, 0].set_ylabel('准确率')
    axes[1, 0].set_title('学习曲线 (Random Forest)')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. 验证曲线（超参数调优）
    param_range = [1, 5, 10, 20, 50, 100, 200]
    train_scores, val_scores = validation_curve(
        RandomForestClassifier(random_state=42), X, y,
        param_name='n_estimators', param_range=param_range,
        cv=5, scoring='accuracy', n_jobs=-1
    )
    
    train_mean = np.mean(train_scores, axis=1)
    train_std = np.std(train_scores, axis=1)
    val_mean = np.mean(val_scores, axis=1)
    val_std = np.std(val_scores, axis=1)
    
    axes[1, 1].plot(param_range, train_mean, 'o-', color='blue', label='训练集')
    axes[1, 1].fill_between(param_range, train_mean - train_std, 
                           train_mean + train_std, alpha=0.1, color='blue')
    
    axes[1, 1].plot(param_range, val_mean, 'o-', color='red', label='验证集')
    axes[1, 1].fill_between(param_range, val_mean - val_std, 
                           val_mean + val_std, alpha=0.1, color='red')
    
    axes[1, 1].set_xlabel('n_estimators')
    axes[1, 1].set_ylabel('准确率')
    axes[1, 1].set_title('验证曲线 (Random Forest)')
    axes[1, 1].set_xscale('log')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('cross_validation_analysis.png', dpi=300, bbox_inches='tight')
    print("✅ 交叉验证分析已保存为 cross_validation_analysis.png")
    plt.show()
    plt.close()
    
    return cv_results

# 运行交叉验证演示
cv_results = cross_validation_demo()

# 4. 超参数调优
print("\n4. 超参数调优")
print("-" * 50)

def hyperparameter_tuning_demo():
    """超参数调优演示"""
    
    # 使用葡萄酒数据集
    wine = load_wine()
    X, y = wine.data, wine.target
    
    # 标准化特征
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 分割数据
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.3, 
                                                        random_state=42, stratify=y)
    
    print("演示不同的超参数调优方法:")
    
    # 1. 网格搜索 (Grid Search)
    print("\n1. 网格搜索 (Grid Search)")
    rf_param_grid = {
        'n_estimators': [50, 100, 200],
        'max_depth': [3, 5, 7, None],
        'min_samples_split': [2, 5, 10],
        'min_samples_leaf': [1, 2, 4]
    }
    
    rf_grid_search = GridSearchCV(
        RandomForestClassifier(random_state=42),
        rf_param_grid,
        cv=5,
        scoring='accuracy',
        n_jobs=-1,
        verbose=1
    )
    
    print("进行Random Forest网格搜索...")
    rf_grid_search.fit(X_train, y_train)
    
    print(f"最佳参数: {rf_grid_search.best_params_}")
    print(f"最佳交叉验证分数: {rf_grid_search.best_score_:.4f}")
    
    # 2. 随机搜索 (Random Search)
    print("\n2. 随机搜索 (Random Search)")
    from scipy.stats import randint, uniform
    
    rf_param_dist = {
        'n_estimators': randint(50, 500),
        'max_depth': [3, 5, 7, 10, None],
        'min_samples_split': randint(2, 20),
        'min_samples_leaf': randint(1, 10),
        'max_features': ['sqrt', 'log2', None]
    }
    
    rf_random_search = RandomizedSearchCV(
        RandomForestClassifier(random_state=42),
        rf_param_dist,
        n_iter=100,
        cv=5,
        scoring='accuracy',
        n_jobs=-1,
        random_state=42,
        verbose=1
    )
    
    print("进行Random Forest随机搜索...")
    rf_random_search.fit(X_train, y_train)
    
    print(f"最佳参数: {rf_random_search.best_params_}")
    print(f"最佳交叉验证分数: {rf_random_search.best_score_:.4f}")
    
    # 3. 比较不同调优方法的结果
    methods = {
        'Grid Search': rf_grid_search,
        'Random Search': rf_random_search,
        'Default': RandomForestClassifier(random_state=42)
    }
    
    # 在测试集上评估
    test_results = {}
    for name, method in methods.items():
        if name == 'Default':
            method.fit(X_train, y_train)
        
        y_pred = method.predict(X_test)
        test_results[name] = {
            'accuracy': accuracy_score(y_test, y_pred),
            'f1': f1_score(y_test, y_pred, average='weighted')
        }
    
    print("\n测试集性能对比:")
    for name, scores in test_results.items():
        print(f"{name}: 准确率={scores['accuracy']:.4f}, F1={scores['f1']:.4f}")
    
    # 可视化调优结果
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('超参数调优结果分析', fontsize=16, fontweight='bold')
    
    # 1. 网格搜索结果热力图
    grid_results = pd.DataFrame(rf_grid_search.cv_results_)
    
    # 提取部分参数组合进行可视化
    pivot_data = grid_results.pivot_table(
        values='mean_test_score', 
        index='param_max_depth', 
        columns='param_n_estimators',
        aggfunc='mean'
    )
    
    sns.heatmap(pivot_data, annot=True, fmt='.3f', cmap='viridis', ax=axes[0, 0])
    axes[0, 0].set_title('网格搜索结果 (max_depth vs n_estimators)')
    axes[0, 0].set_xlabel('n_estimators')
    axes[0, 0].set_ylabel('max_depth')
    
    # 2. 参数重要性分析
    # 计算每个参数对性能的影响
    param_importance = {}
    for param in rf_param_grid.keys():
        param_scores = []
        for value in rf_param_grid[param]:
            mask = grid_results[f'param_{param}'] == value
            if mask.any():
                param_scores.append(grid_results[mask]['mean_test_score'].mean())
        
        if param_scores:
            param_importance[param] = np.std(param_scores)
    
    params = list(param_importance.keys())
    importance = list(param_importance.values())
    
    bars = axes[0, 1].bar(params, importance, color='skyblue', alpha=0.8)
    axes[0, 1].set_title('参数重要性 (标准差)')
    axes[0, 1].set_ylabel('分数标准差')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # 添加数值标签
    for bar, imp in zip(bars, importance):
        height = bar.get_height()
        axes[0, 1].text(bar.get_x() + bar.get_width()/2., height + 0.001,
                       f'{imp:.3f}', ha='center', va='bottom')
    
    # 3. 调优方法性能对比
    methods_names = list(test_results.keys())
    accuracy_scores = [test_results[method]['accuracy'] for method in methods_names]
    f1_scores = [test_results[method]['f1'] for method in methods_names]
    
    x = np.arange(len(methods_names))
    width = 0.35
    
    bars1 = axes[1, 0].bar(x - width/2, accuracy_scores, width, label='准确率', alpha=0.8)
    bars2 = axes[1, 0].bar(x + width/2, f1_scores, width, label='F1分数', alpha=0.8)
    
    axes[1, 0].set_xlabel('调优方法')
    axes[1, 0].set_ylabel('分数')
    axes[1, 0].set_title('不同调优方法性能对比')
    axes[1, 0].set_xticks(x)
    axes[1, 0].set_xticklabels(methods_names)
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 添加数值标签
    def add_value_labels(bars):
        for bar in bars:
            height = bar.get_height()
            axes[1, 0].text(bar.get_x() + bar.get_width()/2., height + 0.005,
                           f'{height:.3f}', ha='center', va='bottom')
    
    add_value_labels(bars1)
    add_value_labels(bars2)
    
    # 4. 搜索效率对比
    search_times = {
        'Grid Search': len(rf_grid_search.cv_results_['mean_test_score']),
        'Random Search': len(rf_random_search.cv_results_['mean_test_score'])
    }
    
    search_efficiency = {
        'Grid Search': rf_grid_search.best_score_ / search_times['Grid Search'],
        'Random Search': rf_random_search.best_score_ / search_times['Random Search']
    }
    
    methods = list(search_efficiency.keys())
    efficiency = list(search_efficiency.values())
    
    bars = axes[1, 1].bar(methods, efficiency, color=['orange', 'green'], alpha=0.8)
    axes[1, 1].set_ylabel('效率 (最佳分数/搜索次数)')
    axes[1, 1].set_title('搜索效率对比')
    
    # 添加搜索次数标签
    for i, (method, bar) in enumerate(zip(methods, bars)):
        height = bar.get_height()
        axes[1, 1].text(bar.get_x() + bar.get_width()/2., height + 0.0001,
                       f'{search_times[method]}次搜索', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('hyperparameter_tuning_analysis.png', dpi=300, bbox_inches='tight')
    print("✅ 超参数调优分析已保存为 hyperparameter_tuning_analysis.png")
    plt.show()
    plt.close()
    
    return {
        'grid_search': rf_grid_search,
        'random_search': rf_random_search,
        'test_results': test_results
    }

# 运行超参数调优演示
tuning_results = hyperparameter_tuning_demo()

# 5. 模型诊断和偏差-方差分析
print("\n5. 模型诊断和偏差-方差分析")
print("-" * 50)

def bias_variance_analysis():
    """偏差-方差分析"""
    
    print("模型诊断和偏差-方差分析:")
    
    # 生成具有不同复杂度的数据
    np.random.seed(42)
    X_simple = np.linspace(0, 1, 100).reshape(-1, 1)
    y_true = 1.5 * X_simple.ravel() + 0.5 * np.sin(15 * X_simple.ravel())
    y_simple = y_true + np.random.normal(0, 0.1, X_simple.shape[0])
    
    # 创建不同复杂度的模型
    from sklearn.preprocessing import PolynomialFeatures
    from sklearn.linear_model import Ridge
    from sklearn.pipeline import make_pipeline
    
    models = {
        '欠拟合 (1次多项式)': make_pipeline(PolynomialFeatures(1), Ridge(alpha=1.0)),
        '适当拟合 (3次多项式)': make_pipeline(PolynomialFeatures(3), Ridge(alpha=1.0)),
        '过拟合 (15次多项式)': make_pipeline(PolynomialFeatures(15), Ridge(alpha=0.001))
    }
    
    # 可视化不同拟合程度
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('模型诊断：偏差-方差权衡', fontsize=16, fontweight='bold')
    
    X_plot = np.linspace(0, 1, 300).reshape(-1, 1)
    
    for i, (name, model) in enumerate(models.items()):
        # 训练模型
        model.fit(X_simple, y_simple)
        y_pred = model.predict(X_plot)
        
        # 绘制拟合结果
        axes[0, i].scatter(X_simple, y_simple, alpha=0.6, label='训练数据')
        axes[0, i].plot(X_plot, y_true.reshape(-1, 1)[::3], 'r-', label='真实函数', linewidth=2)
        axes[0, i].plot(X_plot, y_pred, 'g-', label='模型预测', linewidth=2)
        axes[0, i].set_title(name)
        axes[0, i].set_xlabel('X')
        axes[0, i].set_ylabel('y')
        axes[0, i].legend()
        axes[0, i].grid(True, alpha=0.3)
    
    # Bootstrap分析来估计偏差和方差
    n_bootstrap = 100
    bootstrap_predictions = {name: [] for name in models.keys()}
    
    print("进行Bootstrap分析...")
    for _ in range(n_bootstrap):
        # Bootstrap采样
        indices = np.random.choice(len(X_simple), len(X_simple), replace=True)
        X_boot = X_simple[indices]
        y_boot = y_simple[indices]
        
        for name, model in models.items():
            model_copy = make_pipeline(
                PolynomialFeatures(model.named_steps['polynomialfeatures'].degree),
                Ridge(alpha=model.named_steps['ridge'].alpha)
            )
            model_copy.fit(X_boot, y_boot)
            pred = model_copy.predict(X_plot)
            bootstrap_predictions[name].append(pred)
    
    # 计算偏差和方差
    bias_variance_results = {}
    
    for i, name in enumerate(models.keys()):
        predictions = np.array(bootstrap_predictions[name])
        mean_pred = np.mean(predictions, axis=0)
        
        # 计算偏差²和方差
        y_true_plot = 1.5 * X_plot.ravel() + 0.5 * np.sin(15 * X_plot.ravel())
        bias_squared = np.mean((mean_pred - y_true_plot)**2)
        variance = np.mean(np.var(predictions, axis=0))
        noise = 0.01  # 已知噪声方差
        
        bias_variance_results[name] = {
            'bias²': bias_squared,
            'variance': variance,
            'noise': noise,
            'total_error': bias_squared + variance + noise
        }
        
        # 绘制预测分布
        for pred in predictions[::10]:  # 只显示部分预测以避免图形过于混乱
            axes[1, i].plot(X_plot, pred, 'b-', alpha=0.1)
        
        axes[1, i].plot(X_plot, mean_pred, 'r-', linewidth=2, label='平均预测')
        axes[1, i].plot(X_plot, y_true_plot, 'g-', linewidth=2, label='真实函数')
        axes[1, i].set_title(f'{name}\n偏差²={bias_squared:.4f}, 方差={variance:.4f}')
        axes[1, i].set_xlabel('X')
        axes[1, i].set_ylabel('y')
        axes[1, i].legend()
        axes[1, i].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('bias_variance_analysis.png', dpi=300, bbox_inches='tight')
    print("✅ 偏差-方差分析已保存为 bias_variance_analysis.png")
    plt.show()
    plt.close()
    
    # 创建偏差-方差分解结果图
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    
    components = ['bias²', 'variance', 'noise']
    x = np.arange(len(models))
    width = 0.6
    
    bottom = np.zeros(len(models))
    colors = ['red', 'blue', 'green']
    
    for i, component in enumerate(components):
        values = [bias_variance_results[name][component] for name in models.keys()]
        ax.bar(x, values, width, bottom=bottom, label=component, 
               color=colors[i], alpha=0.8)
        bottom += values
    
    # 添加总误差线
    total_errors = [bias_variance_results[name]['total_error'] for name in models.keys()]
    ax.plot(x, total_errors, 'ko-', linewidth=2, markersize=8, label='总误差')
    
    ax.set_xlabel('模型类型')
    ax.set_ylabel('误差分量')
    ax.set_title('偏差-方差分解')
    ax.set_xticks(x)
    ax.set_xticklabels(list(models.keys()), rotation=15, ha='right')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # 添加数值标签
    for i, (name, result) in enumerate(bias_variance_results.items()):
        ax.text(i, result['total_error'] + 0.01, f"{result['total_error']:.3f}", 
               ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('bias_variance_decomposition.png', dpi=300, bbox_inches='tight')
    print("✅ 偏差-方差分解已保存为 bias_variance_decomposition.png")
    plt.show()
    plt.close()
    
    # 输出偏差-方差分析结果
    print("\n偏差-方差分解结果:")
    results_df = pd.DataFrame(bias_variance_results).T
    print(results_df.round(4))
    
    return bias_variance_results

# 运行偏差-方差分析
bias_variance_results = bias_variance_analysis()

# 6. 清理临时文件和总结
print("\n6. 清理临时文件和总结")
print("-" * 50)

import os
temp_files = [
    'classification_metrics_comparison.png',
    'regression_metrics_comparison.png',
    'cross_validation_analysis.png',
    'hyperparameter_tuning_analysis.png',
    'bias_variance_analysis.png',
    'bias_variance_decomposition.png'
]

print("清理生成的图片文件...")
for file in temp_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  已删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

# 7. 模型评估最佳实践总结
print("\n7. 模型评估最佳实践总结")
print("-" * 50)

evaluation_best_practices = [
    "🎯 评估指标选择",
    "  • 分类问题：准确率、精确率、召回率、F1分数、AUC-ROC",
    "  • 回归问题：MSE、RMSE、MAE、R²、MAPE",
    "  • 根据业务需求选择主要指标",
    "  • 考虑数据不平衡对指标的影响",
    "",
    "🔄 交叉验证策略",
    "  • K折交叉验证：普遍适用",
    "  • 分层交叉验证：适用于分类问题",
    "  • 时间序列交叉验证：适用于时序数据",
    "  • 留一交叉验证：适用于小数据集",
    "",
    "⚙️ 超参数调优",
    "  • 网格搜索：全面但计算量大",
    "  • 随机搜索：效率高，适合高维参数空间",
    "  • 贝叶斯优化：智能搜索，适合昂贵函数",
    "  • 早停法：防止过拟合",
    "",
    "🔍 模型诊断",
    "  • 学习曲线：诊断数据量和拟合程度",
    "  • 验证曲线：分析超参数影响",
    "  • 偏差-方差分析：理解模型复杂度",
    "  • 残差分析：检查模型假设",
    "",
    "⚠️ 常见陷阱",
    "  • 数据泄露：使用未来信息",
    "  • 过拟合验证集：反复调参",
    "  • 忽略基线模型：缺乏对比",
    "  • 单一指标：评估不全面"
]

validation_workflow = [
    "📋 标准评估流程",
    "1️⃣ 数据分割：训练集、验证集、测试集",
    "2️⃣ 模型训练：在训练集上训练",
    "3️⃣ 超参数调优：在验证集上调优",
    "4️⃣ 模型选择：比较不同模型",
    "5️⃣ 最终评估：在测试集上评估",
    "6️⃣ 交叉验证：提高评估可靠性",
    "7️⃣ 统计显著性：验证改进有效性",
    "8️⃣ 实际部署：监控线上性能"
]

print("模型评估最佳实践:")
for practice in evaluation_best_practices:
    print(practice)

print(f"\n模型验证标准流程:")
for step in validation_workflow:
    print(f"  {step}")

print("\n" + "="*70)
print("机器学习模型评估与验证教程完成！")
print("="*70)

print("\n🎯 关键要点:")
print("  - 正确的评估是机器学习项目成功的关键")
print("  - 选择合适的评估指标比使用复杂模型更重要")
print("  - 交叉验证提高评估结果的可靠性")
print("  - 超参数调优需要平衡性能和泛化能力")
print("  - 偏差-方差权衡是理解模型的核心概念")
print("  - 避免常见陷阱，确保评估结果可信")
print("  - 持续监控和改进模型性能")
