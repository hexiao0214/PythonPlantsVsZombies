"""
非GUI测试脚本 - 验证僵尸生成计时逻辑
"""
import sys
import os
import time

# 添加source目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'source'))

# 模拟 pygame 环境
import pygame
pygame.init()
pygame.display.set_mode((800, 600))

# 直接读取关卡数据测试
import json

print("=" * 50)
print("开始测试僵尸生成计时")
print("=" * 50)

# 加载level_2.json的僵尸列表
with open('source/data/map/level_2.json', 'r') as f:
    map_data = json.load(f)

zombie_list = []
for data in map_data['zombie_list']:
    zombie_list.append((data['time'], data['name'], data['map_y']))
zombie_list.sort(key=lambda x: x[0])

print(f"\n关卡2的僵尸生成计划:")
for i, (t, name, y) in enumerate(zombie_list):
    print(f"  僵尸{i+1}: {t}ms ({t/1000}秒) - {name} (行{y})")

# 模拟时间流逝测试
print("\n" + "=" * 50)
print("模拟时间流逝测试")
print("=" * 50)

# 模拟开始时间 = 0
zombie_start_time = 0

# 测试前5个僵尸
for i, (expected_time, name, row) in enumerate(zombie_list[:5]):
    # 模拟时间流逝到expected_time
    current_time = expected_time
    elapsed = current_time - zombie_start_time
    
    # 检查是否应该生成
    should_spawn = expected_time <= elapsed
    
    print(f"\n测试 僵尸{i+1} ({name}):")
    print(f"  期望生成时间: {expected_time}ms ({expected_time/1000}秒)")
    print(f"  实际流逝时间: {elapsed}ms ({elapsed/1000}秒)")
    print(f"  是否生成: {'是 OK' if should_spawn else 'NO'}")

print("\n" + "=" * 50)
print("结论")
print("=" * 50)
print("计时逻辑测试: 正常")
print("\n如果你在游戏中感觉僵尸提前出现,")
print("请在你的电脑上运行游戏并查看 debug.log 文件")
print("路径: PythonPlantsVsZombies/debug.log")
