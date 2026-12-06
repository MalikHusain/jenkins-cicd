from app import greet

def test_greet():
    assert greet() == "Hello from Jenkins CI/CD!"

if __name__ == "__main__":
    test_greet()
    print("Hello! Welcome to Jenkins CI/CD!")

    print("All tests passed!")
