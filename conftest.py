import pytest

@pytest.fixture(scope="session")
def fixing():
    print("Setting up session")