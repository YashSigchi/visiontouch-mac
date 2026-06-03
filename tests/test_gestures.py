import pytest
from utils.math_utils import calculate_distance, map_range
from core.smoothing import CursorSmoother

def test_calculate_distance():
    p1 = (0, 0)
    p2 = (3, 4)
    assert calculate_distance(p1, p2) == 5.0
    
    p1 = (1, 1)
    p2 = (1, 1)
    assert calculate_distance(p1, p2) == 0.0

def test_map_range():
    # Test mid point
    res = map_range(50, 0, 100, 0, 1000)
    assert res == 500.0
    
    # Test bounds clamping behavior of np.interp (it clamps implicitly inside our usage when we use min/max, but let's check pure interp)
    res = map_range(150, 0, 100, 0, 1000)
    assert res == 1000.0
    
def test_cursor_smoother():
    smoother = CursorSmoother(smoothing_factor=0.5)
    
    # First point should be exact
    x, y = smoother.smooth(100, 100)
    assert x == 100 and y == 100
    
    # Second point should be half-way
    x, y = smoother.smooth(200, 200)
    assert x == 150 and y == 150
