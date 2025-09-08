#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
强化学习基础概念教程

本文件介绍强化学习的基本概念，包括：
智能体、环境、状态、动作、奖励、策略等核心概念，
并通过简单的示例展示强化学习的基本原理
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Optional
import random

print("="*60)
print("强化学习基础概念教程")
print("="*60)

# 1. 强化学习基本概念
print("\n1. 强化学习基本概念")
print("-" * 40)

concepts = {
    "智能体 (Agent)": "学习和决策的主体，通过与环境交互来学习最优策略",
    "环境 (Environment)": "智能体所处的外部世界，接收动作并返回状态和奖励",
    "状态 (State)": "环境在某一时刻的描述，智能体根据状态做出决策",
    "动作 (Action)": "智能体在给定状态下可以选择的行为",
    "奖励 (Reward)": "环境对智能体动作的反馈，用于指导学习",
    "策略 (Policy)": "从状态到动作的映射，可以是确定性的或随机的",
    "价值函数 (Value Function)": "评估状态或状态-动作对的期望累积奖励",
    "Q函数": "动作价值函数，评估在特定状态下采取特定动作的价值"
}

print("强化学习核心概念:")
for concept, description in concepts.items():
    print(f"  {concept}: {description}")

# 2. 简单的网格世界环境
print("\n2. 简单的网格世界环境")
print("-" * 40)

class GridWorld:
    """简单的网格世界环境"""
    
    def __init__(self, width=5, height=5):
        self.width = width
        self.height = height
        self.start_pos = (0, 0)
        self.goal_pos = (width-1, height-1)
        self.current_pos = self.start_pos
        self.actions = ['up', 'down', 'left', 'right']
        self.action_to_delta = {
            'up': (-1, 0),
            'down': (1, 0),
            'left': (0, -1),
            'right': (0, 1)
        }
    
    def reset(self):
        """重置环境"""
        self.current_pos = self.start_pos
        return self.current_pos
    
    def step(self, action):
        """执行一步动作"""
        if action not in self.actions:
            raise ValueError(f"无效动作: {action}")
        
        # 计算新位置
        delta = self.action_to_delta[action]
        new_row = self.current_pos[0] + delta[0]
        new_col = self.current_pos[1] + delta[1]
        
        # 边界检查
        if (0 <= new_row < self.height and 0 <= new_col < self.width):
            self.current_pos = (new_row, new_col)
        
        # 计算奖励
        reward = self._get_reward()
        
        # 检查是否结束
        done = (self.current_pos == self.goal_pos)
        
        return self.current_pos, reward, done
    
    def _get_reward(self):
        """计算奖励"""
        if self.current_pos == self.goal_pos:
            return 100  # 到达目标的奖励
        else:
            return -1   # 每步的小惩罚，鼓励尽快到达目标
    
    def get_valid_actions(self, pos=None):
        """获取当前位置的有效动作"""
        if pos is None:
            pos = self.current_pos
        
        valid_actions = []
        for action in self.actions:
            delta = self.action_to_delta[action]
            new_row = pos[0] + delta[0]
            new_col = pos[1] + delta[1]
            
            if (0 <= new_row < self.height and 0 <= new_col < self.width):
                valid_actions.append(action)
        
        return valid_actions
    
    def render(self):
        """可视化环境"""
        grid = np.zeros((self.height, self.width))
        grid[self.current_pos] = 1  # 智能体位置
        grid[self.goal_pos] = 2     # 目标位置
        
        print("网格世界 (1=智能体, 2=目标, 0=空地):")
        for row in grid:
            print("  " + " ".join(f"{int(cell)}" for cell in row))

# 测试网格世界
env = GridWorld(4, 4)
print("初始状态:")
env.render()

print(f"\n当前位置: {env.current_pos}")
print(f"有效动作: {env.get_valid_actions()}")

