#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
强化学习实战 - Q-Learning算法应用

本文件详细介绍Q-Learning算法的实现和应用，包括：
网格世界环境、Q表更新、策略优化、深度Q网络(DQN)等
"""

# 检查必要库的安装
try:
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    import pandas as pd
    from collections import deque, defaultdict
    import random
    import pickle
    import time
    import warnings
    warnings.filterwarnings('ignore')
    
    print("✅ 基础库导入成功")
    
    # 尝试导入深度学习库（可选）
    try:
        import tensorflow as tf
        from tensorflow import keras
        from tensorflow.keras import layers
        print(f"✅ TensorFlow版本: {tf.__version__}")
        DL_AVAILABLE = True
    except ImportError:
        print("⚠️ TensorFlow未安装，将跳过深度Q网络部分")
        DL_AVAILABLE = False
        
except ImportError as e:
    print(f"❌ 缺少必要的库: {e}")
    print("请安装: pip install numpy matplotlib seaborn pandas")
    exit(1)

print("="*70)
print("强化学习实战 - Q-Learning算法应用")
print("="*70)

# 设置随机种子
np.random.seed(42)
random.seed(42)
if DL_AVAILABLE:
    tf.random.set_seed(42)

# 1. 网格世界环境
print("\n1. 网格世界环境设计")
print("-" * 50)

class GridWorld:
    """网格世界环境"""
    
    def __init__(self, width=5, height=5, start=(0, 0), goal=(4, 4), obstacles=None):
        self.width = width
        self.height = height
        self.start = start
        self.goal = goal
        self.obstacles = obstacles or [(2, 2), (3, 2)]
        
        # 动作空间：上、下、左、右
        self.actions = {
            0: (-1, 0),  # 上
            1: (1, 0),   # 下
            2: (0, -1),  # 左
            3: (0, 1)    # 右
        }
        
        self.action_names = {0: '↑', 1: '↓', 2: '←', 3: '→'}
        
        # 初始化状态
        self.current_state = start
        self.episode_steps = 0
        self.max_steps = width * height * 2
        
    def reset(self):
        """重置环境"""
        self.current_state = self.start
        self.episode_steps = 0
        return self.current_state
    
    def is_valid_state(self, state):
        """检查状态是否有效"""
        x, y = state
        return (0 <= x < self.height and 
                0 <= y < self.width and 
                state not in self.obstacles)
    
    def step(self, action):
        """执行动作"""
        self.episode_steps += 1
        
        # 计算新状态
        dx, dy = self.actions[action]
        new_x = self.current_state[0] + dx
        new_y = self.current_state[1] + dy
        new_state = (new_x, new_y)
        
        # 检查边界和障碍物
        if self.is_valid_state(new_state):
            self.current_state = new_state
        
        # 计算奖励
        reward = self.get_reward(self.current_state)
        
        # 检查是否结束
        done = (self.current_state == self.goal or 
                self.episode_steps >= self.max_steps)
        
        return self.current_state, reward, done, {}
    
    def get_reward(self, state):
        """获取奖励"""
        if state == self.goal:
            return 100  # 到达目标的大奖励
        elif state in self.obstacles:
            return -10  # 撞到障碍物的惩罚
        else:
            return -1   # 每步的小惩罚（鼓励快速到达目标）
    
    def get_all_states(self):
        """获取所有有效状态"""
        states = []
        for x in range(self.height):
            for y in range(self.width):
                state = (x, y)
                if self.is_valid_state(state):
                    states.append(state)
        return states
    
    def render(self, q_table=None, policy=None):
        """可视化环境"""
        grid = np.zeros((self.height, self.width))
        
        # 标记特殊位置
        for x in range(self.height):
            for y in range(self.width):
                if (x, y) == self.goal:
                    grid[x, y] = 2  # 目标
                elif (x, y) in self.obstacles:
                    grid[x, y] = -1  # 障碍物
                elif (x, y) == self.current_state:
                    grid[x, y] = 1  # 当前位置
        
        return grid

# 创建网格世界环境
env = GridWorld(width=6, height=6, start=(0, 0), goal=(5, 5), 
                obstacles=[(2, 2), (2, 3), (3, 2), (4, 1), (1, 4)])

print(f"环境设置:")
print(f"  网格大小: {env.width} × {env.height}")
print(f"  起始位置: {env.start}")
print(f"  目标位置: {env.goal}")
print(f"  障碍物: {env.obstacles}")
print(f"  动作空间: {len(env.actions)} 个动作")

# 2. Q-Learning算法实现
print("\n2. Q-Learning算法实现")
print("-" * 50)

class QLearningAgent:
    """Q-Learning智能体"""
    
    def __init__(self, env, learning_rate=0.1, discount_factor=0.95, 
                 epsilon=1.0, epsilon_decay=0.995, epsilon_min=0.01):
        self.env = env
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.epsilon_min = epsilon_min
        
        # 初始化Q表
        self.q_table = {}
        self.init_q_table()
        
        # 训练统计
        self.training_stats = {
            'episodes': [],
            'rewards': [],
            'steps': [],
            'epsilon_values': []
        }
    
    def init_q_table(self):
        """初始化Q表"""
        states = self.env.get_all_states()
        for state in states:
            self.q_table[state] = {action: 0.0 for action in self.env.actions.keys()}
    
    def get_q_value(self, state, action):
        """获取Q值"""
        return self.q_table.get(state, {}).get(action, 0.0)
    
    def set_q_value(self, state, action, value):
        """设置Q值"""
        if state not in self.q_table:
            self.q_table[state] = {action: 0.0 for action in self.env.actions.keys()}
        self.q_table[state][action] = value
    
    def choose_action(self, state, training=True):
        """选择动作（ε-贪婪策略）"""
        if training and random.random() < self.epsilon:
            # 探索：随机选择动作
            return random.choice(list(self.env.actions.keys()))
        else:
            # 利用：选择Q值最大的动作
            q_values = [self.get_q_value(state, action) for action in self.env.actions.keys()]
            max_q = max(q_values)
            # 如果有多个最大值，随机选择一个
            best_actions = [action for action in self.env.actions.keys() 
                          if self.get_q_value(state, action) == max_q]
            return random.choice(best_actions)
    
    def update_q_value(self, state, action, reward, next_state, done):
        """更新Q值"""
        current_q = self.get_q_value(state, action)
        
        if done:
            target_q = reward
        else:
            next_q_values = [self.get_q_value(next_state, a) for a in self.env.actions.keys()]
            max_next_q = max(next_q_values) if next_q_values else 0
            target_q = reward + self.discount_factor * max_next_q
        
        # Q-Learning更新公式
        new_q = current_q + self.learning_rate * (target_q - current_q)
        self.set_q_value(state, action, new_q)
    
    def train(self, num_episodes=1000):
        """训练智能体"""
        print(f"开始训练 {num_episodes} 个回合...")
        
        for episode in range(num_episodes):
            state = self.env.reset()
            total_reward = 0
            steps = 0
            
            while True:
                # 选择动作
                action = self.choose_action(state)
                
                # 执行动作
                next_state, reward, done, _ = self.env.step(action)
                
                # 更新Q值
                self.update_q_value(state, action, reward, next_state, done)
                
                # 更新统计
                total_reward += reward
                steps += 1
                state = next_state
                
                if done:
                    break
            
            # 衰减探索率
            if self.epsilon > self.epsilon_min:
                self.epsilon *= self.epsilon_decay
            
            # 记录统计信息
            self.training_stats['episodes'].append(episode)
            self.training_stats['rewards'].append(total_reward)
            self.training_stats['steps'].append(steps)
            self.training_stats['epsilon_values'].append(self.epsilon)
            
            # 每100回合打印一次进度
            if (episode + 1) % 100 == 0:
                avg_reward = np.mean(self.training_stats['rewards'][-100:])
                avg_steps = np.mean(self.training_stats['steps'][-100:])
                print(f"回合 {episode + 1}: 平均奖励 = {avg_reward:.2f}, "
                      f"平均步数 = {avg_steps:.1f}, ε = {self.epsilon:.3f}")
    
    def get_policy(self):
        """获取策略"""
        policy = {}
        for state in self.q_table.keys():
            best_action = self.choose_action(state, training=False)
            policy[state] = best_action
        return policy
    
    def evaluate(self, num_episodes=100):
        """评估智能体性能"""
        total_rewards = []
        total_steps = []
        success_count = 0
        
        for _ in range(num_episodes):
            state = self.env.reset()
            episode_reward = 0
            episode_steps = 0
            
            while True:
                action = self.choose_action(state, training=False)
                state, reward, done, _ = self.env.step(action)
                episode_reward += reward
                episode_steps += 1
                
                if done:
                    if state == self.env.goal:
                        success_count += 1
                    break
            
            total_rewards.append(episode_reward)
            total_steps.append(episode_steps)
        
        return {
            'avg_reward': np.mean(total_rewards),
            'avg_steps': np.mean(total_steps),
            'success_rate': success_count / num_episodes,
            'total_episodes': num_episodes
        }

# 创建并训练Q-Learning智能体
agent = QLearningAgent(env, learning_rate=0.1, discount_factor=0.95, 
                      epsilon=1.0, epsilon_decay=0.995)

# 开始训练
agent.train(num_episodes=2000)

# 评估性能
performance = agent.evaluate(num_episodes=100)
print(f"\n训练后性能评估:")
print(f"  平均奖励: {performance['avg_reward']:.2f}")
print(f"  平均步数: {performance['avg_steps']:.1f}")
print(f"  成功率: {performance['success_rate']:.1%}")

# 3. 训练过程可视化
print("\n3. 训练过程可视化")
print("-" * 50)

def visualize_training_progress(agent):
    """可视化训练过程"""
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Q-Learning训练过程分析', fontsize=16, fontweight='bold')
    
    stats = agent.training_stats
    
    # 1. 奖励变化
    axes[0, 0].plot(stats['episodes'], stats['rewards'], alpha=0.6)
    
    # 计算滑动平均
    window_size = 100
    if len(stats['rewards']) >= window_size:
        rewards_smooth = pd.Series(stats['rewards']).rolling(window=window_size).mean()
        axes[0, 0].plot(stats['episodes'], rewards_smooth, 'r-', linewidth=2, label='滑动平均')
    
    axes[0, 0].set_xlabel('回合数')
    axes[0, 0].set_ylabel('累积奖励')
    axes[0, 0].set_title('训练奖励变化')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. 步数变化
    axes[0, 1].plot(stats['episodes'], stats['steps'], alpha=0.6)
    
    if len(stats['steps']) >= window_size:
        steps_smooth = pd.Series(stats['steps']).rolling(window=window_size).mean()
        axes[0, 1].plot(stats['episodes'], steps_smooth, 'g-', linewidth=2, label='滑动平均')
    
    axes[0, 1].set_xlabel('回合数')
    axes[0, 1].set_ylabel('步数')
    axes[0, 1].set_title('每回合步数变化')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # 3. ε值变化
    axes[0, 2].plot(stats['episodes'], stats['epsilon_values'], 'orange', linewidth=2)
    axes[0, 2].set_xlabel('回合数')
    axes[0, 2].set_ylabel('ε值')
    axes[0, 2].set_title('探索率衰减')
    axes[0, 2].grid(True, alpha=0.3)
    
    # 4. Q值热力图
    q_values_matrix = np.zeros((env.height, env.width))
    for state, actions in agent.q_table.items():
        if state not in env.obstacles:
            max_q = max(actions.values())
            q_values_matrix[state[0], state[1]] = max_q
    
    # 将障碍物设为NaN以便在热力图中显示
    for obs in env.obstacles:
        q_values_matrix[obs[0], obs[1]] = np.nan
    
    sns.heatmap(q_values_matrix, annot=True, fmt='.1f', cmap='viridis', 
               ax=axes[1, 0], cbar_kws={'label': 'Max Q-value'})
    axes[1, 0].set_title('Q值热力图')
    axes[1, 0].set_xlabel('列')
    axes[1, 0].set_ylabel('行')
    
    # 5. 策略可视化
    policy = agent.get_policy()
    policy_matrix = np.full((env.height, env.width), '', dtype=object)
    
    for state, action in policy.items():
        if state not in env.obstacles:
            policy_matrix[state[0], state[1]] = agent.env.action_names[action]
    
    # 创建策略可视化
    ax = axes[1, 1]
    ax.set_xlim(0, env.width)
    ax.set_ylim(0, env.height)
    ax.set_aspect('equal')
    
    for i in range(env.height):
        for j in range(env.width):
            if (i, j) == env.start:
                ax.add_patch(plt.Rectangle((j, env.height-1-i), 1, 1, color='green', alpha=0.7))
                ax.text(j+0.5, env.height-1-i+0.5, 'S', ha='center', va='center', fontsize=12, fontweight='bold')
            elif (i, j) == env.goal:
                ax.add_patch(plt.Rectangle((j, env.height-1-i), 1, 1, color='red', alpha=0.7))
                ax.text(j+0.5, env.height-1-i+0.5, 'G', ha='center', va='center', fontsize=12, fontweight='bold')
            elif (i, j) in env.obstacles:
                ax.add_patch(plt.Rectangle((j, env.height-1-i), 1, 1, color='black', alpha=0.8))
            else:
                action_symbol = policy_matrix[i, j]
                ax.text(j+0.5, env.height-1-i+0.5, action_symbol, ha='center', va='center', fontsize=14)
    
    # 绘制网格线
    for i in range(env.height + 1):
        ax.axhline(i, color='black', linewidth=0.5)
    for j in range(env.width + 1):
        ax.axvline(j, color='black', linewidth=0.5)
    
    ax.set_title('学习到的策略')
    ax.set_xlabel('列')
    ax.set_ylabel('行')
    ax.invert_yaxis()
    
    # 6. 收敛分析
    if len(stats['rewards']) >= 200:
        recent_rewards = stats['rewards'][-200:]
        variance = np.var(recent_rewards)
        mean_reward = np.mean(recent_rewards)
        
        axes[1, 2].hist(recent_rewards, bins=20, alpha=0.7, edgecolor='black')
        axes[1, 2].axvline(mean_reward, color='red', linestyle='--', linewidth=2, 
                          label=f'平均值: {mean_reward:.1f}')
        axes[1, 2].set_xlabel('奖励')
        axes[1, 2].set_ylabel('频次')
        axes[1, 2].set_title(f'最近200回合奖励分布\n方差: {variance:.1f}')
        axes[1, 2].legend()
        axes[1, 2].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('q_learning_training_analysis.png', dpi=300, bbox_inches='tight')
    print("✅ Q-Learning训练分析已保存为 q_learning_training_analysis.png")
    plt.show()
    plt.close()

# 可视化训练过程
visualize_training_progress(agent)

# 4. 深度Q网络 (DQN) 实现
print("\n4. 深度Q网络 (DQN) 实现")
print("-" * 50)

if DL_AVAILABLE:
    class DQNAgent:
        """深度Q网络智能体"""
        
        def __init__(self, env, state_size=2, action_size=4, learning_rate=0.001):
            self.env = env
            self.state_size = state_size
            self.action_size = action_size
            self.learning_rate = learning_rate
            
            # DQN参数
            self.memory = deque(maxlen=10000)
            self.epsilon = 1.0
            self.epsilon_min = 0.01
            self.epsilon_decay = 0.995
            self.batch_size = 32
            self.target_update_freq = 100
            
            # 构建网络
            self.q_network = self.build_model()
            self.target_network = self.build_model()
            self.update_target_network()
            
            # 训练统计
            self.training_stats = {
                'episodes': [],
                'rewards': [],
                'steps': [],
                'losses': []
            }
        
        def build_model(self):
            """构建神经网络"""
            model = keras.Sequential([
                layers.Dense(64, activation='relu', input_shape=(self.state_size,)),
                layers.Dense(64, activation='relu'),
                layers.Dense(32, activation='relu'),
                layers.Dense(self.action_size, activation='linear')
            ])
            
            model.compile(optimizer=keras.optimizers.Adam(learning_rate=self.learning_rate),
                         loss='mse')
            return model
        
        def update_target_network(self):
            """更新目标网络"""
            self.target_network.set_weights(self.q_network.get_weights())
        
        def remember(self, state, action, reward, next_state, done):
            """存储经验"""
            self.memory.append((state, action, reward, next_state, done))
        
        def state_to_vector(self, state):
            """将状态转换为向量"""
            return np.array([state[0], state[1]], dtype=np.float32)
        
        def choose_action(self, state, training=True):
            """选择动作"""
            if training and np.random.random() <= self.epsilon:
                return random.choice(range(self.action_size))
            
            state_vector = self.state_to_vector(state).reshape(1, -1)
            q_values = self.q_network.predict(state_vector, verbose=0)
            return np.argmax(q_values[0])
        
        def replay(self):
            """经验回放"""
            if len(self.memory) < self.batch_size:
                return 0
            
            batch = random.sample(self.memory, self.batch_size)
            states = np.array([self.state_to_vector(e[0]) for e in batch])
            actions = np.array([e[1] for e in batch])
            rewards = np.array([e[2] for e in batch])
            next_states = np.array([self.state_to_vector(e[3]) for e in batch])
            dones = np.array([e[4] for e in batch])
            
            # 当前Q值
            current_q_values = self.q_network.predict(states, verbose=0)
            
            # 目标Q值
            next_q_values = self.target_network.predict(next_states, verbose=0)
            
            target_q_values = current_q_values.copy()
            
            for i in range(self.batch_size):
                if dones[i]:
                    target_q_values[i][actions[i]] = rewards[i]
                else:
                    target_q_values[i][actions[i]] = rewards[i] + 0.95 * np.max(next_q_values[i])
            
            # 训练网络
            history = self.q_network.fit(states, target_q_values, 
                                       epochs=1, verbose=0, batch_size=self.batch_size)
            
            return history.history['loss'][0]
        
        def train(self, num_episodes=500):
            """训练DQN"""
            print(f"开始DQN训练 {num_episodes} 个回合...")
            
            for episode in range(num_episodes):
                state = self.env.reset()
                total_reward = 0
                steps = 0
                loss = 0
                
                while True:
                    action = self.choose_action(state)
                    next_state, reward, done, _ = self.env.step(action)
                    
                    self.remember(state, action, reward, next_state, done)
                    
                    state = next_state
                    total_reward += reward
                    steps += 1
                    
                    if done:
                        break
                
                # 经验回放
                if len(self.memory) >= self.batch_size:
                    loss = self.replay()
                
                # 更新目标网络
                if episode % self.target_update_freq == 0:
                    self.update_target_network()
                
                # 衰减探索率
                if self.epsilon > self.epsilon_min:
                    self.epsilon *= self.epsilon_decay
                
                # 记录统计
                self.training_stats['episodes'].append(episode)
                self.training_stats['rewards'].append(total_reward)
                self.training_stats['steps'].append(steps)
                self.training_stats['losses'].append(loss)
                
                if (episode + 1) % 100 == 0:
                    avg_reward = np.mean(self.training_stats['rewards'][-100:])
                    avg_steps = np.mean(self.training_stats['steps'][-100:])
                    print(f"DQN回合 {episode + 1}: 平均奖励 = {avg_reward:.2f}, "
                          f"平均步数 = {avg_steps:.1f}, ε = {self.epsilon:.3f}")
        
        def evaluate(self, num_episodes=100):
            """评估DQN性能"""
            total_rewards = []
            total_steps = []
            success_count = 0
            
            for _ in range(num_episodes):
                state = self.env.reset()
                episode_reward = 0
                episode_steps = 0
                
                while True:
                    action = self.choose_action(state, training=False)
                    state, reward, done, _ = self.env.step(action)
                    episode_reward += reward
                    episode_steps += 1
                    
                    if done:
                        if state == self.env.goal:
                            success_count += 1
                        break
                
                total_rewards.append(episode_reward)
                total_steps.append(episode_steps)
            
            return {
                'avg_reward': np.mean(total_rewards),
                'avg_steps': np.mean(total_steps),
                'success_rate': success_count / num_episodes
            }
    
    # 创建并训练DQN智能体
    dqn_agent = DQNAgent(env)
    dqn_agent.train(num_episodes=1000)
    
    # 评估DQN性能
    dqn_performance = dqn_agent.evaluate(num_episodes=100)
    print(f"\nDQN训练后性能评估:")
    print(f"  平均奖励: {dqn_performance['avg_reward']:.2f}")
    print(f"  平均步数: {dqn_performance['avg_steps']:.1f}")
    print(f"  成功率: {dqn_performance['success_rate']:.1%}")
    
else:
    print("由于TensorFlow不可用，跳过DQN实现")

# 5. 算法对比分析
print("\n5. 算法对比分析")
print("-" * 50)

def compare_algorithms():
    """对比不同强化学习算法"""
    
    # 算法特性对比
    algorithms_comparison = {
        'Q-Learning': {
            '类型': '基于值函数',
            '内存需求': '低 (Q表)',
            '训练速度': '快',
            '收敛性': '保证收敛',
            '状态空间': '离散小空间',
            '动作空间': '离散',
            '实现复杂度': '低'
        },
        'DQN': {
            '类型': '深度强化学习',
            '内存需求': '高 (神经网络)',
            '训练速度': '中等',
            '收敛性': '不保证',
            '状态空间': '连续/大离散',
            '动作空间': '离散',
            '实现复杂度': '高'
        },
        'Policy Gradient': {
            '类型': '基于策略',
            '内存需求': '中等',
            '训练速度': '慢',
            '收敛性': '局部收敛',
            '状态空间': '连续',
            '动作空间': '连续/离散',
            '实现复杂度': '中等'
        },
        'Actor-Critic': {
            '类型': '混合方法',
            '内存需求': '高',
            '训练速度': '中等',
            '收敛性': '较好',
            '状态空间': '连续',
            '动作空间': '连续/离散',
            '实现复杂度': '高'
        }
    }
    
    # 可视化算法对比
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('强化学习算法对比分析', fontsize=16, fontweight='bold')
    
    # 1. 性能对比（模拟数据）
    if DL_AVAILABLE:
        algorithms = ['Q-Learning', 'DQN']
        q_learning_perf = performance
        dqn_perf = dqn_performance
        
        metrics = ['avg_reward', 'avg_steps', 'success_rate']
        q_values = [q_learning_perf[m] for m in metrics]
        dqn_values = [dqn_perf[m] for m in metrics]
        
        # 标准化数据以便比较
        q_normalized = [q_values[0]/100, q_values[1]/50, q_values[2]]
        dqn_normalized = [dqn_values[0]/100, dqn_values[1]/50, dqn_values[2]]
        
        x = np.arange(len(metrics))
        width = 0.35
        
        bars1 = axes[0, 0].bar(x - width/2, q_normalized, width, label='Q-Learning', alpha=0.8)
        bars2 = axes[0, 0].bar(x + width/2, dqn_normalized, width, label='DQN', alpha=0.8)
        
        axes[0, 0].set_xlabel('指标')
        axes[0, 0].set_ylabel('标准化值')
        axes[0, 0].set_title('性能对比')
        axes[0, 0].set_xticks(x)
        axes[0, 0].set_xticklabels(['奖励/100', '步数/50', '成功率'])
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
    else:
        axes[0, 0].text(0.5, 0.5, 'DQN不可用\n无法进行性能对比', 
                       ha='center', va='center', transform=axes[0, 0].transAxes, fontsize=12)
        axes[0, 0].set_title('性能对比')
    
    # 2. 训练曲线对比
    if DL_AVAILABLE:
        episodes_q = agent.training_stats['episodes'][:1000]  # 取前1000个回合
        rewards_q = agent.training_stats['rewards'][:1000]
        episodes_dqn = dqn_agent.training_stats['episodes']
        rewards_dqn = dqn_agent.training_stats['rewards']
        
        axes[0, 1].plot(episodes_q, rewards_q, alpha=0.6, label='Q-Learning原始')
        axes[0, 1].plot(episodes_dqn, rewards_dqn, alpha=0.6, label='DQN原始')
        
        # 滑动平均
        window = 50
        if len(rewards_q) >= window:
            q_smooth = pd.Series(rewards_q).rolling(window=window).mean()
            axes[0, 1].plot(episodes_q, q_smooth, 'b-', linewidth=2, label='Q-Learning平滑')
        
        if len(rewards_dqn) >= window:
            dqn_smooth = pd.Series(rewards_dqn).rolling(window=window).mean()
            axes[0, 1].plot(episodes_dqn, dqn_smooth, 'r-', linewidth=2, label='DQN平滑')
        
        axes[0, 1].set_xlabel('回合数')
        axes[0, 1].set_ylabel('累积奖励')
        axes[0, 1].set_title('训练曲线对比')
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
    else:
        axes[0, 1].text(0.5, 0.5, 'DQN不可用\n无法对比训练曲线', 
                       ha='center', va='center', transform=axes[0, 1].transAxes, fontsize=12)
        axes[0, 1].set_title('训练曲线对比')
    
    # 3. 算法特性雷达图
    from math import pi
    
    categories = ['内存效率', '训练速度', '收敛性', '实现简单度']
    
    # 评分 (1-5分)
    q_learning_scores = [5, 5, 5, 5]  # Q-Learning各方面评分
    dqn_scores = [2, 3, 3, 2]         # DQN各方面评分
    
    # 计算角度
    N = len(categories)
    angles = [n / float(N) * 2 * pi for n in range(N)]
    angles += angles[:1]
    
    # 闭合数据
    q_learning_scores += q_learning_scores[:1]
    dqn_scores += dqn_scores[:1]
    
    ax = plt.subplot(2, 2, 3, projection='polar')
    ax.plot(angles, q_learning_scores, 'o-', linewidth=2, label='Q-Learning', color='blue')
    ax.fill(angles, q_learning_scores, alpha=0.25, color='blue')
    ax.plot(angles, dqn_scores, 'o-', linewidth=2, label='DQN', color='red')
    ax.fill(angles, dqn_scores, alpha=0.25, color='red')
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories)
    ax.set_ylim(0, 5)
    ax.set_title('算法特性对比', y=1.08)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
    
    # 4. 适用场景分析
    scenarios = ['简单网格', '复杂迷宫', '连续控制', '高维状态', '实时决策']
    q_learning_suitability = [5, 3, 1, 1, 4]
    dqn_suitability = [4, 5, 2, 5, 3]
    
    x = np.arange(len(scenarios))
    width = 0.35
    
    bars1 = axes[1, 1].bar(x - width/2, q_learning_suitability, width, 
                          label='Q-Learning', alpha=0.8, color='blue')
    bars2 = axes[1, 1].bar(x + width/2, dqn_suitability, width, 
                          label='DQN', alpha=0.8, color='red')
    
    axes[1, 1].set_xlabel('应用场景')
    axes[1, 1].set_ylabel('适用性评分 (1-5)')
    axes[1, 1].set_title('不同场景适用性')
    axes[1, 1].set_xticks(x)
    axes[1, 1].set_xticklabels(scenarios, rotation=45, ha='right')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    # 添加数值标签
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            axes[1, 1].text(bar.get_x() + bar.get_width()/2., height + 0.05,
                           f'{height}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('rl_algorithms_comparison.png', dpi=300, bbox_inches='tight')
    print("✅ 强化学习算法对比已保存为 rl_algorithms_comparison.png")
    plt.show()
    plt.close()
    
    # 输出算法特性对比表
    print("\n算法特性对比:")
    comparison_df = pd.DataFrame(algorithms_comparison).T
    print(comparison_df)
    
    return algorithms_comparison

# 运行算法对比
algorithms_comparison = compare_algorithms()

# 6. 清理临时文件和总结
print("\n6. 清理临时文件和总结")
print("-" * 50)

import os
temp_files = [
    'q_learning_training_analysis.png',
    'rl_algorithms_comparison.png'
]

print("清理生成的图片文件...")
for file in temp_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"  已删除: {file}")
    except Exception as e:
        print(f"  删除失败 {file}: {e}")

# 7. 强化学习实战总结
print("\n7. 强化学习实战总结")
print("-" * 50)

rl_best_practices = [
    "🎯 环境设计",
    "  • 明确状态空间和动作空间",
    "  • 设计合理的奖励函数",
    "  • 考虑环境的随机性和复杂度",
    "  • 提供清晰的终止条件",
    "",
    "🧠 算法选择",
    "  • Q-Learning：简单离散环境",
    "  • DQN：复杂离散环境",
    "  • Policy Gradient：连续动作空间",
    "  • Actor-Critic：需要稳定性和效率",
    "",
    "⚙️ 超参数调优",
    "  • 学习率：影响收敛速度和稳定性",
    "  • 折扣因子：平衡短期和长期奖励",
    "  • 探索率：平衡探索和利用",
    "  • 经验回放：提高样本效率",
    "",
    "📊 训练监控",
    "  • 监控累积奖励和回合长度",
    "  • 可视化策略和值函数",
    "  • 评估收敛性和稳定性",
    "  • 定期评估智能体性能"
]

application_domains = [
    "🎮 游戏AI: 电子游戏、棋类对弈",
    "🤖 机器人控制: 运动控制、路径规划",
    "💰 金融交易: 算法交易、投资组合优化",
    "🚗 自动驾驶: 决策制定、路径规划",
    "🎯 推荐系统: 个性化推荐、广告投放",
    "🏭 工业控制: 过程优化、资源分配",
    "🌐 网络优化: 路由选择、负载均衡",
    "🎪 创意应用: 内容生成、艺术创作"
]

learning_roadmap = [
    "📚 学习路径",
    "1️⃣ 基础理论：马尔可夫决策过程、贝尔曼方程",
    "2️⃣ 表格方法：Q-Learning、SARSA、蒙特卡洛",
    "3️⃣ 函数近似：线性近似、神经网络",
    "4️⃣ 深度强化学习：DQN、Policy Gradient",
    "5️⃣ 高级算法：Actor-Critic、PPO、A3C",
    "6️⃣ 实际应用：环境设计、超参数调优",
    "7️⃣ 前沿研究：多智能体、元学习",
    "8️⃣ 工程实践：部署、监控、维护"
]

print("强化学习实战最佳实践:")
for practice in rl_best_practices:
    print(practice)

print(f"\n主要应用领域:")
for domain in application_domains:
    print(f"  {domain}")

print(f"\n学习发展路径:")
for step in learning_roadmap:
    print(f"  {step}")

print("\n" + "="*70)
print("强化学习Q-Learning实战教程完成！")
print("="*70)

print("\n🎯 关键要点:")
print("  - Q-Learning是强化学习的经典算法")
print("  - 环境设计和奖励函数设计至关重要")
print("  - 探索与利用的平衡是核心挑战")
print("  - 深度强化学习扩展了应用范围")
print("  - 不同算法适用于不同问题场景")
print("  - 实际应用需要大量调试和优化")
print("  - 强化学习在AI领域有广阔前景")
