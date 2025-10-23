pipeline {
  agent any

  environment {
    IMAGE_NAME = "${env.DOCKER_IMAGE_NAME ?: 'your_dockerhub_user/research-app'}"
    IMAGE_TAG  = "${env.BUILD_NUMBER}"
    DOCKERHUB_CREDENTIALS_ID = "${env.DOCKERHUB_CREDENTIALS_ID ?: 'dockerhub-creds'}"
  }

  options {
    timestamps()
    ansiColor('xterm')
  }

  stages {
    stage('Checkout') {
      steps {
        // Прямое подключение к GitHub без checkout scm
        git branch: 'main', url: 'https://github.com/tims1337/ass5tim.git'
        sh 'git --version || true'
        sh 'python3 --version || true'
        sh 'docker --version || true'
      }
    }

    stage('Unit Tests') {
      agent {
        docker {
          image 'python:3.11-slim'
          args  '-u root'
        }
      }
      steps {
        sh '''
          python -m pip install --upgrade pip
          pip install -r requirements.txt || true
          pip install -r requirements-dev.txt
          mkdir -p reports/junit
          pytest -q --junitxml=reports/junit/junit.xml
        '''
      }
      post {
        always {
          junit 'reports/junit/*.xml'
          archiveArtifacts artifacts: 'reports/**/*', allowEmptyArchive: true
        }
      }
    }

    stage('Build Docker Image') {
      steps {
        sh '''
          echo "Building image: $IMAGE_NAME:$IMAGE_TAG"
          docker build -t $IMAGE_NAME:$IMAGE_TAG .
          docker tag $IMAGE_NAME:$IMAGE_TAG $IMAGE_NAME:latest
        '''
      }
    }

    stage('Push to Docker Hub (optional)') {
      when {
        expression { return env.PUSH_IMAGE?.toBoolean() }
      }
      steps {
        withCredentials([usernamePassword(credentialsId: "${DOCKERHUB_CREDENTIALS_ID}", usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
          sh '''
            echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
            docker push $IMAGE_NAME:$IMAGE_TAG
            docker push $IMAGE_NAME:latest
          '''
        }
      }
    }

    stage('Deploy to Minikube (optional)') {
      when {
        allOf {
          expression { return env.DEPLOY_TO_MINIKUBE?.toBoolean() }
          expression { return fileExists('k8s/deployment.yaml') }
        }
      }
      steps {
        sh '''
          kubectl apply -f k8s/deployment.yaml
          kubectl apply -f k8s/service.yaml
          kubectl rollout status deployment/research-app
          kubectl get pods -o wide
        '''
      }
    }
  }

  post {
    success {
      echo "Pipeline finished successfully."
    }
    always {
      archiveArtifacts artifacts: 'Dockerfile, Jenkinsfile, k8s/*.yaml', allowEmptyArchive: true
    }
  }
}
