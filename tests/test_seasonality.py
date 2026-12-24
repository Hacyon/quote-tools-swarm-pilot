import sys, os
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import seasonality

D = [date(2024,1,15), date(2024,1,20), date(2024,2,10), date(2024,2,20)]
V = [100.0, 120.0, 200.0, 220.0]  # overall mean 160; Jan mean 110; Feb mean 210

def test_index():
    idx = seasonality.seasonal_index(D, V)
    assert abs(idx[1] - 68.75) < 1e-9
    assert abs(idx[2] - 131.25) < 1e-9

def test_peak_trough():
    assert seasonality.peak_month(D, V) == 2
    assert seasonality.trough_month(D, V) == 1

def test_empty():
    assert seasonality.seasonal_index([], []) == {}
