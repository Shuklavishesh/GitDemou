#Any file start with test_
#PYTEST METHOD NAMES should start with test
#any code should wrapped in the method
#method name should have the sense.
#-k stans for the method execution , -s logs in output , -v stand for more info metadata.
#if any file run sepratly py.test <filename>
#you can mark (tag) tests @pytest.mark.smoke and then run with -m
#you can skip tests with @pytest.mark.skip
#@pytest.mark.xfail
#fixtures are used as setup and tear down method for testcases- conftest file to generalize
#fixture and make it available to all test cases (fixture name into paarmeters of method)
#datadriven and parameterization can be done  with return statements in tuple format
#when you define  fixture scope to class only, it will run once before class initiated and at the end.
import pytest 


@pytest.mark.smoke 

def test_firstProgram():
    print("Hello")
    
    
@pytest.mark.xfail
 
def test_SecondGreetCreditCard():
    print("Good Morning")
    
def test_crossBrowser(crossBrowser):
    print(crossBrowser)
    
    