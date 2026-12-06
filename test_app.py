
from app import greet, devops_message

def test_greet():
    assert greet() == "Hello from Jenkins CI/CD! Automatic deployment pipeline is working."

def test_greet_returns_string():
    assert isinstance(greet(), str)

def test_greet_not_empty():
    assert greet() != ""

def test_devops_message():
    assert "Jenkins" in devops_message()

