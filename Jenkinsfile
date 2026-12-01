pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "makseeman/exam"
        IMAGE_TAG    = "latest"
        DOCKER_CREDS = "dockerhub-creds"
    }

    stages {
        stage('1. Unit Tests') {
            steps {
                sh 'python3 -m unittest discover -v'
            }
        }

        stage('2. Build Docker Image') {
            steps {
                sh "docker build -t ${DOCKER_IMAGE}:${IMAGE_TAG} ."
            }
        }

        stage('3. Push to DockerHub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: "${DOCKER_CREDS}",
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh 'echo $DOCKER_PASS | docker login -u $DOCKER_USER --password-stdin'
                    sh "docker push ${DOCKER_IMAGE}:${IMAGE_TAG}"
                }
            }
        }
    }

    post {
        always {
            sh 'docker logout'
        }
        success {
            echo 'Успіх! Тести пройдені, образ зібрано та завантажено на DockerHub.'
        }
        failure {
            echo 'Помилка виконання конвеєра!'
        }
    }
}