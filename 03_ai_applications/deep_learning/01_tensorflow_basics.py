#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
深度学习基础教程 - TensorFlow入门

本文件介绍TensorFlow的基础概念和使用方法，包括：
张量操作、自动微分、神经网络构建、模型训练等
"""

# 检查TensorFlow安装
try:
    import tensorflow as tf
    import numpy as np
    import matplotlib.pyplot as plt
    print(f"✅ TensorFlow版本: {tf.__version__}")
    print(f"✅ 支持GPU: {len(tf.config.list_physical_devices('GPU')) > 0}")
except ImportError:
    print("❌ TensorFlow未安装，请运行: pip install tensorflow")
    print("本教程将展示概念，但无法执行实际代码")
    tf = None

print("="*60)
print("TensorFlow深度学习基础教程")
print("="*60)

if tf is not None:
    # 1. 张量基础
    print("\n1. 张量基础")
    print("-" * 40)
    
    # 创建张量
    print("创建张量:")
    
    # 标量
    scalar = tf.constant(42)
    print(f"  标量: {scalar}")
    
    # 向量
    vector = tf.constant([1, 2, 3, 4])
    print(f"  向量: {vector}")
    
    # 矩阵
    matrix = tf.constant([[1, 2], [3, 4]])
    print(f"  矩阵:\n{matrix}")
    
    # 三维张量
    tensor_3d = tf.constant([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    print(f"  三维张量形状: {tensor_3d.shape}")
    
    # 张量属性
    print(f"\n张量属性:")
    print(f"  数据类型: {matrix.dtype}")
    print(f"  形状: {matrix.shape}")
    print(f"  维度: {matrix.ndim}")
    print(f"  元素个数: {tf.size(matrix)}")
    
    # 2. 张量操作
    print("\n2. 张量操作")
    print("-" * 40)
    
    # 创建特殊张量
    zeros = tf.zeros((2, 3))
    ones = tf.ones((2, 3))
    identity = tf.eye(3)
    random_normal = tf.random.normal((2, 3))
    
    print("特殊张量:")
    print(f"  零张量:\n{zeros}")
    print(f"  一张量:\n{ones}")
    print(f"  单位矩阵:\n{identity}")
    
    # 数学运算
    a = tf.constant([[1, 2], [3, 4]], dtype=tf.float32)
    b = tf.constant([[5, 6], [7, 8]], dtype=tf.float32)
    
    print(f"\n数学运算:")
    print(f"  a + b =\n{tf.add(a, b)}")
    print(f"  a * b (元素乘法) =\n{tf.multiply(a, b)}")
    print(f"  a @ b (矩阵乘法) =\n{tf.matmul(a, b)}")
    
    # 形状操作
    x = tf.constant([[1, 2, 3], [4, 5, 6]])
    print(f"\n形状操作:")
    print(f"  原始形状: {x.shape}")
    print(f"  重塑为(3,2):\n{tf.reshape(x, (3, 2))}")
    print(f"  转置:\n{tf.transpose(x)}")
    
    # 3. 变量和自动微分
    print("\n3. 变量和自动微分")
    print("-" * 40)
    
    # 创建变量
    w = tf.Variable(2.0, name='weight')
    b = tf.Variable(1.0, name='bias')
    
    print(f"权重变量: {w}")
    print(f"偏置变量: {b}")
    
    # 定义计算函数
    def compute_loss(x, y):
        """计算简单的均方误差损失"""
        y_pred = w * x + b
        loss = tf.reduce_mean(tf.square(y - y_pred))
        return loss
    
    # 生成示例数据
    x_data = tf.constant([1., 2., 3., 4.])
    y_data = tf.constant([3., 5., 7., 9.])  # y = 2x + 1
    
    # 计算梯度
    with tf.GradientTape() as tape:
        loss = compute_loss(x_data, y_data)
    
    gradients = tape.gradient(loss, [w, b])
    print(f"\n梯度计算:")
    print(f"  损失: {loss:.4f}")
    print(f"  权重梯度: {gradients[0]:.4f}")
    print(f"  偏置梯度: {gradients[1]:.4f}")
    
    # 4. 简单的线性回归
    print("\n4. 简单的线性回归")
    print("-" * 40)
    
    # 重置变量
    w.assign(tf.random.normal((1,)))
    b.assign(tf.random.normal((1,)))
    
    print(f"初始参数: w={w.numpy()[0]:.4f}, b={b.numpy()[0]:.4f}")
    
    # 训练参数
    optimizer = tf.optimizers.SGD(learning_rate=0.01)
    
    losses = []
    for epoch in range(100):
        with tf.GradientTape() as tape:
            loss = compute_loss(x_data, y_data)
        
        gradients = tape.gradient(loss, [w, b])
        optimizer.apply_gradients(zip(gradients, [w, b]))
        
        losses.append(loss.numpy())
        
        if epoch % 20 == 0:
            print(f"  Epoch {epoch}: Loss={loss:.4f}, w={w.numpy()[0]:.4f}, b={b.numpy()[0]:.4f}")
    
    print(f"最终参数: w={w.numpy()[0]:.4f}, b={b.numpy()[0]:.4f}")
    print(f"理论值: w=2.0, b=1.0")
    
    # 5. 神经网络层
    print("\n5. 神经网络层")
    print("-" * 40)
    
    # 密集层
    dense_layer = tf.keras.layers.Dense(units=32, activation='relu')
    
    # 输入数据
    input_data = tf.random.normal((10, 20))  # 批大小10，特征数20
    output = dense_layer(input_data)
    
    print(f"密集层:")
    print(f"  输入形状: {input_data.shape}")
    print(f"  输出形状: {output.shape}")
    print(f"  权重形状: {dense_layer.weights[0].shape}")
    print(f"  偏置形状: {dense_layer.weights[1].shape}")
    
    # 卷积层
    conv_layer = tf.keras.layers.Conv2D(filters=32, kernel_size=3, activation='relu')
    
    # 图像数据 (批大小, 高度, 宽度, 通道数)
    image_data = tf.random.normal((5, 28, 28, 1))
    conv_output = conv_layer(image_data)
    
    print(f"\n卷积层:")
    print(f"  输入形状: {image_data.shape}")
    print(f"  输出形状: {conv_output.shape}")
    
    # 6. 构建完整的神经网络
    print("\n6. 构建完整的神经网络")
    print("-" * 40)
    
    # 方法1: Sequential API
    model_sequential = tf.keras.Sequential([
        tf.keras.layers.Dense(64, activation='relu', input_shape=(10,)),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(32, activation='relu'),
        tf.keras.layers.Dense(1, activation='sigmoid')
    ])
    
    print("Sequential模型:")
    model_sequential.summary()
    
    # 方法2: Functional API
    inputs = tf.keras.Input(shape=(10,))
    x = tf.keras.layers.Dense(64, activation='relu')(inputs)
    x = tf.keras.layers.Dropout(0.5)(x)
    x = tf.keras.layers.Dense(32, activation='relu')(x)
    outputs = tf.keras.layers.Dense(1, activation='sigmoid')(x)
    
    model_functional = tf.keras.Model(inputs=inputs, outputs=outputs)
    
    print(f"\nFunctional模型:")
    print(f"  输入形状: {model_functional.input_shape}")
    print(f"  输出形状: {model_functional.output_shape}")
    
    # 7. 模型编译和训练
    print("\n7. 模型编译和训练")
    print("-" * 40)
    
    # 编译模型
    model_sequential.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    
    # 生成示例数据
    X_train = np.random.random((1000, 10))
    y_train = np.random.randint(0, 2, (1000, 1))
    X_val = np.random.random((200, 10))
    y_val = np.random.randint(0, 2, (200, 1))
    
    print("开始训练模型...")
    
    # 训练模型
    history = model_sequential.fit(
        X_train, y_train,
        batch_size=32,
        epochs=5,
        validation_data=(X_val, y_val),
        verbose=1
    )
    
    print(f"训练完成!")
    print(f"最终训练准确率: {history.history['accuracy'][-1]:.4f}")
    print(f"最终验证准确率: {history.history['val_accuracy'][-1]:.4f}")
    
    # 8. 模型评估和预测
    print("\n8. 模型评估和预测")
    print("-" * 40)
    
    # 评估模型
    test_loss, test_accuracy = model_sequential.evaluate(X_val, y_val, verbose=0)
    print(f"测试准确率: {test_accuracy:.4f}")
    
    # 预测
    predictions = model_sequential.predict(X_val[:5], verbose=0)
    print(f"前5个预测结果:")
    for i, (pred, true) in enumerate(zip(predictions, y_val[:5])):
        print(f"  样本{i+1}: 预测={pred[0]:.4f}, 真实={true[0]}")
    
    # 9. 自定义训练循环
    print("\n9. 自定义训练循环")
    print("-" * 40)
    
    # 创建简单模型
    class SimpleModel(tf.keras.Model):
        def __init__(self):
            super(SimpleModel, self).__init__()
            self.dense1 = tf.keras.layers.Dense(32, activation='relu')
            self.dense2 = tf.keras.layers.Dense(1, activation='sigmoid')
        
        def call(self, inputs):
            x = self.dense1(inputs)
            return self.dense2(x)
    
    # 实例化模型
    custom_model = SimpleModel()
    
    # 定义损失函数和优化器
    loss_fn = tf.keras.losses.BinaryCrossentropy()
    optimizer = tf.keras.optimizers.Adam()
    
    # 训练指标
    train_loss = tf.keras.metrics.Mean()
    train_accuracy = tf.keras.metrics.BinaryAccuracy()
    
    # 训练步骤
    @tf.function
    def train_step(x, y):
        with tf.GradientTape() as tape:
            predictions = custom_model(x, training=True)
            loss = loss_fn(y, predictions)
        
        gradients = tape.gradient(loss, custom_model.trainable_variables)
        optimizer.apply_gradients(zip(gradients, custom_model.trainable_variables))
        
        train_loss(loss)
        train_accuracy(y, predictions)
    
    # 自定义训练循环
    print("自定义训练循环:")
    EPOCHS = 3
    
    for epoch in range(EPOCHS):
        train_loss.reset_states()
        train_accuracy.reset_states()
        
        for i in range(0, len(X_train), 32):
            batch_x = X_train[i:i+32]
            batch_y = y_train[i:i+32]
            train_step(batch_x, batch_y)
        
        print(f"  Epoch {epoch+1}: Loss={train_loss.result():.4f}, Accuracy={train_accuracy.result():.4f}")
    
    # 10. 保存和加载模型
    print("\n10. 保存和加载模型")
    print("-" * 40)
    
    # 保存整个模型
    model_sequential.save('my_model.h5')
    print("✅ 模型已保存为 my_model.h5")
    
    # 保存权重
    model_sequential.save_weights('model_weights.h5')
    print("✅ 权重已保存为 model_weights.h5")
    
    # 加载模型
    loaded_model = tf.keras.models.load_model('my_model.h5')
    print("✅ 模型已加载")
    
    # 验证加载的模型
    original_pred = model_sequential.predict(X_val[:1], verbose=0)
    loaded_pred = loaded_model.predict(X_val[:1], verbose=0)
    
    print(f"原模型预测: {original_pred[0][0]:.6f}")
    print(f"加载模型预测: {loaded_pred[0][0]:.6f}")
    print(f"预测一致: {np.allclose(original_pred, loaded_pred)}")
    
else:
    # TensorFlow未安装时的概念介绍
    print("\n💡 TensorFlow概念介绍")
    print("-" * 40)
    
    concepts = {
        "张量 (Tensor)": "多维数组，深度学习的基本数据结构",
        "计算图": "定义计算操作的有向图，支持自动微分",
        "自动微分": "自动计算梯度，是深度学习训练的核心",
        "Keras": "高级API，简化神经网络的构建和训练",
        "层 (Layer)": "神经网络的基本构建块",
        "模型 (Model)": "层的组合，定义完整的神经网络",
        "优化器": "更新模型参数的算法（如Adam、SGD）",
        "损失函数": "衡量预测与真实值差异的函数"
    }
    
    for concept, description in concepts.items():
        print(f"  {concept}: {description}")

# 11. 实际应用示例代码模板
print("\n11. 实际应用示例")
print("-" * 40)

# MNIST手写数字识别示例（概念代码）
mnist_example = """
# MNIST手写数字识别完整示例
import tensorflow as tf

