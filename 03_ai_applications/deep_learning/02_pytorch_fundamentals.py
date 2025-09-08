#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
深度学习基础教程 - PyTorch入门

本文件介绍PyTorch的基础概念和使用方法，包括：
张量操作、自动梯度、神经网络构建、模型训练等
"""

# 检查PyTorch安装
try:
    import torch
    import torch.nn as nn
    import torch.optim as optim
    import torch.nn.functional as F
    from torch.utils.data import DataLoader, TensorDataset, Dataset
    import numpy as np
    import matplotlib.pyplot as plt
    print(f"✅ PyTorch版本: {torch.__version__}")
    print(f"✅ 支持CUDA: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"✅ CUDA版本: {torch.version.cuda}")
        print(f"✅ GPU数量: {torch.cuda.device_count()}")
except ImportError:
    print("❌ PyTorch未安装，请运行: pip install torch torchvision")
    print("本教程将展示概念，但无法执行实际代码")
    torch = None

print("="*60)
print("PyTorch深度学习基础教程")
print("="*60)

if torch is not None:
    # 设置随机种子
    torch.manual_seed(42)
    np.random.seed(42)
    
    # 1. PyTorch张量基础
    print("\n1. PyTorch张量基础")
    print("-" * 40)
    
    # 创建张量
    print("创建张量:")
    
    # 从Python列表创建
    tensor_from_list = torch.tensor([1, 2, 3, 4])
    print(f"  从列表创建: {tensor_from_list}")
    
    # 创建特殊张量
    zeros_tensor = torch.zeros(2, 3)
    ones_tensor = torch.ones(2, 3)
    random_tensor = torch.randn(2, 3)
    
    print(f"  零张量:\n{zeros_tensor}")
    print(f"  一张量:\n{ones_tensor}")
    print(f"  随机张量:\n{random_tensor}")
    
    # 张量属性
    print(f"\n张量属性:")
    print(f"  形状: {random_tensor.shape}")
    print(f"  数据类型: {random_tensor.dtype}")
    print(f"  设备: {random_tensor.device}")
    print(f"  维度: {random_tensor.ndim}")
    
    # 2. 张量操作
    print("\n2. 张量操作")
    print("-" * 40)
    
    # 基本运算
    a = torch.tensor([[1, 2], [3, 4]], dtype=torch.float32)
    b = torch.tensor([[5, 6], [7, 8]], dtype=torch.float32)
    
    print(f"张量a:\n{a}")
    print(f"张量b:\n{b}")
    
    # 元素级运算
    print(f"\n元素级运算:")
    print(f"  加法: a + b =\n{a + b}")
    print(f"  乘法: a * b =\n{a * b}")
    print(f"  幂运算: a ** 2 =\n{a ** 2}")
    
    # 矩阵运算
    print(f"\n矩阵运算:")
    print(f"  矩阵乘法: a @ b =\n{a @ b}")
    print(f"  转置: a.T =\n{a.T}")
    
    # 形状操作
    x = torch.randn(2, 3, 4)
    print(f"\n形状操作:")
    print(f"  原始形状: {x.shape}")
    print(f"  重塑: {x.view(6, 4).shape}")
    print(f"  展平: {x.flatten().shape}")
    
    # 3. 自动梯度 (Autograd)
    print("\n3. 自动梯度 (Autograd)")
    print("-" * 40)
    
    # 创建需要梯度的张量
    x = torch.tensor(2.0, requires_grad=True)
    y = torch.tensor(3.0, requires_grad=True)
    
    print(f"x = {x}, requires_grad = {x.requires_grad}")
    print(f"y = {y}, requires_grad = {y.requires_grad}")
    
    # 定义函数
    z = x**2 + 2*y + 1
    print(f"z = x² + 2y + 1 = {z}")
    
    # 反向传播
    z.backward()
    
    print(f"∂z/∂x = {x.grad}")  # 应该是 2x = 4
    print(f"∂z/∂y = {y.grad}")  # 应该是 2
    
    # 复杂计算图
    print(f"\n复杂计算图示例:")
    x = torch.randn(3, requires_grad=True)
    y = x * 2
    while y.data.norm() < 1000:
        y = y * 2
    
    print(f"最终y: {y}")
    
    # 计算梯度
    v = torch.tensor([0.1, 1.0, 0.0001], dtype=torch.float)
    y.backward(v)
    print(f"梯度: {x.grad}")
    
    # 4. 神经网络层
    print("\n4. 神经网络层")
    print("-" * 40)
    
    # 线性层
    linear_layer = nn.Linear(in_features=10, out_features=5)
    input_data = torch.randn(32, 10)  # 批大小32，特征数10
    output = linear_layer(input_data)
    
    print(f"线性层:")
    print(f"  输入形状: {input_data.shape}")
    print(f"  输出形状: {output.shape}")
    print(f"  权重形状: {linear_layer.weight.shape}")
    print(f"  偏置形状: {linear_layer.bias.shape}")
    
    # 卷积层
    conv_layer = nn.Conv2d(in_channels=3, out_channels=16, kernel_size=3)
    image_data = torch.randn(32, 3, 28, 28)  # 批大小32，3通道，28x28图像
    conv_output = conv_layer(image_data)
    
    print(f"\n卷积层:")
    print(f"  输入形状: {image_data.shape}")
    print(f"  输出形状: {conv_output.shape}")
    
    # 激活函数
    print(f"\n激活函数:")
    x = torch.randn(5)
    print(f"  输入: {x}")
    print(f"  ReLU: {F.relu(x)}")
    print(f"  Sigmoid: {torch.sigmoid(x)}")
    print(f"  Tanh: {torch.tanh(x)}")
    
    # 5. 构建神经网络
    print("\n5. 构建神经网络")
    print("-" * 40)
    
    # 方法1: 使用nn.Sequential
    model_sequential = nn.Sequential(
        nn.Linear(784, 128),
        nn.ReLU(),
        nn.Dropout(0.2),
        nn.Linear(128, 64),
        nn.ReLU(),
        nn.Linear(64, 10),
        nn.Softmax(dim=1)
    )
    
    print("Sequential模型:")
    print(model_sequential)
    
    # 方法2: 自定义nn.Module
    class MLP(nn.Module):
        def __init__(self, input_size, hidden_size, output_size):
            super(MLP, self).__init__()
            self.fc1 = nn.Linear(input_size, hidden_size)
            self.fc2 = nn.Linear(hidden_size, hidden_size)
            self.fc3 = nn.Linear(hidden_size, output_size)
            self.dropout = nn.Dropout(0.2)
            
        def forward(self, x):
            x = F.relu(self.fc1(x))
            x = self.dropout(x)
            x = F.relu(self.fc2(x))
            x = self.fc3(x)
            return x
    
    # 创建自定义模型
    custom_model = MLP(784, 128, 10)
    print(f"\n自定义模型:")
    print(custom_model)
    
    # 测试模型
    test_input = torch.randn(32, 784)
    with torch.no_grad():
        output = custom_model(test_input)
    print(f"模型输出形状: {output.shape}")
    
    # 6. 损失函数
    print("\n6. 损失函数")
    print("-" * 40)
    
    # 生成示例数据
    predictions = torch.randn(10, 3)  # 10个样本，3个类别
    targets = torch.tensor([0, 1, 2, 0, 1, 2, 0, 1, 2, 0])  # 真实标签
    
    # 不同损失函数
    criterion_ce = nn.CrossEntropyLoss()
    criterion_mse = nn.MSELoss()
    
    # 交叉熵损失
    loss_ce = criterion_ce(predictions, targets)
    print(f"交叉熵损失: {loss_ce.item():.4f}")
    
    # 均方误差损失（回归任务）
    regression_pred = torch.randn(10, 1)
    regression_target = torch.randn(10, 1)
    loss_mse = criterion_mse(regression_pred, regression_target)
    print(f"均方误差损失: {loss_mse.item():.4f}")
    
    # 7. 优化器
    print("\n7. 优化器")
    print("-" * 40)
    
    # 创建模型和优化器
    model = MLP(784, 128, 10)
    
    # 不同类型的优化器
    optimizer_sgd = optim.SGD(model.parameters(), lr=0.01, momentum=0.9)
    optimizer_adam = optim.Adam(model.parameters(), lr=0.001)
    optimizer_rmsprop = optim.RMSprop(model.parameters(), lr=0.001)
    
    print("优化器类型:")
    print(f"  SGD: {optimizer_sgd}")
    print(f"  Adam: {optimizer_adam}")
    print(f"  RMSprop: {optimizer_rmsprop}")
    
    # 学习率调度器
    scheduler = optim.lr_scheduler.StepLR(optimizer_adam, step_size=10, gamma=0.1)
    print(f"  学习率调度器: {scheduler}")
    
    # 8. 训练循环
    print("\n8. 训练循环")
    print("-" * 40)
    
    # 生成虚拟数据
    X_train = torch.randn(1000, 784)
    y_train = torch.randint(0, 10, (1000,))
    
    # 创建数据加载器
    train_dataset = TensorDataset(X_train, y_train)
    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    
    # 模型、损失函数和优化器
    model = MLP(784, 128, 10)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    # 训练循环
    print("开始训练...")
    model.train()  # 设置为训练模式
    
    num_epochs = 3
    for epoch in range(num_epochs):
        running_loss = 0.0
        for batch_idx, (data, targets) in enumerate(train_loader):
            # 前向传播
            outputs = model(data)
            loss = criterion(outputs, targets)
            
            # 反向传播和优化
            optimizer.zero_grad()  # 清零梯度
            loss.backward()        # 反向传播
            optimizer.step()       # 更新参数
            
            running_loss += loss.item()
            
            if batch_idx % 10 == 0:
                print(f'  Epoch {epoch+1}/{num_epochs}, Batch {batch_idx}, Loss: {loss.item():.4f}')
        
        avg_loss = running_loss / len(train_loader)
        print(f'Epoch {epoch+1} 平均损失: {avg_loss:.4f}')
    
    # 9. 模型评估
    print("\n9. 模型评估")
    print("-" * 40)
    
    # 生成测试数据
    X_test = torch.randn(200, 784)
    y_test = torch.randint(0, 10, (200,))
    
    # 评估模式
    model.eval()  # 设置为评估模式
    
    with torch.no_grad():  # 禁用梯度计算
        test_outputs = model(X_test)
        test_loss = criterion(test_outputs, y_test)
        
        # 计算准确率
        _, predicted = torch.max(test_outputs.data, 1)
        correct = (predicted == y_test).sum().item()
        accuracy = correct / y_test.size(0)
        
        print(f"测试损失: {test_loss.item():.4f}")
        print(f"测试准确率: {accuracy:.4f}")
    
    # 10. 保存和加载模型
    print("\n10. 保存和加载模型")
    print("-" * 40)
    
    # 保存模型
    torch.save(model.state_dict(), 'model_weights.pth')
    torch.save(model, 'complete_model.pth')
    print("✅ 模型已保存")
    
    # 加载模型
    # 方法1: 只加载权重
    new_model = MLP(784, 128, 10)
    new_model.load_state_dict(torch.load('model_weights.pth'))
    
    # 方法2: 加载完整模型
    loaded_model = torch.load('complete_model.pth')
    
    print("✅ 模型已加载")
    
    # 验证加载的模型
    with torch.no_grad():
        original_output = model(X_test[:1])
        loaded_output = loaded_model(X_test[:1])
        
        print(f"原模型输出: {original_output}")
        print(f"加载模型输出: {loaded_output}")
        print(f"输出一致: {torch.allclose(original_output, loaded_output)}")
    
    # 11. GPU使用
    print("\n11. GPU使用")
    print("-" * 40)
    
    if torch.cuda.is_available():
        print("GPU可用，演示GPU操作:")
        
        # 将模型移到GPU
        device = torch.device('cuda')
        model_gpu = model.to(device)
        
        # 将数据移到GPU
        data_gpu = X_test[:32].to(device)
        
        # GPU上的前向传播
        with torch.no_grad():
            output_gpu = model_gpu(data_gpu)
        
        print(f"  模型设备: {next(model_gpu.parameters()).device}")
        print(f"  数据设备: {data_gpu.device}")
        print(f"  输出设备: {output_gpu.device}")
        
        # 移回CPU
        output_cpu = output_gpu.cpu()
        print(f"  移回CPU: {output_cpu.device}")
        
    else:
        print("GPU不可用，跳过GPU演示")
        print("使用CPU进行计算:")
        device = torch.device('cpu')
        print(f"  当前设备: {device}")
    
    # 12. 自定义数据集
    print("\n12. 自定义数据集")
    print("-" * 40)
    
    class CustomDataset(Dataset):
        """自定义数据集类"""
        
        def __init__(self, data, targets, transform=None):
            self.data = data
            self.targets = targets
            self.transform = transform
        
        def __len__(self):
            return len(self.data)
        
        def __getitem__(self, idx):
            sample = self.data[idx]
            target = self.targets[idx]
            
            if self.transform:
                sample = self.transform(sample)
            
            return sample, target
    
    # 创建自定义数据集
    custom_dataset = CustomDataset(X_train, y_train)
    custom_loader = DataLoader(custom_dataset, batch_size=64, shuffle=True)
    
    print(f"自定义数据集:")
    print(f"  数据集大小: {len(custom_dataset)}")
    print(f"  批次大小: {custom_loader.batch_size}")
    
    # 测试数据加载
    for batch_idx, (data, targets) in enumerate(custom_loader):
        print(f"  第{batch_idx+1}批: 数据形状{data.shape}, 标签形状{targets.shape}")
        if batch_idx >= 2:  # 只显示前3批
            break

else:
    # PyTorch未安装时的概念介绍
    print("\n💡 PyTorch概念介绍")
    print("-" * 40)
    
    concepts = {
        "张量 (Tensor)": "PyTorch的基本数据结构，类似NumPy数组但支持GPU",
        "自动梯度 (Autograd)": "自动计算梯度的系统，深度学习的核心",
        "nn.Module": "神经网络模块的基类，用于构建模型",
        "DataLoader": "数据加载器，支持批处理和多进程",
        "优化器 (Optimizer)": "参数更新算法，如SGD、Adam等",
        "损失函数": "衡量预测与真实值差异的函数",
        "动态计算图": "运行时构建计算图，灵活性更高",
        "GPU支持": "seamless的CPU/GPU切换"
    }
    
    for concept, description in concepts.items():
        print(f"  {concept}: {description}")

# 13. PyTorch vs TensorFlow对比
print("\n13. PyTorch vs TensorFlow对比")
print("-" * 40)

comparison = {
    "计算图": {
        "PyTorch": "动态计算图，运行时构建",
        "TensorFlow": "静态计算图（2.x版本支持eager execution）"
    },
    "调试": {
        "PyTorch": "Python原生调试，更直观",
        "TensorFlow": "需要特殊工具，较复杂"
    },
    "部署": {
        "PyTorch": "TorchScript，移动端支持较新",
        "TensorFlow": "TensorFlow Serving，生产部署成熟"
    },
    "社区": {
        "PyTorch": "学术界主流，研究友好",
        "TensorFlow": "工业界广泛使用，Google支持"
    },
    "学习曲线": {
        "PyTorch": "更接近Python，容易上手",
        "TensorFlow": "概念较多，学习曲线陡峭"
    }
}

print("PyTorch vs TensorFlow:")
for aspect, details in comparison.items():
    print(f"\n{aspect}:")
    for framework, feature in details.items():
        print(f"  {framework}: {feature}")

# 14. 学习资源和下一步
print("\n14. 学习资源和下一步")
print("-" * 40)

resources = [
    "📚 官方教程: pytorch.org/tutorials",
    "🎓 Fast.ai课程: 实用深度学习",
    "📖 经典书籍: 《深度学习框架PyTorch入门与实践》",
    "💻 实践项目: 图像分类、NLP任务",
    "🌟 开源项目: PyTorch Examples",
    "📺 视频教程: PyTorch YouTube频道"
]

next_steps = [
    "掌握卷积神经网络(CNN)",
    "学习循环神经网络(RNN/LSTM)", 
    "了解Transformer架构",
    "实践计算机视觉项目",
    "探索自然语言处理",
    "学习模型部署和优化"
]

print("推荐学习资源:")
for resource in resources:
    print(f"  {resource}")

print(f"\n下一步学习方向:")
for i, step in enumerate(next_steps, 1):
    print(f"  {i}. {step}")

# 清理文件
if torch is not None:
    import os
    cleanup_files = ['model_weights.pth', 'complete_model.pth']
    print(f"\n🧹 清理临时文件...")
    for file in cleanup_files:
        try:
            if os.path.exists(file):
                os.remove(file)
                print(f"  已删除: {file}")
        except Exception as e:
            print(f"  删除失败 {file}: {e}")

print("\n" + "="*60)
print("PyTorch基础教程完成！")
print("="*60)

print("\n🎯 关键要点:")
print("  - PyTorch使用动态计算图，更灵活直观")
print("  - Autograd系统简化了梯度计算")
print("  - nn.Module是构建模型的核心")
print("  - DataLoader提供高效的数据加载")
print("  - GPU支持使大规模训练成为可能")
print("  - 从简单模型开始，逐步掌握复杂架构")
