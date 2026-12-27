
pipeline {
    agent any

    environment {
        DOCKERHUB_USER = 'burhan2812'
        IMAGE_NAME = 'cartservice'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Repository checked out from GitHub.'
                sh 'git status'
            }
        }
      stage('Unit Tests') {
    steps {
        sh '''
            docker run --rm \
              -v "$WORKSPACE/src/cartservice:/src" \
              -w /src/tests \
              mcr.microsoft.com/dotnet/sdk:11.0.101-resolute \
              dotnet test cartservice.tests.csproj \
              --logger "console;verbosity=normal"
        '''
    }
}

        stage('Build Cartservice Image') {
            steps {
                sh '''
                    docker build \
                      -t ${DOCKERHUB_USER}/${IMAGE_NAME}:${BUILD_NUMBER} \
                      -t ${DOCKERHUB_USER}/${IMAGE_NAME}:latest \
                      -f src/cartservice/src/Dockerfile \
                      src/cartservice/src
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_TOKEN" | docker login \
                          -u "$DOCKER_USER" --password-stdin

                        docker push ${DOCKERHUB_USER}/${IMAGE_NAME}:${BUILD_NUMBER}
                        docker push ${DOCKERHUB_USER}/${IMAGE_NAME}:latest

                        docker logout
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Cartservice image built and pushed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
