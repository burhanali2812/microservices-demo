
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Repository checked out from GitHub.'
                sh 'git status'
                sh 'git branch --show-current'
            }
        }

        stage('Inspect Project') {
            steps {
                echo 'Inspecting Online Boutique project...'
                sh 'ls -la'
                sh 'ls src'
            }
        }

        stage('Validate Kubernetes Manifests') {
            steps {
                echo 'Checking Kubernetes manifest files...'
                sh 'find kubernetes-manifests -type f'
            }
        }
    }

    post {
        success {
            echo 'CI pipeline completed successfully!'
        }
        failure {
            echo 'CI pipeline failed. Check the logs.'
        }
    }
}
