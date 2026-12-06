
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
                echo 'Deploying application with automatic rollback'

                sh '''
                    set -eu

                    IMAGE="malikhusain/jenkins-python-app:${BUILD_NUMBER}"
                    CONTAINER="jenkins-python-app"
                    PREVIOUS_IMAGE=""

                    # Capture the currently deployed image
                    if docker container inspect "$CONTAINER" >/dev/null 2>&1; then
                        PREVIOUS_IMAGE=$(docker inspect \
                            --format='{{.Config.Image}}' "$CONTAINER")
                        echo "Previous image: $PREVIOUS_IMAGE"
                    fi

                    # Download the new image before replacing anything
                    docker pull "$IMAGE"

                    # Replace the existing application
                    docker rm -f "$CONTAINER" || true

                    docker run -d \
                        --name "$CONTAINER" \
                        --restart unless-stopped \
                        -p 5001:5001 \
                        "$IMAGE"

                    echo "Checking new deployment health..."

                    # Check new application
                    for i in $(seq 1 15); do
                        if curl -fsS http://localhost:5001/health; then
                            echo "New deployment successful!"
                            exit 0
                        fi
                        sleep 2
                    done

                    echo "New deployment failed!"
                    docker logs "$CONTAINER" || true

                    # Remove failed container
                    docker rm -f "$CONTAINER" || true

                    # Restore previous version
                    if [ -n "$PREVIOUS_IMAGE" ]; then
                        echo "Rolling back to: $PREVIOUS_IMAGE"

                        docker run -d \
                            --name "$CONTAINER" \
                            --restart unless-stopped \
                            -p 5001:5001 \
                            "$PREVIOUS_IMAGE"

                        for i in $(seq 1 15); do
                            if curl -fsS http://localhost:5001/health; then
                                echo "Rollback successful!"
                                exit 1
                            fi
                            sleep 2
                        done

                        echo "Rollback health check failed!"
                        docker logs "$CONTAINER" || true
                    else
                        echo "No previous image available for rollback."
                    fi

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
