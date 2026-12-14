
pipeline {
    agent any

    environment {
        APP_NAME = 'numberlab-api'
        K8S_DEPLOYMENT = 'numberlab-api'
        K8S_CONTAINER = 'numberlab-api'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv/bin/pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                      -t ${APP_NAME}:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Load Image into Minikube') {
            steps {
                sh '''
                    minikube image load \
                      ${APP_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                    kubectl set image deployment/${K8S_DEPLOYMENT} \
                      ${K8S_CONTAINER}=${APP_NAME}:${BUILD_NUMBER}

                    kubectl rollout status \
                      deployment/${K8S_DEPLOYMENT} \
                      --timeout=120s
                '''
            }
        }
    }

    post {
        success {
            echo 'NumberLab deployment successful!'
        }

        failure {
            echo 'Pipeline failed. Check the stage logs.'
        }
    }
}