# 执行几个动作
actions_to_try = ['right', 'down', 'right', 'down', 'right']
for action in actions_to_try:
    if action in env.get_valid_actions():
        state, reward, done = env.step(action)
        print(f"\n执行动作 '{action}':")
        print(f"  新状态: {state}")
        print(f"  奖励: {reward}")
        print(f"  结束: {done}")
        
        if done:
            print("🎉 到达目标！")
            break

# 3. 随机策略智能体
print("\n3. 随机策略智能体")
print("-" * 40)

class RandomAgent:
    """随机策略智能体"""
    
    def __init__(self, env):
        self.env = env
    
    def get_action(self, state):
        """根据当前状态选择随机动作"""
        valid_actions = self.env.get_valid_actions(state)
        return random.choice(valid_actions) if valid_actions else None
    
    def play_episode(self, max_steps=100):
        """玩一个回合"""
        state = self.env.reset()
        total_reward = 0
        steps = 0
        trajectory = [state]
        
        for step in range(max_steps):
            action = self.get_action(state)
            if action is None:
                break
            
            state, reward, done = self.env.step(action)
            total_reward += reward
            steps += 1
            trajectory.append(state)
            
            if done:
                break
        
        return total_reward, steps, trajectory

# 测试随机智能体
env = GridWorld(4, 4)
random_agent = RandomAgent(env)

print("随机智能体测试:")
for episode in range(3):
    reward, steps, trajectory = random_agent.play_episode()
    print(f"  回合 {episode+1}: 总奖励={reward}, 步数={steps}, 轨迹长度={len(trajectory)}")

# 4. Q-Learning基础实现
print("\n4. Q-Learning基础实现")
print("-" * 40)

class QLearningAgent:
    """Q-Learning智能体"""
    
    def __init__(self, env, learning_rate=0.1, discount_factor=0.9, epsilon=0.1):
        self.env = env
        self.lr = learning_rate
        self.gamma = discount_factor
        self.epsilon = epsilon
        
        # 初始化Q表
        self.q_table = {}
        self._initialize_q_table()
    
    def _initialize_q_table(self):
        """初始化Q表"""
        for row in range(self.env.height):
            for col in range(self.env.width):
                state = (row, col)
                self.q_table[state] = {}
                for action in self.env.actions:
                    self.q_table[state][action] = 0.0
    
    def get_action(self, state):
        """ε-贪心策略选择动作"""
        valid_actions = self.env.get_valid_actions(state)
        
        if not valid_actions:
            return None
        
        # ε-贪心策略
        if random.random() < self.epsilon:
            return random.choice(valid_actions)  # 探索
        else:
            # 贪心选择最佳动作
            q_values = {action: self.q_table[state][action] for action in valid_actions}
            return max(q_values, key=q_values.get)
    
    def update_q_value(self, state, action, reward, next_state):
        """更新Q值"""
        # 获取下一状态的最大Q值
        next_state_q_values = list(self.q_table[next_state].values())
        max_next_q = max(next_state_q_values) if next_state_q_values else 0
        
        # Q-Learning更新公式
        current_q = self.q_table[state][action]
        target_q = reward + self.gamma * max_next_q
        self.q_table[state][action] = current_q + self.lr * (target_q - current_q)
    
    def train(self, episodes=1000):
        """训练智能体"""
        rewards_per_episode = []
        
        for episode in range(episodes):
            state = self.env.reset()
            total_reward = 0
            
            for step in range(100):  # 最大步数
                action = self.get_action(state)
                if action is None:
                    break
                
                next_state, reward, done = self.env.step(action)
                
                # 更新Q值
                self.update_q_value(state, action, reward, next_state)
                
                state = next_state
                total_reward += reward
                
                if done:
                    break
            
            rewards_per_episode.append(total_reward)
            
            # 每100回合打印一次进度
            if (episode + 1) % 200 == 0:
                avg_reward = np.mean(rewards_per_episode[-100:])
                print(f"  回合 {episode+1}: 最近100回合平均奖励 = {avg_reward:.2f}")
        
        return rewards_per_episode
    
    def get_policy(self):
        """获取学习到的策略"""
        policy = {}
        for state in self.q_table:
            valid_actions = self.env.get_valid_actions(state)
            if valid_actions:
                q_values = {action: self.q_table[state][action] for action in valid_actions}
                policy[state] = max(q_values, key=q_values.get)
            else:
                policy[state] = None
        return policy

