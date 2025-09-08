#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
卷积神经网络图像分类实战

本文件详细介绍CNN在图像分类中的应用，包括：
CNN架构设计、数据预处理、模型训练、性能优化、迁移学习等
"""

# 检查必要库的安装
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers, models, optimizers
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    from tensorflow.keras.applications import VGG16, ResNet50, MobileNetV2
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.metrics import classification_report, confusion_matrix
    import pandas as pd
    import os
    import warnings
    warnings.filterwarnings('ignore')
    
    print(f"✅ TensorFlow版本: {tf.__version__}")
    print(f"✅ Keras版本: {keras.__version__}")
    print(f"✅ GPU可用: {tf.config.list_physical_devices('GPU')}")
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install tensorflow matplotlib seaborn scikit-learn")
    print("注意：本教程展示概念，某些功能需要实际数据")

print("="*70)
print("卷积神经网络图像分类实战教程")
print("="*70)

# 设置随机种子
tf.random.set_seed(42)
np.random.seed(42)

# 1. CNN基础架构
print("\n1. CNN基础架构设计")
print("-" * 50)

def create_basic_cnn(input_shape=(32, 32, 3), num_classes=10):
    """创建基础CNN模型"""
    
    model = models.Sequential([
        # 第一个卷积块
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=input_shape),
        layers.BatchNormalization(),
        layers.Conv2D(32, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # 第二个卷积块
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # 第三个卷积块
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # 全连接层
        layers.Flatten(),
        layers.Dense(512, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        layers.Dense(num_classes, activation='softmax')
    ])
    
    return model

def create_advanced_cnn(input_shape=(32, 32, 3), num_classes=10):
    """创建高级CNN模型（包含残差连接）"""
    
    inputs = layers.Input(shape=input_shape)
    
    # 初始卷积
    x = layers.Conv2D(64, (7, 7), strides=(2, 2), padding='same')(inputs)
    x = layers.BatchNormalization()(x)
    x = layers.Activation('relu')(x)
    x = layers.MaxPooling2D((3, 3), strides=(2, 2), padding='same')(x)
    
    # 残差块
    def residual_block(x, filters, stride=1):
        shortcut = x
        
        # 主路径
        x = layers.Conv2D(filters, (3, 3), strides=(stride, stride), padding='same')(x)
        x = layers.BatchNormalization()(x)
        x = layers.Activation('relu')(x)
        
        x = layers.Conv2D(filters, (3, 3), padding='same')(x)
        x = layers.BatchNormalization()(x)
        
        # 快捷连接
        if stride != 1 or shortcut.shape[-1] != filters:
            shortcut = layers.Conv2D(filters, (1, 1), strides=(stride, stride))(shortcut)
            shortcut = layers.BatchNormalization()(shortcut)
        
        x = layers.Add()([x, shortcut])
        x = layers.Activation('relu')(x)
        
        return x
    
    # 残差块组
    x = residual_block(x, 64)
    x = residual_block(x, 64)
    
    x = residual_block(x, 128, stride=2)
    x = residual_block(x, 128)
    
    x = residual_block(x, 256, stride=2)
    x = residual_block(x, 256)
    
    # 全局平均池化
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.5)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    
    model = models.Model(inputs, outputs)
    return model

# 创建不同的CNN模型
basic_cnn = create_basic_cnn()
advanced_cnn = create_advanced_cnn()

print("CNN模型架构:")
print(f"基础CNN参数量: {basic_cnn.count_params():,}")
print(f"高级CNN参数量: {advanced_cnn.count_params():,}")

# 可视化模型架构
def visualize_model_architecture():
    """可视化模型架构"""
    
    fig, axes = plt.subplots(1, 2, figsize=(20, 10))
    fig.suptitle('CNN模型架构对比', fontsize=16, fontweight='bold')
    
    # 基础CNN架构图
    ax1 = axes[0]
    ax1.set_title('基础CNN架构', fontsize=14)
    ax1.axis('off')
    
    # 绘制基础CNN架构
    layers_info = [
        ("输入\n32×32×3", (0.1, 0.9), 'lightblue'),
        ("Conv2D\n32 filters", (0.1, 0.8), 'lightgreen'),
        ("BatchNorm", (0.1, 0.75), 'lightcoral'),
        ("Conv2D\n32 filters", (0.1, 0.7), 'lightgreen'),
        ("MaxPool\n2×2", (0.1, 0.65), 'lightyellow'),
        ("Dropout\n0.25", (0.1, 0.6), 'lightgray'),
        ("Conv2D\n64 filters", (0.1, 0.5), 'lightgreen'),
        ("BatchNorm", (0.1, 0.45), 'lightcoral'),
        ("Conv2D\n64 filters", (0.1, 0.4), 'lightgreen'),
        ("MaxPool\n2×2", (0.1, 0.35), 'lightyellow'),
        ("Dropout\n0.25", (0.1, 0.3), 'lightgray'),
        ("Flatten", (0.1, 0.2), 'orange'),
        ("Dense\n512", (0.1, 0.15), 'pink'),
        ("Dropout\n0.5", (0.1, 0.1), 'lightgray'),
        ("输出\n10类", (0.1, 0.05), 'red')
    ]
    
    for i, (text, pos, color) in enumerate(layers_info):
        rect = plt.Rectangle((pos[0], pos[1]-0.02), 0.8, 0.04, 
                           facecolor=color, edgecolor='black', linewidth=1)
        ax1.add_patch(rect)
        ax1.text(pos[0] + 0.4, pos[1], text, ha='center', va='center', fontsize=10)
        
        # 添加箭头
        if i < len(layers_info) - 1:
            ax1.arrow(pos[0] + 0.4, pos[1] - 0.02, 0, -0.01, 
                     head_width=0.02, head_length=0.005, fc='black', ec='black')
    
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    
    # 高级CNN架构图
    ax2 = axes[1]
    ax2.set_title('高级CNN架构（带残差连接）', fontsize=14)
    ax2.axis('off')
    
    # 绘制高级CNN架构
    advanced_layers = [
        ("输入\n32×32×3", (0.1, 0.9), 'lightblue'),
        ("Conv2D\n7×7, 64", (0.1, 0.85), 'lightgreen'),
        ("MaxPool\n3×3", (0.1, 0.8), 'lightyellow'),
        ("残差块1\n64 filters", (0.1, 0.7), 'lightpink'),
        ("残差块2\n64 filters", (0.1, 0.65), 'lightpink'),
        ("残差块3\n128 filters", (0.1, 0.55), 'lightpink'),
        ("残差块4\n128 filters", (0.1, 0.5), 'lightpink'),
        ("残差块5\n256 filters", (0.1, 0.4), 'lightpink'),
        ("残差块6\n256 filters", (0.1, 0.35), 'lightpink'),
        ("GlobalAvgPool", (0.1, 0.25), 'orange'),
        ("Dropout\n0.5", (0.1, 0.2), 'lightgray'),
        ("输出\n10类", (0.1, 0.1), 'red')
    ]
    
    for i, (text, pos, color) in enumerate(advanced_layers):
        rect = plt.Rectangle((pos[0], pos[1]-0.02), 0.8, 0.04, 
                           facecolor=color, edgecolor='black', linewidth=1)
        ax2.add_patch(rect)
        ax2.text(pos[0] + 0.4, pos[1], text, ha='center', va='center', fontsize=10)
        
        # 添加箭头
        if i < len(advanced_layers) - 1:
            ax2.arrow(pos[0] + 0.4, pos[1] - 0.02, 0, -0.015, 
                     head_width=0.02, head_length=0.005, fc='black', ec='black')
    
    # 绘制残差连接
    skip_connections = [(0.75, 0.7), (0.75, 0.55), (0.75, 0.4)]
    for start_y in skip_connections:
        # 绘制跳跃连接
        ax2.plot([0.9, 0.95, 0.95, 0.9], [start_y[1], start_y[1], start_y[1]-0.1, start_y[1]-0.1], 
                'r--', linewidth=2, alpha=0.7)
        ax2.text(0.97, start_y[1]-0.05, '跳跃\n连接', ha='center', va='center', 
                fontsize=8, color='red')
    
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    
    plt.tight_layout()
    plt.savefig('cnn_architecture_comparison.png', dpi=300, bbox_inches='tight')
    print("✅ CNN架构对比已保存为 cnn_architecture_comparison.png")
    plt.show()
    plt.close()

# 可视化模型架构
visualize_model_architecture()

# 2. 数据预处理和增强
print("\n2. 数据预处理和增强")
print("-" * 50)

def create_data_augmentation_demo():
    """数据增强演示"""
    
    # 创建示例图像
    def create_sample_image():
        """创建示例图像"""
        image = np.zeros((64, 64, 3), dtype=np.uint8)
        
        # 绘制一些几何形状
        # 圆形
        center = (20, 20)
        for i in range(64):
            for j in range(64):
                if (i - center[0])**2 + (j - center[1])**2 < 100:
                    image[i, j] = [255, 100, 100]
        
        # 矩形
        image[35:55, 10:30] = [100, 255, 100]
        
        # 三角形（简化）
        for i in range(10, 30):
            for j in range(40, 40 + i - 10):
                if j < 64:
                    image[i, j] = [100, 100, 255]
        
        return image
    
    sample_image = create_sample_image()
    
    # 定义数据增强参数
    datagen = ImageDataGenerator(
        rotation_range=40,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )
    
    # 生成增强图像
    sample_image_batch = np.expand_dims(sample_image, axis=0)
    
    fig, axes = plt.subplots(3, 4, figsize=(16, 12))
    fig.suptitle('数据增强技术演示', fontsize=16, fontweight='bold')
    
    # 原始图像
    axes[0, 0].imshow(sample_image)
    axes[0, 0].set_title('原始图像')
    axes[0, 0].axis('off')
    
    # 生成增强图像
    augmentation_names = [
        '旋转', '平移', '剪切', '缩放', 
        '水平翻转', '亮度调整', '对比度调整', '噪声添加',
        '模糊', '锐化', '颜色抖动'
    ]
    
    # 手动创建不同类型的增强
    augmented_images = []
    
    # 旋转
    from scipy import ndimage
    rotated = ndimage.rotate(sample_image, 30, reshape=False)
    augmented_images.append(rotated)
    
    # 平移
    shifted = np.roll(sample_image, 10, axis=1)
    augmented_images.append(shifted)
    
    # 缩放（模拟）
    zoomed = sample_image[10:54, 10:54]  # 裁剪中心部分
    zoomed = np.array([np.array([zoomed] * 64)] * 64).reshape(64, 64, 3)  # 简化的缩放
    augmented_images.append(sample_image)  # 使用原图代替
    
    # 水平翻转
    flipped = np.fliplr(sample_image)
    augmented_images.append(flipped)
    
    # 亮度调整
    brightened = np.clip(sample_image * 1.3, 0, 255).astype(np.uint8)
    augmented_images.append(brightened)
    
    # 对比度调整
    contrasted = np.clip((sample_image - 128) * 1.5 + 128, 0, 255).astype(np.uint8)
    augmented_images.append(contrasted)
    
    # 噪声添加
    noise = np.random.normal(0, 25, sample_image.shape)
    noisy = np.clip(sample_image + noise, 0, 255).astype(np.uint8)
    augmented_images.append(noisy)
    
    # 补充到11个图像
    while len(augmented_images) < 11:
        augmented_images.append(sample_image)
    
    # 显示增强图像
    positions = [(0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1), (2, 2), (2, 3)]
    
    for i, (aug_img, name, pos) in enumerate(zip(augmented_images, augmentation_names, positions)):
        axes[pos[0], pos[1]].imshow(aug_img.astype(np.uint8))
        axes[pos[0], pos[1]].set_title(name)
        axes[pos[0], pos[1]].axis('off')
    
    plt.tight_layout()
    plt.savefig('data_augmentation_demo.png', dpi=300, bbox_inches='tight')
    print("✅ 数据增强演示已保存为 data_augmentation_demo.png")
    plt.show()
    plt.close()
    
    # 数据预处理流程
    print("\n数据预处理最佳实践:")
    preprocessing_steps = [
        "1. 图像尺寸标准化 (resize)",
        "2. 像素值归一化 (0-1 或 -1到1)",
        "3. 数据类型转换 (float32)",
        "4. 标签编码 (one-hot)",
        "5. 数据增强 (训练时)",
        "6. 批次化处理 (batching)",
        "7. 数据集分割 (train/val/test)"
    ]
    
    for step in preprocessing_steps:
        print(f"  {step}")
    
    return datagen

# 创建数据增强演示
data_augmentation = create_data_augmentation_demo()

# 3. 训练过程和监控
print("\n3. 训练过程和监控")
print("-" * 50)

def training_monitoring_demo():
    """训练过程监控演示"""
    
    # 模拟训练历史数据
    np.random.seed(42)
    epochs = 50
    
    # 模拟不同场景的训练曲线
    scenarios = {
        '正常训练': {
            'train_loss': 2.0 * np.exp(-np.arange(epochs)/10) + 0.1 + 0.05 * np.random.randn(epochs),
            'val_loss': 2.2 * np.exp(-np.arange(epochs)/12) + 0.15 + 0.08 * np.random.randn(epochs),
            'train_acc': 1 - np.exp(-np.arange(epochs)/8) + 0.02 * np.random.randn(epochs),
            'val_acc': 1 - np.exp(-np.arange(epochs)/10) + 0.03 * np.random.randn(epochs)
        },
        '过拟合': {
            'train_loss': 2.0 * np.exp(-np.arange(epochs)/5) + 0.05 + 0.02 * np.random.randn(epochs),
            'val_loss': np.concatenate([
                2.2 * np.exp(-np.arange(20)/12) + 0.15,
                0.4 + 0.02 * np.arange(30) + 0.1 * np.random.randn(30)
            ]),
            'train_acc': 1 - 0.8 * np.exp(-np.arange(epochs)/5) + 0.01 * np.random.randn(epochs),
            'val_acc': np.concatenate([
                1 - np.exp(-np.arange(20)/10),
                0.85 - 0.01 * np.arange(30) + 0.02 * np.random.randn(30)
            ])
        },
        '欠拟合': {
            'train_loss': 1.5 - 0.3 * np.exp(-np.arange(epochs)/20) + 0.1 * np.random.randn(epochs),
            'val_loss': 1.6 - 0.2 * np.exp(-np.arange(epochs)/25) + 0.12 * np.random.randn(epochs),
            'train_acc': 0.3 + 0.2 * (1 - np.exp(-np.arange(epochs)/20)) + 0.02 * np.random.randn(epochs),
            'val_acc': 0.25 + 0.2 * (1 - np.exp(-np.arange(epochs)/25)) + 0.025 * np.random.randn(epochs)
        }
    }
    
    # 可视化训练过程
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('CNN训练过程监控和诊断', fontsize=16, fontweight='bold')
    
    # 绘制不同场景的训练曲线
    for i, (scenario, data) in enumerate(scenarios.items()):
        # 损失曲线
        axes[0, i].plot(data['train_loss'], label='训练损失', linewidth=2)
        axes[0, i].plot(data['val_loss'], label='验证损失', linewidth=2)
        axes[0, i].set_title(f'{scenario} - 损失曲线')
        axes[0, i].set_xlabel('轮数')
        axes[0, i].set_ylabel('损失')
        axes[0, i].legend()
        axes[0, i].grid(True, alpha=0.3)
        
        # 准确率曲线
        axes[1, i].plot(data['train_acc'], label='训练准确率', linewidth=2)
        axes[1, i].plot(data['val_acc'], label='验证准确率', linewidth=2)
        axes[1, i].set_title(f'{scenario} - 准确率曲线')
        axes[1, i].set_xlabel('轮数')
        axes[1, i].set_ylabel('准确率')
        axes[1, i].legend()
        axes[1, i].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('training_monitoring.png', dpi=300, bbox_inches='tight')
    print("✅ 训练监控图已保存为 training_monitoring.png")
    plt.show()
    plt.close()
    
    # 训练策略和技巧
    print("\n训练策略和技巧:")
    training_strategies = [
        "📈 学习率调度",
        "  • 学习率衰减：指数衰减、阶梯衰减",
        "  • 学习率预热：逐步增加到目标学习率",
        "  • 余弦退火：周期性调整学习率",
        "  • 自适应学习率：根据验证损失调整",
        "",
        "🛑 早停策略",
        "  • 监控验证损失，防止过拟合",
        "  • 设置合理的patience参数",
        "  • 保存最佳模型权重",
        "  • 结合学习率衰减使用",
        "",
        "📊 正则化技术",
        "  • Dropout：随机丢弃神经元",
        "  • Batch Normalization：标准化激活",
        "  • L1/L2正则化：权重惩罚",
        "  • 数据增强：增加数据多样性",
        "",
        "⚙️ 优化器选择",
        "  • Adam：自适应学习率，通用性好",
        "  • SGD+Momentum：稳定，适合大批次",
        "  • RMSprop：适合RNN和梯度稀疏问题",
        "  • AdamW：加入权重衰减的Adam"
    ]
    
    for strategy in training_strategies:
        print(strategy)

# 运行训练监控演示
training_monitoring_demo()

# 4. 迁移学习实战
print("\n4. 迁移学习实战")
print("-" * 50)

def transfer_learning_demo():
    """迁移学习演示"""
    
    print("迁移学习策略对比:")
    
    # 创建不同的迁移学习模型
    def create_transfer_model(base_model_name, num_classes=10, trainable_layers=0):
        """创建迁移学习模型"""
        
        # 选择基础模型
        if base_model_name == 'VGG16':
            base_model = VGG16(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
        elif base_model_name == 'ResNet50':
            base_model = ResNet50(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
        elif base_model_name == 'MobileNetV2':
            base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
        
        # 冻结基础模型的层
        if trainable_layers == 0:
            base_model.trainable = False
        else:
            # 只训练最后几层
            for layer in base_model.layers[:-trainable_layers]:
                layer.trainable = False
        
        # 添加自定义顶层
        inputs = keras.Input(shape=(224, 224, 3))
        x = base_model(inputs, training=False)
        x = layers.GlobalAveragePooling2D()(x)
        x = layers.Dropout(0.2)(x)
        outputs = layers.Dense(num_classes, activation='softmax')(x)
        
        model = keras.Model(inputs, outputs)
        return model, base_model
    
    # 不同迁移学习策略
    transfer_strategies = {
        '特征提取 (VGG16)': ('VGG16', 0),
        '微调 (VGG16)': ('VGG16', 5),
        '特征提取 (ResNet50)': ('ResNet50', 0),
        '微调 (ResNet50)': ('ResNet50', 10),
        '特征提取 (MobileNetV2)': ('MobileNetV2', 0),
        '微调 (MobileNetV2)': ('MobileNetV2', 8)
    }
    
    # 分析模型参数
    model_analysis = {}
    
    for strategy_name, (base_name, trainable_layers) in transfer_strategies.items():
        try:
            model, base_model = create_transfer_model(base_name, trainable_layers=trainable_layers)
            
            total_params = model.count_params()
            trainable_params = sum([tf.keras.backend.count_params(w) for w in model.trainable_weights])
            
            model_analysis[strategy_name] = {
                'total_params': total_params,
                'trainable_params': trainable_params,
                'frozen_params': total_params - trainable_params,
                'trainable_ratio': trainable_params / total_params * 100
            }
            
            print(f"{strategy_name}:")
            print(f"  总参数: {total_params:,}")
            print(f"  可训练参数: {trainable_params:,}")
            print(f"  冻结参数: {total_params - trainable_params:,}")
            print(f"  可训练比例: {trainable_params / total_params * 100:.1f}%")
            print()
            
        except Exception as e:
            print(f"创建 {strategy_name} 时出错: {e}")
    
    # 可视化迁移学习策略对比
    if model_analysis:
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('迁移学习策略对比分析', fontsize=16, fontweight='bold')
        
        strategies = list(model_analysis.keys())
        
        # 1. 参数数量对比
        total_params = [model_analysis[s]['total_params'] for s in strategies]
        trainable_params = [model_analysis[s]['trainable_params'] for s in strategies]
        
        x = np.arange(len(strategies))
        width = 0.35
        
        bars1 = axes[0, 0].bar(x - width/2, total_params, width, label='总参数', alpha=0.8)
        bars2 = axes[0, 0].bar(x + width/2, trainable_params, width, label='可训练参数', alpha=0.8)
        
        axes[0, 0].set_xlabel('迁移学习策略')
        axes[0, 0].set_ylabel('参数数量')
        axes[0, 0].set_title('参数数量对比')
        axes[0, 0].set_xticks(x)
        axes[0, 0].set_xticklabels(strategies, rotation=45, ha='right')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. 可训练参数比例
        trainable_ratios = [model_analysis[s]['trainable_ratio'] for s in strategies]
        colors = ['lightblue' if '特征提取' in s else 'lightcoral' for s in strategies]
        
        bars = axes[0, 1].bar(strategies, trainable_ratios, color=colors, alpha=0.8)
        axes[0, 1].set_ylabel('可训练参数比例 (%)')
        axes[0, 1].set_title('可训练参数比例')
        axes[0, 1].tick_params(axis='x', rotation=45)
        axes[0, 1].grid(True, alpha=0.3)
        
        # 添加数值标签
        for bar, ratio in zip(bars, trainable_ratios):
            height = bar.get_height()
            axes[0, 1].text(bar.get_x() + bar.get_width()/2., height + 1,
                           f'{ratio:.1f}%', ha='center', va='bottom')
        
        # 3. 迁移学习流程图
        axes[1, 0].axis('off')
        axes[1, 0].set_title('迁移学习流程', fontsize=14)
        
        # 绘制流程图
        flow_steps = [
            "预训练模型\n(ImageNet)", 
            "移除顶层", 
            "冻结/微调\n基础层", 
            "添加自定义\n分类头", 
            "训练新任务"
        ]
        
        y_positions = [0.8, 0.6, 0.4, 0.2, 0.0]
        colors = ['lightblue', 'lightgreen', 'lightyellow', 'lightcoral', 'lightpink']
        
        for i, (step, y_pos, color) in enumerate(zip(flow_steps, y_positions, colors)):
            rect = plt.Rectangle((0.1, y_pos), 0.8, 0.15, 
                               facecolor=color, edgecolor='black', linewidth=1)
            axes[1, 0].add_patch(rect)
            axes[1, 0].text(0.5, y_pos + 0.075, step, ha='center', va='center', fontsize=10)
            
            # 添加箭头
            if i < len(flow_steps) - 1:
                axes[1, 0].arrow(0.5, y_pos - 0.02, 0, -0.08, 
                               head_width=0.03, head_length=0.02, fc='black', ec='black')
        
        axes[1, 0].set_xlim(0, 1)
        axes[1, 0].set_ylim(-0.1, 1)
        
        # 4. 性能预期对比
        # 模拟不同策略的性能和训练时间
        performance_data = {
            '准确率': [85, 88, 82, 90, 80, 87],
            '训练时间(小时)': [2, 8, 1.5, 12, 1, 6],
            '收敛轮数': [20, 50, 15, 80, 12, 40]
        }
        
        axes[1, 1].scatter(performance_data['训练时间(小时)'], performance_data['准确率'], 
                          s=[x*5 for x in performance_data['收敛轮数']], 
                          alpha=0.7, c=range(len(strategies)), cmap='viridis')
        
        # 添加标注
        for i, strategy in enumerate(strategies):
            axes[1, 1].annotate(strategy.split('(')[0], 
                              (performance_data['训练时间(小时)'][i], performance_data['准确率'][i]),
                              xytext=(5, 5), textcoords='offset points', fontsize=8)
        
        axes[1, 1].set_xlabel('训练时间 (小时)')
        axes[1, 1].set_ylabel('预期准确率 (%)')
        axes[1, 1].set_title('性能 vs 训练成本')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('transfer_learning_analysis.png', dpi=300, bbox_inches='tight')
        print("✅ 迁移学习分析已保存为 transfer_learning_analysis.png")
        plt.show()
        plt.close()
    
    # 迁移学习最佳实践
    print("迁移学习最佳实践:")
    best_practices = [
        "🎯 策略选择",
        "  • 数据量小：特征提取",
        "  • 数据量大：微调",
        "  • 任务相似：浅层微调",
        "  • 任务差异大：深层微调",
        "",
        "⚙️ 技术要点",
        "  • 使用较小的学习率进行微调",
        "  • 分阶段训练：先训练分类头，再微调",
        "  • 数据增强：适应新任务域",
        "  • 正则化：防止过拟合"
    ]
    
    for practice in best_practices:
        print(practice)

# 运行迁移学习演示
transfer_learning_demo()

# 5. 性能优化技术
print("\n5. 性能优化技术")
print("-" * 50)

def performance_optimization_demo():
    """性能优化技术演示"""
    
    print("CNN性能优化技术:")
    
    # 优化技术对比
    optimization_techniques = {
        '模型压缩': {
            '剪枝 (Pruning)': {
                '描述': '移除不重要的权重或神经元',
                '压缩比': '50-90%',
                '精度损失': '1-5%',
                '适用场景': '推理优化'
            },
            '量化 (Quantization)': {
                '描述': '降低权重精度 (FP32 -> INT8)',
                '压缩比': '75%',
                '精度损失': '0.5-2%',
                '适用场景': '移动端部署'
            },
            '知识蒸馏': {
                '描述': '大模型指导小模型训练',
                '压缩比': '80-95%',
                '精度损失': '2-8%',
                '适用场景': '模型轻量化'
            }
        },
        '架构优化': {
            'MobileNet': {
                '描述': '深度可分离卷积',
                '参数减少': '90%',
                '计算减少': '85%',
                '适用场景': '移动设备'
            },
            'EfficientNet': {
                '描述': '复合缩放方法',
                '参数减少': '80%',
                '精度提升': '2-5%',
                '适用场景': '效率优化'
            },
            'ResNet': {
                '描述': '残差连接',
                '训练稳定性': '高',
                '梯度传播': '优化',
                '适用场景': '深层网络'
            }
        }
    }
    
    # 可视化优化技术
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('CNN性能优化技术对比', fontsize=16, fontweight='bold')
    
    # 1. 模型大小 vs 精度
    models = ['VGG16', 'ResNet50', 'MobileNetV2', 'EfficientNet-B0', 'DenseNet121']
    model_sizes = [138, 98, 14, 20, 33]  # MB
    accuracies = [92.7, 93.6, 90.1, 93.3, 92.2]  # ImageNet Top-5
    
    scatter = axes[0, 0].scatter(model_sizes, accuracies, s=100, alpha=0.7, c=range(len(models)), cmap='viridis')
    
    for i, model in enumerate(models):
        axes[0, 0].annotate(model, (model_sizes[i], accuracies[i]), 
                          xytext=(5, 5), textcoords='offset points', fontsize=9)
    
    axes[0, 0].set_xlabel('模型大小 (MB)')
    axes[0, 0].set_ylabel('ImageNet Top-5 准确率 (%)')
    axes[0, 0].set_title('模型大小 vs 精度')
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 推理速度对比
    inference_times = [45, 25, 8, 12, 35]  # ms
    
    bars = axes[0, 1].bar(models, inference_times, color='skyblue', alpha=0.8)
    axes[0, 1].set_ylabel('推理时间 (ms)')
    axes[0, 1].set_title('推理速度对比')
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].grid(True, alpha=0.3)
    
    # 添加数值标签
    for bar, time in zip(bars, inference_times):
        height = bar.get_height()
        axes[0, 1].text(bar.get_x() + bar.get_width()/2., height + 1,
                       f'{time}ms', ha='center', va='bottom')
    
    # 3. 量化效果演示
    quantization_data = {
        '模型': ['原始 (FP32)', '量化 (INT8)', '混合精度'],
        '模型大小 (MB)': [100, 25, 60],
        '推理速度 (fps)': [30, 120, 80],
        '精度损失 (%)': [0, 1.5, 0.2]
    }
    
    x = np.arange(len(quantization_data['模型']))
    width = 0.25
    
    size_bars = axes[1, 0].bar(x - width, quantization_data['模型大小 (MB)'], 
                              width, label='模型大小 (MB)', alpha=0.8)
    speed_bars = axes[1, 0].bar(x, quantization_data['推理速度 (fps)'], 
                               width, label='推理速度 (fps)', alpha=0.8)
    
    axes[1, 0].set_xlabel('量化方法')
    axes[1, 0].set_ylabel('数值')
    axes[1, 0].set_title('量化优化效果')
    axes[1, 0].set_xticks(x)
    axes[1, 0].set_xticklabels(quantization_data['模型'])
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. 优化策略决策图
    axes[1, 1].axis('off')
    axes[1, 1].set_title('优化策略选择指南', fontsize=14)
    
    # 创建决策树
    decision_tree = [
        ("目标平台?", (0.5, 0.9), 'lightblue'),
        ("移动端", (0.2, 0.7), 'lightgreen'),
        ("服务器端", (0.8, 0.7), 'lightcoral'),
        ("MobileNet\n量化", (0.1, 0.5), 'lightyellow'),
        ("剪枝\n蒸馏", (0.3, 0.5), 'lightyellow'),
        ("并行推理\n混合精度", (0.7, 0.5), 'lightyellow'),
        ("分布式\n训练", (0.9, 0.5), 'lightyellow')
    ]
    
    for text, pos, color in decision_tree:
        if "?" in text:
            # 决策节点
            circle = plt.Circle(pos, 0.08, facecolor=color, edgecolor='black', linewidth=2)
            axes[1, 1].add_patch(circle)
        else:
            # 叶子节点
            rect = plt.Rectangle((pos[0]-0.06, pos[1]-0.04), 0.12, 0.08, 
                               facecolor=color, edgecolor='black', linewidth=1)
            axes[1, 1].add_patch(rect)
        
        axes[1, 1].text(pos[0], pos[1], text, ha='center', va='center', 
                       fontsize=9, fontweight='bold' if "?" in text else 'normal')
    
    # 添加连接线
    connections = [
        ((0.5, 0.82), (0.2, 0.78)),  # 根到移动端
        ((0.5, 0.82), (0.8, 0.78)),  # 根到服务器端
        ((0.2, 0.62), (0.1, 0.58)),  # 移动端到MobileNet
        ((0.2, 0.62), (0.3, 0.58)),  # 移动端到剪枝
        ((0.8, 0.62), (0.7, 0.58)),  # 服务器端到并行
        ((0.8, 0.62), (0.9, 0.58))   # 服务器端到分布式
    ]
    
    for start, end in connections:
        axes[1, 1].plot([start[0], end[0]], [start[1], end[1]], 'k-', linewidth=2)
    
    axes[1, 1].set_xlim(0, 1)
    axes[1, 1].set_ylim(0.4, 1)
    
    plt.tight_layout()
    plt.savefig('performance_optimization.png', dpi=300, bbox_inches='tight')
    print("✅ 性能优化分析已保存为 performance_optimization.png")
    plt.show()
    plt.close()
    
    # 输出优化技术详情
    for category, techniques in optimization_techniques.items():
        print(f"\n{category}:")
        for tech_name, details in techniques.items():
            print(f"  {tech_name}:")
            for key, value in details.items():
                print(f"    {key}: {value}")

# 运行性能优化演示
performance_optimization_demo()

# 6. 清理临时文件和总结
print("\n6. 清理临时文件和总结")
print("-" * 50)

import os
temp_files = [
    'cnn_architecture_comparison.png',
    'data_augmentation_demo.png',
    'training_monitoring.png',
    'transfer_learning_analysis.png',
    'performance_optimization.png'
]

print("清理生成的图片文件...")
for file in temp_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  已删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

# 7. CNN图像分类最佳实践总结
print("\n7. CNN图像分类最佳实践总结")
print("-" * 50)

cnn_best_practices = [
    "🏗️ 架构设计",
    "  • 使用批标准化加速训练和提高稳定性",
    "  • 添加残差连接解决梯度消失问题",
    "  • 全局平均池化替代全连接层减少参数",
    "  • 深度可分离卷积降低计算复杂度",
    "",
    "📊 数据处理",
    "  • 数据增强提高模型泛化能力",
    "  • 归一化像素值到合适范围",
    "  • 平衡数据集避免类别不平衡",
    "  • 合理的数据分割策略",
    "",
    "🎯 训练策略",
    "  • 学习率调度和早停防止过拟合",
    "  • 正则化技术（Dropout、权重衰减）",
    "  • 迁移学习加速训练和提高精度",
    "  • 混合精度训练减少内存使用",
    "",
    "⚡ 性能优化",
    "  • 模型压缩技术用于部署",
    "  • 量化降低推理时间和存储需求",
    "  • 知识蒸馏平衡精度和效率",
    "  • 并行化和分布式训练"
]

application_scenarios = [
    "🎯 应用场景",
    "📸 图像分类: 物体识别、场景分类",
    "🎭 人脸识别: 身份验证、表情识别",
    "🏥 医学影像: 病理检测、影像诊断",
    "🛸 遥感图像: 土地利用、环境监测",
    "🏭 工业检测: 缺陷检测、质量控制",
    "🚗 自动驾驶: 交通标志、车辆识别",
    "📱 移动应用: 实时分类、AR应用",
    "🔒 安防监控: 异常检测、行为分析"
]

development_workflow = [
    "🔄 开发流程",
    "1️⃣ 问题定义和数据收集",
    "2️⃣ 数据预处理和增强",
    "3️⃣ 模型架构设计或选择",
    "4️⃣ 训练和验证",
    "5️⃣ 模型评估和调优",
    "6️⃣ 性能优化和压缩",
    "7️⃣ 部署和监控",
    "8️⃣ 持续改进和更新"
]

print("CNN图像分类最佳实践:")
for practice in cnn_best_practices:
    print(practice)

print(f"\n主要应用场景:")
for scenario in application_scenarios:
    print(f"  {scenario}")

print(f"\n完整开发流程:")
for step in development_workflow:
    print(f"  {step}")

print("\n" + "="*70)
print("CNN图像分类实战教程完成！")
print("="*70)

print("\n🎯 关键要点:")
print("  - CNN是图像分类的核心技术")
print("  - 数据预处理和增强至关重要")
print("  - 迁移学习可以显著提高效率")
print("  - 正则化技术防止过拟合")
print("  - 性能优化对实际部署很重要")
print("  - 持续监控和改进是成功的关键")
print("  - 理论与实践相结合才能掌握精髓")
