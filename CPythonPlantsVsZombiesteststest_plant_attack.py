"""
植物攻击逻辑测试

测试目标：验证植物在攻击时是否能正常发射子弹
"""

import pytest
import pygame as pg
from source.component import plant
from source.component import zombie
from source import tool
from source import constants as c


@pytest.fixture(scope="module")
def pygame_init():
    """初始化 pygame"""
    pg.init()
    yield
    pg.quit()


@pytest.fixture
def bullet_group(pygame_init):
    """创建子弹组"""
    return pg.sprite.Group()


@pytest.fixture
def zombie_group(pygame_init):
    """创建僵尸组"""
    head_group = pg.sprite.Group()
    z = zombie.NormalZombie(200, 100, head_group)
    z.state = c.WALK
    group = pg.sprite.Group()
    group.add(z)
    return group


class TestPeaShooterAttack:
    """测试 PeaShooter 攻击"""
    
    def test_peashooter_creation(self, bullet_group):
        """测试 PeaShooter 创建"""
        ps = plant.PeaShooter(100, 100, bullet_group)
        assert ps is not None
        assert ps.name == c.PEASHOOTER
        assert ps.state == c.IDLE
    
    def test_peashooter_attack_with_zombie(self, bullet_group, zombie_group):
        """测试 PeaShooter 有僵尸时攻击"""
        ps = plant.PeaShooter(100, 100, bullet_group)
        
        # 初始状态
        assert ps.state == c.IDLE
        assert len(bullet_group) == 0
        
        # 模拟游戏循环
        ps.update({c.CURRENT_TIME: 1000})
        
        # 设置为攻击状态（有僵尸时）
        ps.setAttack()
        assert ps.state == c.ATTACK
        
        # 模拟时间推进到可以发射子弹 (2000ms 间隔)
        ps.update({c.CURRENT_TIME: 3100})
        
        # 验证子弹已发射
        assert len(bullet_group) == 1
    
    def test_peashooter_interval(self, bullet_group):
        """测试攻击间隔"""
        ps = plant.PeaShooter(100, 100, bullet_group)
        
        # 第一次攻击
        ps.setAttack()
        ps.update({c.CURRENT_TIME: 3100})
        assert len(bullet_group) == 1
        
        # 第二次攻击（需要再等2000ms）
        ps.update({c.CURRENT_TIME: 3200})
        assert len(bullet_group) == 1  # 还没到时间
        
        ps.update({c.CURRENT_TIME: 5100})
        assert len(bullet_group) == 2  # 现在应该有2颗子弹


class TestRepeaterPeaAttack:
    """测试 RepeaterPea 双发射手"""
    
    def test_repeater_pea_attack(self, bullet_group):
        """测试双发射手发射2颗子弹"""
        rp = plant.RepeaterPea(100, 100, bullet_group)
        
        rp.setAttack()
        rp.update({c.CURRENT_TIME: 3100})
        
        # 双发射手应该发射2颗子弹
        assert len(bullet_group) == 2


class TestSnowPeaShooterAttack:
    """测试 SnowPeaShooter 寒冰射手"""
    
    def test_snow_pea_attack(self, bullet_group):
        """测试寒冰射手发射冰冻子弹"""
        sp = plant.SnowPeaShooter(100, 100, bullet_group)
        
        sp.setAttack()
        sp.update({c.CURRENT_TIME: 3100})
        
        assert len(bullet_group) == 1
        bullet = bullet_group.sprites()[0]
        assert bullet.ice == True  # 应该是冰冻子弹


class TestPuffShroomAttack:
    """测试 PuffShroom 攻击"""
    
    def test_puff_shroom_attack(self, bullet_group):
        """测试迷雾蘑菇攻击"""
        puff = plant.PuffShroom(100, 100, bullet_group)
        
        puff.setAttack()
        # 迷雾蘑菇攻击间隔是 3000ms
        puff.update({c.CURRENT_TIME: 4100})
        
        assert len(bullet_group) == 1


class TestScaredyShroomAttack:
    """测试 ScaredyShroom 胆怯蘑菇"""
    
    def test_scaredy_shroom_attack(self, bullet_group):
        """测试胆怯蘑菇攻击"""
        scared = plant.ScaredyShroom(100, 100, bullet_group)
        
        # 初始在 idle 状态
        assert scared.state == c.IDLE
        
        # 设置为 cry 状态（看到僵尸时）
        scared.setCry()
        assert scared.state == c.CRY
        
        # 然后转为攻击状态
        scared.setAttack()
        scared.update({c.CURRENT_TIME: 3100})
        
        # 应该发射子弹
        assert len(bullet_group) == 1


class TestThreePeaShooterAttack:
    """测试 ThreePeaShooter 三线射手"""
    
    def test_three_pea_attack(self):
        """测试三线射手攻击"""
        bullet_groups = [pg.sprite.Group() for _ in range(5)]
        
        three_pea = plant.ThreePeaShooter(100, 100, bullet_groups, 2)
        
        three_pea.setAttack()
        three_pea.update({c.CURRENT_TIME: 3100})
        
        # 三线射手应该攻击3行
        bullets_fired = sum(len(bg) for bg in bullet_groups)
        assert bullets_fired == 3


class TestPlantStates:
    """测试植物状态转换"""
    
    def test_idle_to_attack(self, bullet_group):
        """测试 IDLE -> ATTACK 转换"""
        ps = plant.PeaShooter(100, 100, bullet_group)
        
        assert ps.state == c.IDLE
        ps.setAttack()
        assert ps.state == c.ATTACK
    
    def test_attack_to_idle(self, bullet_group):
        """测试 ATTACK -> IDLE 转换"""
        ps = plant.PeaShooter(100, 100, bullet_group)
        
        ps.setAttack()
        assert ps.state == c.ATTACK
        
        ps.setIdle()
        assert ps.state == c.IDLE


class TestNoAttackPlants:
    """测试非攻击植物"""
    
    def test_sunflower(self, bullet_group):
        """测试向日葵（不攻击）"""
        sun_group = pg.sprite.Group()
        sf = plant.SunFlower(100, 100, sun_group)
        
        # 向日葵不发射子弹
        sf.update({c.CURRENT_TIME: 10000})
        assert len(sun_group) > 0  # 生产阳光，不是子弹
    
    def test_wallnut(self, bullet_group):
        """测试坚果墙（不攻击）"""
        wn = plant.WallNut(100, 100)
        
        assert wn.name == c.WALLNUT
        assert wn.state == c.IDLE


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
