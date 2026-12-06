
def greet():
    return "Hello from Jenkins CI/CD! Automatic deployment pipeline is working."

def devops_message():
    return "Code pushed to GitHub. Jenkins is testing and building the Docker image!"

if __name__ == "__main__":
    print(greet())
    print(devops_message())

