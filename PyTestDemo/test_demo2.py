import pytest

@pytest.mark.smoke 
#@pytest.mark.skip 

def test_firstProgram():
    msg = "Hello"
    assert msg == "Hi", "Test case failed: strings do not match"
    
def test_SecondCreditCard():
    a = 4
    b = 5
    
    assert a + 5 == 9, "test is failed"