# 训练Q-Learning智能体
print("开始训练Q-Learning智能体...")
env = GridWorld(4, 4)
q_agent = QLearningAgent(env)
rewards = q_agent.train(episodes=1000)

print(f"\n训练完成！")
print(f"最后100回合的平均奖励: {np.mean(rewards[-100:]):.2f}")

# 5. 策略可视化
print("\n5. 学习到的策略可视化")
print("-" * 40)

def visualize_policy(env, policy):
    """可视化策略"""
    action_symbols = {
        'up': '↑',
        'down': '↓',
        'left': '←',
        'right': '→',
        None: '★'
    }
    
    print("学习到的策略 (↑↓←→表示最佳动作方向, ★表示目标):")
    for row in range(env.height):
        line = "  "
        for col in range(env.width):
            state = (row, col)
            if state == env.goal_pos:
                line += "★ "
            else:
                action = policy.get(state)
                symbol = action_symbols.get(action, "?")
                line += f"{symbol} "
        print(line)

policy = q_agent.get_policy()
visualize_policy(env, policy)

# 6. 性能评估
print("\n6. 性能评估")
print("-" * 40)

def evaluate_agent(agent, env, episodes=100):
    """评估智能体性能"""
    total_rewards = []
    total_steps = []
    success_count = 0
    
    # 暂时设置为贪心策略（不探索）
    original_epsilon = agent.epsilon
    agent.epsilon = 0
    
    for _ in range(episodes):
        state = env.reset()
        episode_reward = 0
        steps = 0
        
        for step in range(100):
            action = agent.get_action(state)
            if action is None:
                break
            
            state, reward, done = env.step(action)
            episode_reward += reward
            steps += 1
            
            if done:
                success_count += 1
                break
        
        total_rewards.append(episode_reward)
        total_steps.append(steps)
    
    # 恢复原始epsilon
    agent.epsilon = original_epsilon
    
    return {
        'avg_reward': np.mean(total_rewards),
        'avg_steps': np.mean(total_steps),
        'success_rate': success_count / episodes,
        'std_reward': np.std(total_rewards)
    }

# 评估训练后的智能体
performance = evaluate_agent(q_agent, env)
print("Q-Learning智能体性能评估:")
print(f"  平均奖励: {performance['avg_reward']:.2f} ± {performance['std_reward']:.2f}")
print(f"  平均步数: {performance['avg_steps']:.2f}")
print(f"  成功率: {performance['success_rate']:.2%}")

# 与随机智能体对比
random_performance = evaluate_agent(RandomAgent(env), env)
print(f"\n随机智能体性能对比:")
print(f"  平均奖励: {random_performance['avg_reward']:.2f} ± {random_performance['std_reward']:.2f}")
print(f"  平均步数: {random_performance['avg_steps']:.2f}")
print(f"  成功率: {random_performance['success_rate']:.2%}")

# 7. 学习曲线可视化
print("\n7. 学习曲线可视化")
print("-" * 40)

def plot_learning_curve(rewards, window_size=100):
    """绘制学习曲线"""
    # 计算移动平均
    moving_avg = []
    for i in range(len(rewards)):
        start_idx = max(0, i - window_size + 1)
        moving_avg.append(np.mean(rewards[start_idx:i+1]))
    
    plt.figure(figsize=(10, 6))
    plt.plot(rewards, alpha=0.3, label='每回合奖励')
    plt.plot(moving_avg, label=f'{window_size}回合移动平均')
    plt.xlabel('回合数')
    plt.ylabel('累积奖励')
    plt.title('Q-Learning学习曲线')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('q_learning_curve.png', dpi=300, bbox_inches='tight')
    print("学习曲线已保存为 q_learning_curve.png")

try:
    plot_learning_curve(rewards)
except Exception as e:
    print(f"绘图功能需要图形界面支持，跳过: {e}")

