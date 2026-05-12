from cities import scrap

def test_to_int():
    assert scrap.to_int("123") == 123

def test_to_int_with_formatting():    
    assert scrap.to_int("1.234") == 1234
    assert scrap.to_int("5 678") == 5678
    assert scrap.to_int("9.876 543") == 9876543
    assert scrap.to_int("invalid") is None
