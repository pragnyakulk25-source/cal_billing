from billing import calculate_bill
def test_calculate_bill():
    result = calculate_bill(1000, 1500, 20000, 1000, 1000)
    assert result==24500
def test_zero_bill():
    result = calculate_bill(0,0,0,0,0)
    assert result == 0