# 8. 强化学习算法对比
print("\n8. 强化学习算法对比")
print("-" * 40)

algorithms_comparison = {
    "Q-Learning": {
        "类型": "值迭代方法",
        "特点": "模型无关，离线策略",
        "优点": "简单易实现，收敛性有保证",
        "缺点": "需要离散状态空间",
        "适用场景": "小型离散状态空间问题"
    },
    "SARSA": {
        "类型": "值迭代方法", 
        "特点": "模型无关，在线策略",
        "优点": "更保守的策略，适合有风险的环境",
        "缺点": "收敛速度可能较慢",
        "适用场景": "需要安全探索的环境"
    },
    "Policy Gradient": {
        "类型": "策略梯度方法",
        "特点": "直接优化策略",
        "优点": "可处理连续动作空间",
        "缺点": "方差大，收敛不稳定",
        "适用场景": "连续控制问题"
    },
    "Actor-Critic": {
        "类型": "混合方法",
        "特点": "结合值函数和策略梯度",
        "优点": "较低方差，较好收敛性",
        "缺点": "实现复杂度较高",
        "适用场景": "复杂的连续控制问题"
    }
}

print("强化学习算法对比:")
for algo, details in algorithms_comparison.items():
    print(f"\n{algo}:")
    for aspect, description in details.items():
        print(f"  {aspect}: {description}")

# 9. 实际应用领域
print("\n9. 强化学习实际应用领域")
print("-" * 40)

applications = {
    "🎮 游戏AI": ["AlphaGo", "Dota 2 OpenAI Five", "StarCraft II"],
    "🚗 自动驾驶": ["路径规划", "交通信号控制", "避障决策"],
    "🏭 工业控制": ["机器人控制", "生产调度", "能源管理"],
    "💰 金融交易": ["量化交易", "投资组合优化", "风险管理"],
    "🔍 推荐系统": ["个性化推荐", "广告投放", "内容分发"],
    "🎯 资源分配": ["云计算资源", "网络流量", "任务调度"],
    "🏥 医疗健康": ["诊断辅助", "药物发现", "治疗方案"],
    "🌐 网络优化": ["路由策略", "负载均衡", "QoS管理"]
}

print("强化学习应用领域:")
for domain, examples in applications.items():
    print(f"  {domain}: {', '.join(examples)}")

# 10. 学习资源和下一步
print("\n10. 学习资源和下一步")
print("-" * 40)

learning_resources = [
    "📚 经典教材: 《Reinforcement Learning: An Introduction》- Sutton & Barto",
    "🎓 在线课程: CS294 Deep Reinforcement Learning (UC Berkeley)",
    "💻 实践环境: OpenAI Gym, DeepMind Lab",
    "🌟 开源框架: Stable-Baselines3, Ray RLlib",
    "📖 论文阅读: Deep Q-Network (DQN), Policy Gradient Methods",
    "🛠️ 实践项目: 训练智能体玩Atari游戏"
]

next_steps = [
    "深入学习Deep Q-Network (DQN)",
    "理解Policy Gradient方法",
    "掌握Actor-Critic算法",
    "探索Multi-Agent强化学习",
    "研究Hierarchical强化学习",
    "实践连续控制问题"
]

print("推荐学习资源:")
for resource in learning_resources:
    print(f"  {resource}")

print(f"\n下一步学习方向:")
for i, step in enumerate(next_steps, 1):
    print(f"  {i}. {step}")

# 清理生成的图片文件
import os
if os.path.exists('q_learning_curve.png'):
    os.remove('q_learning_curve.png')

print("\n" + "="*60)
print("强化学习基础概念教程完成！")
print("="*60)

print("\n🎯 关键要点:")
print("  - 强化学习通过试错学习最优策略")
print("  - 探索与利用的平衡是核心挑战")
print("  - Q-Learning是经典的无模型算法")
print("  - 策略梯度方法适用于连续动作空间")
print("  - 强化学习在游戏、机器人等领域应用广泛")
print("  - 实践是掌握强化学习的最佳方式")
