#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI开发核心库 - Pandas数据分析

本文件介绍Pandas在AI开发中的应用，包括：
数据读取、清洗、转换、分析、可视化等核心功能
"""

# 检查Pandas安装
try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    from datetime import datetime, timedelta
    import warnings
    warnings.filterwarnings('ignore')
    
    print(f"✅ Pandas版本: {pd.__version__}")
    print(f"✅ NumPy版本: {np.__version__}")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install pandas numpy matplotlib seaborn")
    exit(1)

print("="*60)
print("Pandas在AI开发中的应用")
print("="*60)

# 设置显示选项
pd.set_option('display.max_columns', 10)
pd.set_option('display.max_rows', 20)

# 1. Pandas数据结构基础
print("\n1. Pandas数据结构基础")
print("-" * 40)

# Series - 一维数组
print("Series（一维数组）:")
series_data = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
print(f"  Series数据:\n{series_data}")
print(f"  数据类型: {series_data.dtype}")
print(f"  索引: {series_data.index.tolist()}")

# DataFrame - 二维数据表
print(f"\nDataFrame（二维数据表）:")
df_data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'age': [25, 30, 35, 28],
    'salary': [50000, 60000, 70000, 55000],
    'department': ['IT', 'Finance', 'IT', 'HR']
}
df = pd.DataFrame(df_data)
print(f"  DataFrame数据:\n{df}")
print(f"  形状: {df.shape}")
print(f"  列名: {df.columns.tolist()}")
print(f"  数据类型:\n{df.dtypes}")

# 2. 数据读取和保存
print("\n2. 数据读取和保存")
print("-" * 40)

# 创建示例数据文件
def create_sample_data():
    """创建示例数据"""
    # 生成大型数据集
    np.random.seed(42)
    n_samples = 10000
    
    dates = pd.date_range('2020-01-01', periods=n_samples, freq='H')
    data = {
        'timestamp': dates,
        'temperature': np.random.normal(25, 5, n_samples),
        'humidity': np.random.normal(60, 10, n_samples),
        'pressure': np.random.normal(1013, 20, n_samples),
        'wind_speed': np.random.exponential(5, n_samples),
        'city': np.random.choice(['Beijing', 'Shanghai', 'Guangzhou'], n_samples),
        'is_weekend': dates.dayofweek >= 5
    }
    
    weather_df = pd.DataFrame(data)
    
    # 引入一些缺失值
    missing_indices = np.random.choice(n_samples, 100, replace=False)
    weather_df.loc[missing_indices, 'temperature'] = np.nan
    
    return weather_df

# 创建示例数据
weather_data = create_sample_data()
print(f"示例天气数据集:")
print(f"  形状: {weather_data.shape}")
print(f"  前5行:\n{weather_data.head()}")

# 保存数据
weather_data.to_csv('weather_data.csv', index=False)
weather_data.to_json('weather_data.json', orient='records', date_format='iso')
print(f"✅ 数据已保存为 CSV 和 JSON 格式")

# 读取数据
df_from_csv = pd.read_csv('weather_data.csv', parse_dates=['timestamp'])
print(f"从CSV读取数据形状: {df_from_csv.shape}")

# 3. 数据探索和信息查看
print("\n3. 数据探索和信息查看")
print("-" * 40)

def explore_dataframe(df, name="DataFrame"):
    """全面探索DataFrame"""
    print(f"{name} 数据探索:")
    print(f"  形状: {df.shape}")
    print(f"  内存使用: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    print(f"\n  基本信息:")
    print(df.info())
    
    print(f"\n  统计摘要:")
    print(df.describe())
    
    print(f"\n  缺失值统计:")
    missing_data = df.isnull().sum()
    missing_percent = 100 * missing_data / len(df)
    missing_df = pd.DataFrame({
        'Missing Count': missing_data,
        'Percentage': missing_percent
    })
    print(missing_df[missing_df['Missing Count'] > 0])
    
    print(f"\n  唯一值统计:")
    for col in df.columns:
        if df[col].dtype == 'object' or df[col].nunique() < 20:
            print(f"    {col}: {df[col].nunique()} 个唯一值")

# 探索天气数据
explore_dataframe(weather_data, "天气数据")

# 4. 数据选择和过滤
print("\n4. 数据选择和过滤")
print("-" * 40)

# 列选择
print("列选择:")
temp_humidity = weather_data[['temperature', 'humidity']]
print(f"  选择温度和湿度列: {temp_humidity.shape}")

# 行选择
print(f"\n行选择:")
first_100 = weather_data.head(100)
print(f"  前100行: {first_100.shape}")

# 条件过滤
print(f"\n条件过滤:")
high_temp = weather_data[weather_data['temperature'] > 30]
print(f"  高温天气 (>30°C): {len(high_temp)} 条记录")

beijing_data = weather_data[weather_data['city'] == 'Beijing']
print(f"  北京数据: {len(beijing_data)} 条记录")

# 复杂条件
complex_filter = weather_data[
    (weather_data['temperature'] > 25) & 
    (weather_data['humidity'] < 50) & 
    (weather_data['city'] == 'Shanghai')
]
print(f"  复杂条件过滤: {len(complex_filter)} 条记录")

# 使用query方法
query_result = weather_data.query('temperature > 25 and city == "Beijing"')
print(f"  query方法过滤: {len(query_result)} 条记录")

# 5. 数据清洗和预处理
print("\n5. 数据清洗和预处理")
print("-" * 40)

def clean_weather_data(df):
    """清洗天气数据"""
    df_clean = df.copy()
    
    print("数据清洗步骤:")
    
    # 1. 处理缺失值
    missing_before = df_clean.isnull().sum().sum()
    df_clean['temperature'].fillna(df_clean['temperature'].mean(), inplace=True)
    missing_after = df_clean.isnull().sum().sum()
    print(f"  1. 缺失值处理: {missing_before} -> {missing_after}")
    
    # 2. 处理异常值
    def remove_outliers(series, factor=1.5):
        Q1 = series.quantile(0.25)
        Q3 = series.quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - factor * IQR
        upper_bound = Q3 + factor * IQR
        return series.clip(lower_bound, upper_bound)
    
    outliers_before = len(df_clean)
    for col in ['temperature', 'humidity', 'pressure']:
        df_clean[col] = remove_outliers(df_clean[col])
    print(f"  2. 异常值处理: 使用IQR方法截断")
    
    # 3. 数据类型转换
    df_clean['city'] = df_clean['city'].astype('category')
    df_clean['is_weekend'] = df_clean['is_weekend'].astype('bool')
    print(f"  3. 数据类型优化: category 和 bool")
    
    # 4. 特征工程
    df_clean['hour'] = df_clean['timestamp'].dt.hour
    df_clean['day_of_week'] = df_clean['timestamp'].dt.dayofweek
    df_clean['month'] = df_clean['timestamp'].dt.month
    df_clean['season'] = df_clean['month'].map({
        12: 'Winter', 1: 'Winter', 2: 'Winter',
        3: 'Spring', 4: 'Spring', 5: 'Spring', 
        6: 'Summer', 7: 'Summer', 8: 'Summer',
        9: 'Autumn', 10: 'Autumn', 11: 'Autumn'
    })
    print(f"  4. 特征工程: 提取时间特征")
    
    return df_clean

# 清洗数据
weather_clean = clean_weather_data(weather_data)
print(f"\n清洗后数据形状: {weather_clean.shape}")
print(f"新增特征: {list(set(weather_clean.columns) - set(weather_data.columns))}")

# 6. 数据聚合和分组
print("\n6. 数据聚合和分组")
print("-" * 40)

# 基本聚合
print("基本聚合操作:")
print(f"  平均温度: {weather_clean['temperature'].mean():.2f}°C")
print(f"  最高温度: {weather_clean['temperature'].max():.2f}°C")
print(f"  温度标准差: {weather_clean['temperature'].std():.2f}")

# 分组聚合
print(f"\n按城市分组:")
city_stats = weather_clean.groupby('city').agg({
    'temperature': ['mean', 'min', 'max', 'std'],
    'humidity': ['mean', 'std'],
    'pressure': 'mean'
}).round(2)
print(city_stats)

# 多级分组
print(f"\n按城市和季节分组:")
city_season_stats = weather_clean.groupby(['city', 'season'])['temperature'].agg([
    'count', 'mean', 'std'
]).round(2)
print(city_season_stats.head(10))

# 时间序列分组
print(f"\n按小时分组（平均温度）:")
hourly_temp = weather_clean.groupby('hour')['temperature'].mean()
print(f"  最热时段: {hourly_temp.idxmax()}点 ({hourly_temp.max():.2f}°C)")
print(f"  最冷时段: {hourly_temp.idxmin()}点 ({hourly_temp.min():.2f}°C)")

# 7. 数据透视表
print("\n7. 数据透视表")
print("-" * 40)

# 创建透视表
pivot_table = weather_clean.pivot_table(
    values='temperature',
    index='city',
    columns='season',
    aggfunc=['mean', 'count']
).round(2)

print("城市-季节温度透视表:")
print(pivot_table)

# 复杂透视表
complex_pivot = weather_clean.pivot_table(
    values=['temperature', 'humidity'],
    index=['city', 'is_weekend'],
    columns='season',
    aggfunc='mean',
    fill_value=0
).round(2)

print(f"\n复杂透视表形状: {complex_pivot.shape}")

# 8. 数据合并和连接
print("\n8. 数据合并和连接")
print("-" * 40)

# 创建额外数据用于合并
city_info = pd.DataFrame({
    'city': ['Beijing', 'Shanghai', 'Guangzhou'],
    'population': [21540000, 24280000, 15300000],
    'area': [16410, 6340, 7434],
    'region': ['North', 'East', 'South']
})

print("城市信息数据:")
print(city_info)

# 内连接
merged_data = weather_clean.merge(city_info, on='city', how='left')
print(f"\n合并后数据形状: {merged_data.shape}")
print(f"新增列: {list(set(merged_data.columns) - set(weather_clean.columns))}")

# 按人口密度分析
merged_data['population_density'] = merged_data['population'] / merged_data['area']
density_temp = merged_data.groupby('city').agg({
    'population_density': 'first',
    'temperature': 'mean'
}).round(2)
print(f"\n人口密度与平均温度:")
print(density_temp)

# 9. 时间序列分析
print("\n9. 时间序列分析")
print("-" * 40)

# 设置时间索引
ts_data = weather_clean.set_index('timestamp').sort_index()

print("时间序列分析:")
print(f"  时间范围: {ts_data.index.min()} 到 {ts_data.index.max()}")
print(f"  总时长: {ts_data.index.max() - ts_data.index.min()}")

# 重采样
print(f"\n重采样分析:")
daily_avg = ts_data.resample('D')['temperature'].mean()
print(f"  日平均温度 (前5天):\n{daily_avg.head()}")

weekly_stats = ts_data.resample('W').agg({
    'temperature': ['mean', 'min', 'max'],
    'humidity': 'mean'
}).round(2)
print(f"  周统计数据形状: {weekly_stats.shape}")

# 滚动窗口分析
rolling_avg = ts_data['temperature'].rolling(window=24).mean()  # 24小时滚动平均
print(f"  24小时滚动平均温度 (最近5个):\n{rolling_avg.tail()}")

# 10. 数据可视化集成
print("\n10. 数据可视化集成") 
print("-" * 40)

def create_visualizations(df):
    """创建数据可视化"""
    try:
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # 1. 温度分布直方图
        df['temperature'].hist(bins=50, ax=axes[0,0], alpha=0.7)
        axes[0,0].set_title('温度分布')
        axes[0,0].set_xlabel('温度 (°C)')
        axes[0,0].set_ylabel('频次')
        
        # 2. 城市温度箱线图
        df.boxplot(column='temperature', by='city', ax=axes[0,1])
        axes[0,1].set_title('各城市温度分布')
        axes[0,1].set_xlabel('城市')
        axes[0,1].set_ylabel('温度 (°C)')
        
        # 3. 温度-湿度散点图
        axes[1,0].scatter(df['temperature'], df['humidity'], alpha=0.5)
        axes[1,0].set_title('温度 vs 湿度')
        axes[1,0].set_xlabel('温度 (°C)')
        axes[1,0].set_ylabel('湿度 (%)')
        
        # 4. 时间序列图
        daily_temp = df.set_index('timestamp').resample('D')['temperature'].mean()
        daily_temp.plot(ax=axes[1,1])
        axes[1,1].set_title('日平均温度趋势')
        axes[1,1].set_xlabel('日期')
        axes[1,1].set_ylabel('温度 (°C)')
        
        plt.tight_layout()
        plt.savefig('weather_analysis.png', dpi=300, bbox_inches='tight')
        print("✅ 可视化图表已保存为 weather_analysis.png")
        
    except Exception as e:
        print(f"⚠️ 可视化创建失败: {e}")

# 创建可视化
create_visualizations(weather_clean)

# 11. 高级数据操作
print("\n11. 高级数据操作")
print("-" * 40)

# apply函数使用
print("apply函数应用:")

# 自定义函数
def temperature_category(temp):
    if temp < 10:
        return 'Cold'
    elif temp < 25:
        return 'Mild'
    else:
        return 'Hot'

weather_clean['temp_category'] = weather_clean['temperature'].apply(temperature_category)
category_counts = weather_clean['temp_category'].value_counts()
print(f"  温度分类统计:\n{category_counts}")

# lambda函数
weather_clean['comfort_index'] = weather_clean.apply(
    lambda row: 'Comfortable' if 20 <= row['temperature'] <= 26 and 40 <= row['humidity'] <= 60 
    else 'Uncomfortable', axis=1
)
comfort_stats = weather_clean['comfort_index'].value_counts()
print(f"\n  舒适度统计:\n{comfort_stats}")

# 12. 字符串操作
print("\n12. 字符串操作")
print("-" * 40)

# 创建包含文本的数据
text_data = pd.DataFrame({
    'city_code': ['BJ_001', 'SH_002', 'GZ_003'],
    'description': ['Beijing Clear Sky', 'Shanghai Cloudy Weather', 'Guangzhou Rainy Day'],
    'coordinates': ['39.9042,116.4074', '31.2304,121.4737', '23.1291,113.2644']
})

print("文本数据处理:")
print(text_data)

# 字符串拆分
print(f"\n字符串操作:")
text_data['city_prefix'] = text_data['city_code'].str.split('_').str[0]
text_data['city_number'] = text_data['city_code'].str.split('_').str[1]
print(f"  城市代码拆分:")
print(text_data[['city_code', 'city_prefix', 'city_number']])

# 字符串提取
text_data['weather_condition'] = text_data['description'].str.extract(r'(\w+)\s(?:Weather|Sky|Day)')
print(f"\n  天气状况提取:")
print(text_data[['description', 'weather_condition']])

# 坐标拆分
coords = text_data['coordinates'].str.split(',', expand=True)
text_data['latitude'] = coords[0].astype(float)
text_data['longitude'] = coords[1].astype(float)
print(f"\n  坐标拆分:")
print(text_data[['coordinates', 'latitude', 'longitude']])

# 13. 性能优化技巧
print("\n13. 性能优化技巧")
print("-" * 40)

def optimize_dataframe(df):
    """优化DataFrame内存使用"""
    print("DataFrame优化:")
    
    # 原始内存使用
    original_memory = df.memory_usage(deep=True).sum() / 1024**2
    print(f"  原始内存使用: {original_memory:.2f} MB")
    
    # 优化数值类型
    df_optimized = df.copy()
    
    # 将float64降级为float32
    float_cols = df_optimized.select_dtypes(include=['float64']).columns
    for col in float_cols:
        df_optimized[col] = pd.to_numeric(df_optimized[col], downcast='float')
    
    # 将int64降级为更小的整数类型
    int_cols = df_optimized.select_dtypes(include=['int64']).columns
    for col in int_cols:
        df_optimized[col] = pd.to_numeric(df_optimized[col], downcast='integer')
    
    # 字符串转category
    object_cols = df_optimized.select_dtypes(include=['object']).columns
    for col in object_cols:
        if df_optimized[col].nunique() / len(df_optimized) < 0.5:  # 如果唯一值比例小于50%
            df_optimized[col] = df_optimized[col].astype('category')
    
    # 优化后内存使用
    optimized_memory = df_optimized.memory_usage(deep=True).sum() / 1024**2
    print(f"  优化后内存使用: {optimized_memory:.2f} MB")
    print(f"  内存节省: {(1 - optimized_memory/original_memory)*100:.1f}%")
    
    return df_optimized

# 优化天气数据
weather_optimized = optimize_dataframe(weather_clean)

# 14. 实际应用案例
print("\n14. 实际应用案例：天气数据分析报告")
print("-" * 40)

def generate_weather_report(df):
    """生成天气数据分析报告"""
    report = {}
    
    # 基本统计
    report['basic_stats'] = {
        'total_records': len(df),
        'date_range': f"{df['timestamp'].min().date()} 到 {df['timestamp'].max().date()}",
        'cities_covered': df['city'].nunique(),
        'avg_temperature': round(df['temperature'].mean(), 2),
        'avg_humidity': round(df['humidity'].mean(), 2)
    }
    
    # 极值记录
    hottest_day = df.loc[df['temperature'].idxmax()]
    coldest_day = df.loc[df['temperature'].idxmin()]
    
    report['extremes'] = {
        'hottest': {
            'temperature': hottest_day['temperature'],
            'city': hottest_day['city'],
            'date': hottest_day['timestamp'].date()
        },
        'coldest': {
            'temperature': coldest_day['temperature'],
            'city': coldest_day['city'],
            'date': coldest_day['timestamp'].date()
        }
    }
    
    # 城市排名
    city_ranking = df.groupby('city')['temperature'].mean().sort_values(ascending=False)
    report['city_ranking'] = city_ranking.to_dict()
    
    # 季节分析
    season_stats = df.groupby('season')['temperature'].agg(['mean', 'std']).round(2)
    report['seasonal_analysis'] = season_stats.to_dict()
    
    return report

# 生成报告
weather_report = generate_weather_report(weather_clean)

print("天气数据分析报告:")
print(f"📊 基本统计:")
for key, value in weather_report['basic_stats'].items():
    print(f"    {key}: {value}")

print(f"\n🌡️ 极值记录:")
print(f"    最热: {weather_report['extremes']['hottest']['temperature']:.1f}°C "
      f"({weather_report['extremes']['hottest']['city']}, "
      f"{weather_report['extremes']['hottest']['date']})")
print(f"    最冷: {weather_report['extremes']['coldest']['temperature']:.1f}°C "
      f"({weather_report['extremes']['coldest']['city']}, "
      f"{weather_report['extremes']['coldest']['date']})")

print(f"\n🏙️ 城市温度排名:")
for i, (city, temp) in enumerate(weather_report['city_ranking'].items(), 1):
    print(f"    {i}. {city}: {temp:.2f}°C")

# 15. 最佳实践总结
print("\n15. Pandas最佳实践")
print("-" * 40)

best_practices = [
    "📋 数据探索：使用info()、describe()、head()了解数据",
    "🧹 数据清洗：处理缺失值、异常值、重复值",
    "🔧 类型优化：合理选择数据类型节省内存",
    "🎯 向量化操作：避免循环，使用pandas内置方法",
    "📊 分组聚合：充分利用groupby进行数据分析",
    "⏰ 时间序列：正确处理datetime类型和时间索引",
    "🔗 数据合并：掌握merge、join、concat操作",
    "💾 I/O优化：选择合适的文件格式和读取参数",
    "📈 可视化集成：结合matplotlib进行数据可视化",
    "⚡ 性能监控：关注内存使用和计算效率"
]

print("Pandas开发最佳实践:")
for practice in best_practices:
    print(f"  {practice}")

# 清理临时文件
import os
cleanup_files = ['weather_data.csv', 'weather_data.json', 'weather_analysis.png']
print(f"\n🧹 清理临时文件...")
for file in cleanup_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  已删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

print("\n" + "="*60)
print("Pandas数据分析教程完成！")
print("="*60)

print(f"\n🎯 关键要点:")
print(f"  - Pandas是Python数据分析的核心库")
print(f"  - DataFrame是处理结构化数据的强大工具")
print(f"  - 掌握数据清洗和预处理技巧")
print(f"  - 善用分组聚合进行数据分析")
print(f"  - 时间序列处理是重要技能")
print(f"  - 性能优化对大数据集很重要")
print(f"  - 与其他库的集成扩展了应用范围")
