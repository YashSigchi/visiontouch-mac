import math
import numpy as np

def calculate_distance(p1, p2):
    """
    Calculates the Euclidean distance between two points (x1, y1) and (x2, y2).
    """
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def map_range(value, in_min, in_max, out_min, out_max):
    """
    Maps a value from one range to another.
    Similar to Arduino's map() or numpy.interp()
    """
    return np.interp(value, [in_min, in_max], [out_min, out_max])
