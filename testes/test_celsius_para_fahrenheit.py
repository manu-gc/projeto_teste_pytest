from celsius_para_fahrenheit import celsius_para_fahrenheit

def test_zero():
    assert celsius_para_fahrenheit(0) == 32

def test_100():
    assert celsius_para_fahrenheit(100) == 212

def test_25():
    assert celsius_para_fahrenheit(25) == 77
