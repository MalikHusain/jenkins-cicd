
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
                echo 'Checking Python environment'
                sh 'python3 --version'
                sh 'docker --version'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Python application'
                sh 'python3 app.py'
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
                echo 'Running automated pytest tests'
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
                echo 'Running application inside Docker'
                sh 'docker run --rm jenkins-python-app:latest'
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
            echo 'CI Pipeline completed successfully!'
        }

        failure {
            echo 'CI Pipeline failed!'
        }
    }
}
