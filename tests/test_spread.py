import sys, os, pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import spread

def test_spread_series():
    assert spread.spread_series([10.0, 11.0], [9.0, 12.0]) == [1.0, -1.0]

def test_spread_series_len_mismatch():
    with pytest.raises(ValueError):
        spread.spread_series([1.0], [1.0, 2.0])

def test_spread_change():
    assert spread.spread_change([1.0, 3.0, 2.0]) == [0.0, 2.0, -1.0]
    assert spread.spread_change([]) == []

def test_carry():
    assert spread.carry_per_month(100.0, 112.0, 3) == pytest.approx(4.0)
    with pytest.raises(ValueError):
        spread.carry_per_month(1.0, 2.0, 0)
