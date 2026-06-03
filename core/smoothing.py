import math
import time
from config import Config

class OneEuroFilter:
    def __init__(self, t0, x0, dx0=0.0, min_cutoff=0.5, beta=0.1, d_cutoff=1.0):
        """Initialize the One Euro filter."""
        self.min_cutoff = float(min_cutoff)
        self.beta = float(beta)
        self.d_cutoff = float(d_cutoff)
        self.x_prev = float(x0)
        self.dx_prev = float(dx0)
        self.t_prev = float(t0)

    def smoothing_factor(self, t_e, cutoff):
        r = 2 * math.pi * cutoff * t_e
        return r / (r + 1)

    def exponential_smoothing(self, a, x, x_prev):
        return a * x + (1 - a) * x_prev

    def __call__(self, t, x):
        """Compute the filtered signal."""
        t_e = t - self.t_prev
        
        if t_e <= 0:
            return self.x_prev
            
        # The filtered derivative of the signal.
        a_d = self.smoothing_factor(t_e, self.d_cutoff)
        dx = (x - self.x_prev) / t_e
        dx_hat = self.exponential_smoothing(a_d, dx, self.dx_prev)

        # The filtered signal.
        cutoff = self.min_cutoff + self.beta * abs(dx_hat)
        a = self.smoothing_factor(t_e, cutoff)
        x_hat = self.exponential_smoothing(a, x, self.x_prev)

        # Memorize the previous values.
        self.x_prev = x_hat
        self.dx_prev = dx_hat
        self.t_prev = t

        return x_hat

class CursorSmoother:
    def __init__(self, min_cutoff=0.2, beta=0.05):
        """
        min_cutoff: Decrease for more smoothing at low speeds (less jitter).
        beta: Increase for more responsiveness at high speeds (less lag).
        """
        self.filter_x = None
        self.filter_y = None
        self.min_cutoff = min_cutoff
        self.beta = beta

    def smooth(self, target_x, target_y):
        t = time.time()
        
        if self.filter_x is None or self.filter_y is None:
            self.filter_x = OneEuroFilter(t, target_x, min_cutoff=self.min_cutoff, beta=self.beta)
            self.filter_y = OneEuroFilter(t, target_y, min_cutoff=self.min_cutoff, beta=self.beta)
            return target_x, target_y
            
        smoothed_x = self.filter_x(t, target_x)
        smoothed_y = self.filter_y(t, target_y)
        
        return int(smoothed_x), int(smoothed_y)
