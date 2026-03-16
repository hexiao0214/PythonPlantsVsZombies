"""
植物攻击逻辑测试
"""

import pytest
import pygame as pg
from source.component import plant
from source import constants as c


@pytest.fixture(scope="module")
def pygame_init():
    pg.init()
    yield
    pg.quit()


@pytest.fixture
def bullet_group(pygame_init):
    return pg.sprite.Group()


class TestPeaShooterAttack:
    """测试 PeaShooter 攻击"""
    
    def test_creation(self, bullet_group):
        ps = plant.PeaShooter(100, 100, bullet_group)
        assert ps.name == c.PEASHOOTER
        assert ps.state == c.IDLE
    
    def test_attack发射子弹(self, bullet_group):
        ps = plant.PeaShooter(100, 100, bullet_group)
        ps.setAttack()
        ps.update({c.CURRENT_TIME: 3100})
        assert len(bullet_group) == 1


class TestRepeaterPeaAttack:
    def test_双发射手(self, bullet_group):
        rp = plant.RepeaterPea(100, 100, bullet_group)
        rp.setAttack()
        rp.update({c.CURRENT_TIME: 3100})
        assert len(bullet_group) == 2


class TestSnowPeaShooterAttack:
    def test_寒冰射手(self, bullet_group):
        sp = plant.SnowPeaShooter(100, 100, bullet_group)
        sp.setAttack()
        sp.update({c.CURRENT_TIME: 3100})
        assert len(bullet_group) == 1
        assert bullet_group.sprites()[0].ice == True


class TestPuffShroomAttack:
    def test_迷雾蘑菇(self, bullet_group):
        puff = plant.PuffShroom(100, 100, bullet_group)
        puff.setAttack()
        puff.update({c.CURRENT_TIME: 4100})
        assert len(bullet_group) == 1


class TestScaredyShroomAttack:
    def test_胆怯蘑菇(self, bullet_group):
        scared = plant.ScaredyShroom(100, 100, bullet_group)
        scared.setCry()
        scared.setAttack()
        scared.update({c.CURRENT_TIME: 3100})
        assert len(bullet_group) == 1


class TestThreePeaShooterAttack:
    def test_三线射手(self):
        bullet_groups = [pg.sprite.Group() for _ in range(5)]
        three_pea = plant.ThreePeaShooter(100, 100, bullet_groups, 2)
        three_pea.setAttack()
        three_pea.update({c.CURRENT_TIME: 3100})
        bullets_fired = sum(len(bg) for bg in bullet_groups)
        assert bullets_fired == 3


class TestPlantStates:
    def test_状态转换(self, bullet_group):
        ps = plant.PeaShooter(100, 100, bullet_group)
        assert ps.state == c.IDLE
        ps.setAttack()
        assert ps.state == c.ATTACK
        ps.setIdle()
        assert ps.state == c.IDLE


class TestNoAttackPlants:
    def test_坚果墙(self):
        wn = plant.WallNut(100, 100)
        assert wn.name == c.WALLNUT


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
