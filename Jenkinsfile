
pipeline {
    agent any

    environment {
        DOCKERHUB_USER = 'burhan2812'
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
                      dotnet test cartservice.tests.csproj
                '''
            }
        }

        stage('Build and Push All Images') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    sh '''
                        set -e

                        echo "$DOCKER_TOKEN" | docker login \
                          -u "$DOCKER_USER" --password-stdin

                        trap 'docker logout' EXIT

                        while IFS='|' read -r SERVICE DOCKERFILE CONTEXT
                        do
                            echo "Building $SERVICE"

                            docker build \
                              -t "$DOCKERHUB_USER/$SERVICE:$BUILD_NUMBER" \
                              -t "$DOCKERHUB_USER/$SERVICE:latest" \
                              -f "$DOCKERFILE" "$CONTEXT"

                            echo "Pushing $SERVICE"

                            docker push "$DOCKERHUB_USER/$SERVICE:$BUILD_NUMBER"
                            docker push "$DOCKERHUB_USER/$SERVICE:latest"

                            echo "Cleaning temporary Docker build cache..."
                            docker builder prune -af


                        done <<'EOF'
frontend|src/frontend/Dockerfile|src/frontend
cartservice|src/cartservice/src/Dockerfile|src/cartservice/src
checkoutservice|src/checkoutservice/Dockerfile|src/checkoutservice
currencyservice|src/currencyservice/Dockerfile|src/currencyservice
emailservice|src/emailservice/Dockerfile|src/emailservice
paymentservice|src/paymentservice/Dockerfile|src/paymentservice
adservice|src/adservice/Dockerfile|src/adservice
productcatalogservice|src/productcatalogservice/Dockerfile|src/productcatalogservice
recommendationservice|src/recommendationservice/Dockerfile|src/recommendationservice
shippingservice|src/shippingservice/Dockerfile|src/shippingservice
EOF
                    '''
                }
            }
        }
        stage('Functional Testing') {
            steps {
                sh '''
                    set -e
                    mkdir -p reports

                    echo "Running Selenium functional tests..."

                    BASE_URL=http://127.0.0.1:8081 \
                    /opt/selenium-venv/bin/pytest \
                      -v tests/functional/test_storefront.py \
                      --junitxml=reports/selenium-results.xml
                '''
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/selenium-results.xml',
                  allowEmptyResults: true
        }
        success {
            echo 'All microservice images built and pushed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
