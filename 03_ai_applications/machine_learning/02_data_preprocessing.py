#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
机器学习数据预处理教程

本文件介绍机器学习中的数据预处理技术，包括：
数据清洗、特征缩放、特征选择、特征工程、处理缺失值等
"""

# 检查必要库的安装
try:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.preprocessing import (
        StandardScaler, MinMaxScaler, RobustScaler, LabelEncoder, 
        OneHotEncoder, PolynomialFeatures
    )
    from sklearn.feature_selection import (
        SelectKBest, f_classif, RFE, SelectFromModel
    )
    from sklearn.impute import SimpleImputer, KNNImputer
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import classification_report
    
    print("✅ 所有必要的库已导入成功")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install numpy pandas matplotlib seaborn scikit-learn")
    exit(1)

print("="*60)
print("机器学习数据预处理教程")
print("="*60)

# 设置随机种子
np.random.seed(42)

# 1. 创建示例数据集
print("\n1. 创建示例数据集")
print("-" * 40)

def create_sample_dataset():
    """创建包含各种数据问题的示例数据集"""
    n_samples = 1000
    
    # 基础特征
    age = np.random.normal(35, 10, n_samples)
    income = np.random.normal(50000, 15000, n_samples)
    education_years = np.random.normal(12, 3, n_samples)
    
    # 类别特征
    gender = np.random.choice(['Male', 'Female'], n_samples)
    city = np.random.choice(['Beijing', 'Shanghai', 'Guangzhou', 'Shenzhen'], n_samples)
    job_type = np.random.choice(['Engineer', 'Teacher', 'Doctor', 'Artist', 'Other'], n_samples)
    
    # 引入一些数据问题
    # 1. 缺失值
    age_with_missing = age.copy()
    missing_indices = np.random.choice(n_samples, 50, replace=False)
    age_with_missing[missing_indices] = np.nan
    
    income_with_missing = income.copy()
    missing_indices = np.random.choice(n_samples, 30, replace=False)
    income_with_missing[missing_indices] = np.nan
    
    # 2. 异常值
    income_with_outliers = income.copy()
    outlier_indices = np.random.choice(n_samples, 20, replace=False)
    income_with_outliers[outlier_indices] *= 10  # 创建异常值
    
    # 3. 目标变量（基于特征的逻辑关系）
    target_prob = (age/100 + income/100000 + education_years/20) / 3
    target_prob = np.clip(target_prob, 0, 1)
    target = np.random.binomial(1, target_prob, n_samples)
    
    # 创建DataFrame
    df = pd.DataFrame({
        'age': age_with_missing,
        'income': income_with_outliers,
        'education_years': education_years,
        'gender': gender,
        'city': city,
        'job_type': job_type,
        'target': target
    })
    
    return df

# 创建数据集
df = create_sample_dataset()
print(f"数据集形状: {df.shape}")
print(f"\n前5行数据:")
print(df.head())

print(f"\n数据类型:")
print(df.dtypes)

print(f"\n基本统计信息:")
print(df.describe(include='all'))

# 2. 数据探索和质量评估
print("\n2. 数据探索和质量评估")
print("-" * 40)

def data_quality_report(df):
    """生成数据质量报告"""
    print("数据质量报告:")
    print("=" * 30)
    
    # 缺失值统计
    missing_data = df.isnull().sum()
    missing_percent = 100 * missing_data / len(df)
    missing_df = pd.DataFrame({
        'Missing Count': missing_data,
        'Percentage': missing_percent
    })
    missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Percentage', ascending=False)
    
    if not missing_df.empty:
        print("\n缺失值统计:")
        print(missing_df)
    else:
        print("\n✅ 无缺失值")
    
    # 数据类型统计
    dtype_counts = df.dtypes.value_counts()
    print(f"\n数据类型分布:")
    for dtype, count in dtype_counts.items():
        print(f"  {dtype}: {count} 列")
    
    # 唯一值统计
    print(f"\n各列唯一值数量:")
    for col in df.columns:
        unique_count = df[col].nunique()
        total_count = len(df)
        print(f"  {col}: {unique_count}/{total_count} ({unique_count/total_count:.2%})")
    
    return missing_df

# 生成数据质量报告
quality_report = data_quality_report(df)

# 3. 处理缺失值
print("\n3. 处理缺失值")
print("-" * 40)

def handle_missing_values(df):
    """处理缺失值的多种策略"""
    df_processed = df.copy()
    
    print("缺失值处理策略:")
    
    # 策略1: 数值变量用均值填充
    numerical_cols = df_processed.select_dtypes(include=[np.number]).columns
    for col in numerical_cols:
        if df_processed[col].isnull().any():
            mean_value = df_processed[col].mean()
            df_processed[col].fillna(mean_value, inplace=True)
            print(f"  {col}: 用均值 {mean_value:.2f} 填充")
    
    # 策略2: 类别变量用众数填充
    categorical_cols = df_processed.select_dtypes(include=[object]).columns
    for col in categorical_cols:
        if df_processed[col].isnull().any():
            mode_value = df_processed[col].mode()[0]
            df_processed[col].fillna(mode_value, inplace=True)
            print(f"  {col}: 用众数 '{mode_value}' 填充")
    
    return df_processed

def advanced_missing_value_handling(df):
    """高级缺失值处理方法"""
    print("\n高级缺失值处理:")
    
    # 方法1: 使用KNN Imputer
    df_numeric = df.select_dtypes(include=[np.number])
    if df_numeric.isnull().any().any():
        knn_imputer = KNNImputer(n_neighbors=5)
        df_knn_imputed = pd.DataFrame(
            knn_imputer.fit_transform(df_numeric),
            columns=df_numeric.columns,
            index=df_numeric.index
        )
        print("  ✅ KNN填充完成")
    
    # 方法2: 基于模型的填充
    for col in df_numeric.columns:
        if df[col].isnull().any():
            # 使用其他特征预测缺失值
            mask = df[col].notnull()
            if mask.sum() > 100:  # 确保有足够的数据
                features = df_numeric.drop(columns=[col]).fillna(0)
                target = df[col]
                
                X_train = features[mask]
                y_train = target[mask]
                X_pred = features[~mask]
                
                if len(X_pred) > 0:
                    from sklearn.ensemble import RandomForestRegressor
                    model = RandomForestRegressor(n_estimators=10, random_state=42)
                    model.fit(X_train, y_train)
                    predictions = model.predict(X_pred)
                    print(f"  基于模型预测 {col} 的 {len(predictions)} 个缺失值")
    
    return df_knn_imputed if 'df_knn_imputed' in locals() else df_numeric

# 处理缺失值
df_no_missing = handle_missing_values(df)
print(f"\n处理后的缺失值统计:")
print(df_no_missing.isnull().sum())

# 4. 异常值检测和处理
print("\n4. 异常值检测和处理")
print("-" * 40)

def detect_outliers(df, column):
    """使用IQR方法检测异常值"""
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    return outliers, lower_bound, upper_bound

def handle_outliers(df, column, method='clip'):
    """处理异常值"""
    outliers, lower_bound, upper_bound = detect_outliers(df, column)
    print(f"\n{column} 列异常值检测:")
    print(f"  检测到 {len(outliers)} 个异常值")
    print(f"  正常范围: [{lower_bound:.2f}, {upper_bound:.2f}]")
    
    df_processed = df.copy()
    
    if method == 'clip':
        # 截断方法
        df_processed[column] = df_processed[column].clip(lower_bound, upper_bound)
        print(f"  使用截断方法处理异常值")
    elif method == 'remove':
        # 删除方法
        mask = (df_processed[column] >= lower_bound) & (df_processed[column] <= upper_bound)
        df_processed = df_processed[mask]
        print(f"  删除异常值，剩余 {len(df_processed)} 行")
    elif method == 'transform':
        # 对数变换
        if (df_processed[column] > 0).all():
            df_processed[column] = np.log1p(df_processed[column])
            print(f"  使用对数变换处理异常值")
    
    return df_processed

# 检测和处理异常值
for col in ['age', 'income', 'education_years']:
    if col in df_no_missing.columns:
        df_no_missing = handle_outliers(df_no_missing, col, method='clip')

# 5. 特征编码
print("\n5. 特征编码")
print("-" * 40)

def encode_categorical_features(df):
    """编码类别特征"""
    df_encoded = df.copy()
    encoding_info = {}
    
    categorical_columns = df_encoded.select_dtypes(include=[object]).columns
    categorical_columns = categorical_columns.drop('target', errors='ignore')
    
    for col in categorical_columns:
        unique_values = df_encoded[col].nunique()
        print(f"\n处理 {col} 列 ({unique_values} 个唯一值):")
        
        if unique_values == 2:
            # 二分类特征使用标签编码
            le = LabelEncoder()
            df_encoded[col] = le.fit_transform(df_encoded[col])
            encoding_info[col] = {'method': 'LabelEncoder', 'encoder': le}
            print(f"  使用标签编码: {list(le.classes_)}")
            
        elif unique_values <= 5:
            # 少量类别使用独热编码
            dummies = pd.get_dummies(df_encoded[col], prefix=col)
            df_encoded = pd.concat([df_encoded, dummies], axis=1)
            df_encoded.drop(col, axis=1, inplace=True)
            encoding_info[col] = {'method': 'OneHot', 'columns': dummies.columns.tolist()}
            print(f"  使用独热编码，创建 {len(dummies.columns)} 个新特征")
            
        else:
            # 大量类别使用标签编码
            le = LabelEncoder()
            df_encoded[col] = le.fit_transform(df_encoded[col])
            encoding_info[col] = {'method': 'LabelEncoder', 'encoder': le}
            print(f"  使用标签编码: {len(le.classes_)} 个类别")
    
    return df_encoded, encoding_info

# 编码类别特征
df_encoded, encoding_info = encode_categorical_features(df_no_missing)
print(f"\n编码后数据形状: {df_encoded.shape}")
print(f"新的列名: {list(df_encoded.columns)}")

# 6. 特征缩放
print("\n6. 特征缩放")
print("-" * 40)

def feature_scaling_comparison(df, target_col='target'):
    """比较不同的特征缩放方法"""
    # 分离特征和目标变量
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    # 只对数值特征进行缩放
    numeric_features = X.select_dtypes(include=[np.number]).columns
    X_numeric = X[numeric_features]
    
    print("特征缩放方法比较:")
    
    scalers = {
        'StandardScaler': StandardScaler(),
        'MinMaxScaler': MinMaxScaler(),
        'RobustScaler': RobustScaler()
    }
    
    scaled_data = {}
    
    for name, scaler in scalers.items():
        X_scaled = scaler.fit_transform(X_numeric)
        X_scaled_df = pd.DataFrame(X_scaled, columns=X_numeric.columns, index=X_numeric.index)
        scaled_data[name] = X_scaled_df
        
        print(f"\n{name}:")
        print(f"  均值: {X_scaled_df.mean().mean():.4f}")
        print(f"  标准差: {X_scaled_df.std().mean():.4f}")
        print(f"  最小值: {X_scaled_df.min().min():.4f}")
        print(f"  最大值: {X_scaled_df.max().max():.4f}")
    
    return scaled_data, X, y

# 进行特征缩放
scaled_data, X, y = feature_scaling_comparison(df_encoded)

# 选择StandardScaler进行后续处理
scaler = StandardScaler()
X_numeric = X.select_dtypes(include=[np.number])
X_scaled = scaler.fit_transform(X_numeric)
X_scaled_df = pd.DataFrame(X_scaled, columns=X_numeric.columns, index=X_numeric.index)

print(f"\n使用StandardScaler缩放后的特征统计:")
print(X_scaled_df.describe())

# 7. 特征选择
print("\n7. 特征选择")
print("-" * 40)

def feature_selection_methods(X, y):
    """比较不同的特征选择方法"""
    print("特征选择方法比较:")
    
    # 方法1: 基于统计的特征选择
    print(f"\n1. 基于F统计量的特征选择:")
    selector_f = SelectKBest(score_func=f_classif, k=5)
    X_selected_f = selector_f.fit_transform(X, y)
    
    # 获取选择的特征
    selected_features_f = X.columns[selector_f.get_support()]
    feature_scores_f = selector_f.scores_
    
    print(f"  选择的特征: {list(selected_features_f)}")
    for feature, score in zip(X.columns, feature_scores_f):
        if feature in selected_features_f:
            print(f"    {feature}: {score:.2f}")
    
    # 方法2: 递归特征消除
    print(f"\n2. 递归特征消除 (RFE):")
    estimator = LogisticRegression(random_state=42, max_iter=1000)
    selector_rfe = RFE(estimator, n_features_to_select=5)
    X_selected_rfe = selector_rfe.fit_transform(X, y)
    
    selected_features_rfe = X.columns[selector_rfe.get_support()]
    print(f"  选择的特征: {list(selected_features_rfe)}")
    
    # 方法3: 基于模型的特征选择
    print(f"\n3. 基于随机森林重要性的特征选择:")
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X, y)
    
    # 获取特征重要性
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': rf.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(f"  特征重要性排序:")
    for _, row in feature_importance.head(10).iterrows():
        print(f"    {row['feature']}: {row['importance']:.4f}")
    
    # 选择重要性较高的特征
    selector_model = SelectFromModel(rf, threshold='median')
    X_selected_model = selector_model.fit_transform(X, y)
    selected_features_model = X.columns[selector_model.get_support()]
    
    print(f"  选择的特征 (重要性>中位数): {list(selected_features_model)}")
    
    return {
        'f_score': (X_selected_f, selected_features_f),
        'rfe': (X_selected_rfe, selected_features_rfe),
        'model': (X_selected_model, selected_features_model)
    }

# 进行特征选择
feature_selection_results = feature_selection_methods(X_scaled_df, y)

# 8. 特征工程
print("\n8. 特征工程")
print("-" * 40)

def create_new_features(df):
    """创建新特征"""
    df_new = df.copy()
    
    print("创建新特征:")
    
    # 1. 交互特征
    if 'age' in df_new.columns and 'income' in df_new.columns:
        df_new['age_income_ratio'] = df_new['age'] / (df_new['income'] + 1)
        print("  ✅ 创建年龄收入比特征")
    
    # 2. 多项式特征
    numeric_cols = ['age', 'income', 'education_years']
    existing_cols = [col for col in numeric_cols if col in df_new.columns]
    
    if len(existing_cols) >= 2:
        poly = PolynomialFeatures(degree=2, include_bias=False, interaction_only=True)
        X_poly = poly.fit_transform(df_new[existing_cols])
        poly_feature_names = poly.get_feature_names_out(existing_cols)
        
        # 只添加交互项（避免重复原始特征）
        interaction_features = [name for name in poly_feature_names if ' ' in name]
        for i, feature_name in enumerate(interaction_features):
            if i < len(X_poly[0]) - len(existing_cols):
                df_new[feature_name] = X_poly[:, len(existing_cols) + i]
        
        print(f"  ✅ 创建 {len(interaction_features)} 个交互特征")
    
    # 3. 分箱特征
    if 'age' in df_new.columns:
        df_new['age_group'] = pd.cut(df_new['age'], 
                                   bins=[0, 25, 35, 50, 100], 
                                   labels=['Young', 'Adult', 'Middle', 'Senior'])
        # 转换为数值
        df_new['age_group'] = df_new['age_group'].cat.codes
        print("  ✅ 创建年龄分组特征")
    
    # 4. 统计特征
    numeric_features = df_new.select_dtypes(include=[np.number]).columns
    if len(numeric_features) > 1:
        df_new['feature_mean'] = df_new[numeric_features].mean(axis=1)
        df_new['feature_std'] = df_new[numeric_features].std(axis=1)
        print("  ✅ 创建统计特征（均值、标准差）")
    
    return df_new

# 创建新特征
df_engineered = create_new_features(df_encoded)
print(f"\n特征工程后数据形状: {df_engineered.shape}")
print(f"新增特征数量: {df_engineered.shape[1] - df_encoded.shape[1]}")

# 9. 数据预处理流水线
print("\n9. 数据预处理流水线")
print("-" * 40)

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

def create_preprocessing_pipeline():
    """创建完整的数据预处理流水线"""
    # 数值特征预处理
    numeric_features = ['age', 'income', 'education_years']
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])
    
    # 类别特征预处理
    categorical_features = ['gender', 'city', 'job_type']
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='constant', fill_value='unknown')),
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])
    
    # 组合预处理器
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ])
    
    return preprocessor

# 创建预处理流水线
preprocessor = create_preprocessing_pipeline()

# 使用原始数据测试流水线
X_raw = df[['age', 'income', 'education_years', 'gender', 'city', 'job_type']]
y_raw = df['target']

# 分割数据
X_train, X_test, y_train, y_test = train_test_split(
    X_raw, y_raw, test_size=0.2, random_state=42, stratify=y_raw
)

# 应用预处理
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

print(f"预处理流水线结果:")
print(f"  训练集形状: {X_train_processed.shape}")
print(f"  测试集形状: {X_test_processed.shape}")

# 10. 模型训练和评估
print("\n10. 模型训练和评估")
print("-" * 40)

def compare_preprocessing_impact():
    """比较不同预处理方法对模型性能的影响"""
    
    # 创建完整的流水线
    model_pipeline = Pipeline([
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
    ])
    
    # 训练模型
    model_pipeline.fit(X_train, y_train)
    
    # 预测
    y_pred = model_pipeline.predict(X_test)
    
    # 评估
    print("预处理流水线 + 随机森林模型性能:")
    print(classification_report(y_test, y_pred, target_names=['Class 0', 'Class 1']))
    
    # 获取特征重要性
    feature_names = (numeric_features + 
                    list(preprocessor.named_transformers_['cat']['onehot']
                         .get_feature_names_out(categorical_features)))
    
    importance_df = pd.DataFrame({
        'feature': feature_names,
        'importance': model_pipeline.named_steps['classifier'].feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(f"\n特征重要性 (Top 10):")
    for _, row in importance_df.head(10).iterrows():
        print(f"  {row['feature']}: {row['importance']:.4f}")

# 比较预处理效果
compare_preprocessing_impact()

# 11. 最佳实践总结
print("\n11. 数据预处理最佳实践")
print("-" * 40)

best_practices = [
    "🔍 数据探索：充分了解数据的分布和质量",
    "🧹 缺失值处理：根据数据特点选择合适策略",
    "📊 异常值检测：使用统计方法识别和处理异常值",
    "🏷️ 特征编码：类别变量需要适当编码",
    "📏 特征缩放：消除不同特征间的尺度差异",
    "🎯 特征选择：去除冗余和不相关特征",
    "🔧 特征工程：创建有意义的新特征",
    "🚰 使用流水线：确保预处理步骤的一致性",
    "✂️ 数据泄露：避免使用未来信息",
    "📝 文档记录：记录所有预处理步骤"
]

print("数据预处理最佳实践:")
for practice in best_practices:
    print(f"  {practice}")

# 12. 预处理效果验证
print("\n12. 预处理效果验证")
print("-" * 40)

def validate_preprocessing():
    """验证预处理效果"""
    validation_results = {}
    
    # 检查缺失值
    missing_before = df.isnull().sum().sum()
    missing_after = df_no_missing.isnull().sum().sum()
    validation_results['missing_values'] = {
        'before': missing_before,
        'after': missing_after,
        'improvement': missing_before - missing_after
    }
    
    # 检查数据类型
    numeric_before = len(df.select_dtypes(include=[np.number]).columns)
    numeric_after = len(df_encoded.select_dtypes(include=[np.number]).columns)
    validation_results['numeric_features'] = {
        'before': numeric_before,
        'after': numeric_after,
        'increase': numeric_after - numeric_before
    }
    
    # 检查特征数量
    features_before = df.shape[1] - 1  # 减去目标变量
    features_after = df_engineered.shape[1] - 1
    validation_results['feature_count'] = {
        'before': features_before,
        'after': features_after,
        'increase': features_after - features_before
    }
    
    print("预处理效果验证:")
    for metric, values in validation_results.items():
        print(f"  {metric}:")
        for key, value in values.items():
            print(f"    {key}: {value}")
    
    return validation_results

# 验证预处理效果
validation_results = validate_preprocessing()

print("\n" + "="*60)
print("机器学习数据预处理教程完成！")
print("="*60)

print("\n🎯 关键要点:")
print("  - 数据预处理是机器学习项目成功的关键")
print("  - 充分的数据探索能发现潜在问题")
print("  - 不同类型的数据需要不同的处理策略")
print("  - 特征工程往往比复杂模型更有效")
print("  - 使用流水线确保预处理的一致性")
print("  - 避免数据泄露是预处理的重要原则")
print("  - 持续验证和优化预处理步骤")
