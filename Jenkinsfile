pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh 'venv/bin/python -m pytest -v'
            }
        }

        stage('Build') {
            steps {
                sh 'docker compose -p bmw-ci build'
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker compose -p bmw-ci up -d'
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                    curl -f --retry 10 --retry-all-errors \
                    --retry-delay 2 --max-time 5 \
                    http://127.0.0.1:5000/health
                '''
            }
        }
    }
}
