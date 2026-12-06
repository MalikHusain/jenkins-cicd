
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Environment') {
            steps {
                echo 'Checking Python and Docker versions'
                sh 'python3 --version'
                sh 'docker --version'
            }
        }

        stage('Build') {
            steps {
                echo 'Checking Python application syntax'
                sh 'python3 -m py_compile app.py'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing pytest'
                sh 'python3 -m venv venv'
                sh './venv/bin/pip install pytest'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated tests'
                sh './venv/bin/pytest -v --junitxml=test-results.xml'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker image'
                sh 'docker build -t jenkins-python-app:latest .'
            }
        }

        stage('Docker Run') {
            steps {
                echo 'Validating Docker image'
                sh 'docker image inspect jenkins-python-app:latest'
            }
        }

        stage('Docker Hub Push') {
            steps {
                echo 'Pushing Docker image to Docker Hub'

                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKERHUB_USER',
                        passwordVariable: 'DOCKERHUB_TOKEN'
                    )
                ]) {
                    sh '''
                        set -eu
                        set +x

                        trap 'docker logout || true' EXIT

                        printf '%s' "$DOCKERHUB_TOKEN" | \
                            docker login -u "$DOCKERHUB_USER" --password-stdin

                        docker tag jenkins-python-app:latest \
                            "$DOCKERHUB_USER/jenkins-python-app:${BUILD_NUMBER}"

                        docker tag jenkins-python-app:latest \
                            "$DOCKERHUB_USER/jenkins-python-app:latest"

                        docker push "$DOCKERHUB_USER/jenkins-python-app:${BUILD_NUMBER}"

                        docker push "$DOCKERHUB_USER/jenkins-python-app:latest"
                    '''
                }
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying application'

                sh '''
                    set -eu

                    IMAGE="malikhusain/jenkins-python-app:${BUILD_NUMBER}"

                    docker pull "$IMAGE"

                    docker rm -f jenkins-python-app || true

                    docker run -d \
                        --name jenkins-python-app \
                        --restart unless-stopped \
                        -p 5001:5001 \
                        "$IMAGE"

                    for i in $(seq 1 15); do
                        if curl -fsS http://localhost:5001/health; then
                            echo "Deployment successful!"
                            exit 0
                        fi
                        sleep 2
                    done

                    echo "Deployment failed!"
                    docker logs jenkins-python-app
                    exit 1
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'test-results.xml'
            echo 'Jenkins pipeline execution finished.'
        }

        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD Pipeline failed!'
        }
    }
}
