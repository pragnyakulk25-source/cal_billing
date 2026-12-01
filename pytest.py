
from billing import calculate_bill

def test_calculate_bill():
    assert calculate_bill(2000, 20000, 1500, 999, 799) == 25298

def test_zero_bill():
    assert calculate_bill(0, 0, 0, 0, 0) == 0

def test_single_product():
    assert calculate_bill(100, 0, 0, 0, 0) == 100
