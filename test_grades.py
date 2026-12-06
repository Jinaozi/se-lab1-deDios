From grades import average

def test_normal_list():
    assert acerage ([80, 90, 100]) == 90

def test_single_grade():
    assert average([75]) == 75

def test_empty_list():
    assert average([]) == 0

def test_decimal_result():
    assert average([70, 85]) == 77.5