# 1. 加载数据
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# 2. 数据预处理
x_train = x_train.reshape(60000, 784).astype('float32') / 255
x_test = x_test.reshape(10000, 784).astype('float32') / 255
y_train = tf.keras.utils.to_categorical(y_train, 10)
y_test = tf.keras.utils.to_categorical(y_test, 10)

# 3. 构建模型
model = tf.keras.Sequential([
    tf.keras.layers.Dense(128, activation='relu', input_shape=(784,)),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10, activation='softmax')
])

# 4. 编译模型
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# 5. 训练模型
model.fit(x_train, y_train,
          batch_size=128,
          epochs=10,
          validation_split=0.1)

# 6. 评估模型
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f'测试准确率: {test_acc:.4f}')
"""

print("MNIST手写数字识别示例代码:")
print(mnist_example)

# CNN图像分类示例（概念代码）
cnn_example = """
# CNN图像分类示例
model = tf.keras.Sequential([
    # 卷积层
    tf.keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    tf.keras.layers.MaxPooling2D((2, 2)),
    tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
    tf.keras.layers.MaxPooling2D((2, 2)),
    tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
    
    # 全连接层
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dense(10, activation='softmax')
])
"""

print(f"\nCNN图像分类示例代码:")
print(cnn_example)

# 12. 学习资源和下一步
print("\n12. 学习资源和下一步")
print("-" * 40)

resources = [
    "📚 官方教程: tensorflow.org/tutorials",
    "🎓 深度学习课程: deeplearning.ai",
    "📖 经典书籍: 《深度学习》- Ian Goodfellow",
    "💻 实践项目: Kaggle竞赛",
    "🌟 开源项目: TensorFlow Models Zoo",
    "📺 视频教程: TensorFlow YouTube频道"
]

print("推荐学习资源:")
for resource in resources:
    print(f"  {resource}")

next_steps = [
    "掌握卷积神经网络(CNN)用于图像处理",
    "学习循环神经网络(RNN/LSTM)用于序列数据",
    "了解Transformer架构和注意力机制",
    "实践生成对抗网络(GAN)",
    "探索强化学习应用",
    "学习模型部署和优化技术"
]

print(f"\n下一步学习方向:")
for i, step in enumerate(next_steps, 1):
    print(f"  {i}. {step}")

# 清理文件
if tf is not None:
    import os
    cleanup_files = ['my_model.h5', 'model_weights.h5']
    print(f"\n🧹 清理临时文件...")
    for file in cleanup_files:
        try:
            if os.path.exists(file):
                os.remove(file)
                print(f"  已删除: {file}")
        except Exception as e:
            print(f"  删除失败 {file}: {e}")

print("\n" + "="*60)
print("TensorFlow基础教程完成！")
print("="*60)

print("\n🎯 关键要点:")
print("  - 张量是深度学习的基本数据结构")
print("  - 自动微分使得梯度计算变得简单")
print("  - Keras API大大简化了模型构建")
print("  - 实践是掌握深度学习的最佳方式")
print("  - 从简单模型开始，逐步增加复杂度")
