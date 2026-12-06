from app import greet


def test_greet():
    assert greet() == "Hello from Jenkins CI/CD!"


def test_greet_returns_string():
    assert isinstance(greet(), str)


def test_greet_not_empty():
    assert greet() != ""
