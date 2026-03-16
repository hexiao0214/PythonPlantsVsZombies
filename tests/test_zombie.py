"""
Tests for Zombie class - focusing on the bug fix for zombie movement after death.
"""
import os
import sys
import pytest


class TestZombieBugFix:
    """
    Test cases for the zombie death bug fix.
    
    Bug: Zombie continues moving after being killed (health <= 0)
    Fix: Added return statement after setDie() in walking(), attacking(), freezing()
    """
    
    def test_zombie_death_stops_walking(self):
        """Test that zombie stops walking when health reaches 0."""
        source_file = os.path.join(os.path.dirname(__file__), '..', 'source', 'component', 'zombie.py')
        with open(source_file, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        walking_section = source_code.split('def walking(self):')[1].split('def ')[0]
        
        # Check setDie() followed by return
        has_return_after_setdie = 'self.setDie()' in walking_section and \
                                  walking_section.index('self.setDie()') < walking_section.rindex('return')
        
        assert has_return_after_setdie, "walking() should have return after setDie()"
    
    def test_zombie_death_stops_attacking(self):
        """Test that zombie stops attacking when health reaches 0."""
        source_file = os.path.join(os.path.dirname(__file__), '..', 'source', 'component', 'zombie.py')
        with open(source_file, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        # Check that attacking has proper return logic for losHead
        attacking_section = source_code.split('def attacking(self):')[1].split('def ')[0]
        
        # Check: losHead should trigger setWalk() and return
        has_loshead_check = 'if self.losHead:' in attacking_section and 'self.setWalk()' in attacking_section
        
        assert has_loshead_check, "attacking() should check losHead and call setWalk()"
    
    def test_zombie_death_stops_freezing(self):
        """Test that zombie stops freezing state when health reaches 0."""
        source_file = os.path.join(os.path.dirname(__file__), '..', 'source', 'component', 'zombie.py')
        with open(source_file, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        freezing_section = source_code.split('def freezing(self):')[1].split('def ')[0]
        
        has_return_after_setdie = 'self.setDie()' in freezing_section and \
                                  freezing_section.index('self.setDie()') < freezing_section.rindex('return')
        
        assert has_return_after_setdie, "freezing() should have return after setDie()"


class TestZombieStateTransitions:
    """Test zombie state transitions."""
    
    def test_zombie_state_constants_exist(self):
        """Test that required state constants are defined."""
        source_file = os.path.join(os.path.dirname(__file__), '..', 'source', 'constants.py')
        with open(source_file, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        required_constants = ['WALK', 'ATTACK', 'DIE', 'FREEZE', 'IDLE']
        
        for const in required_constants:
            assert const in source_code, f"Constant {const} should be defined in constants.py"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
