import random

import pytest

@pytest.fixture(scope="class")
def fixturetest():
    return "setting up"
@pytest.fixture(scope="function")
def functionleveltest():
    data=random.choice(["true","false"])
    yield data


class TestClass:
    def test_ap1(self,fixturetest):
        assert fixturetest=="setting up"

    def test_ap2(self,fixturetest):
        assert fixturetest!="abc"

@pytest.mark.parametrize("data,expected",[("true","true"),("false","false"),("true","true"),("true","true")])
def test_ambigious(data,expected):
    if data=="false":
        pytest.skip("useless test")
    else:
        print("Passed")