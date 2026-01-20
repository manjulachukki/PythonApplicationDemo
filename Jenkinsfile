
pipeline {
  agent {
    // Use a container that already has Python
    docker {
      image 'python:3.11-slim'
      // (Optional) mount Docker socket if you later build Docker images
      // args '-v /var/run/docker.sock:/var/run/docker.sock'
    }
  }

  options {
    ansiColor('xterm')
    timestamps()
    buildDiscarder(logRotator(numToKeepStr: '20'))
    timeout(time: 20, unit: 'MINUTES')
  }

  environment {
    // Adjust if your app expects specific env vars
    APP_ENV = 'dev'
    PIP_DISABLE_PIP_VERSION_CHECK = '1'
    PYTHONDONTWRITEBYTECODE = '1'
    PYTHONUNBUFFERED = '1'
  }

  stages {
    stage('Checkout') {
      steps {
        // If private, add: credentialsId: 'github-creds-id'
        git url: 'https://github.com/manjulachukki/PythonApplicationDemo.git', branch: 'main'
      }
    }

    stage('Prepare venv') {
      steps {
        sh '''
          set -euxo pipefail
          python --version
          python -m venv venv
          . venv/bin/activate
          python --version
          pip install --upgrade pip wheel setuptools
        '''
      }
    }

    stage('Install Dependencies') {
      when { expression { return fileExists('requirements.txt') } }
      steps {
        sh '''
          set -euxo pipefail
          . venv/bin/activate
          pip install -r requirements.txt --no-cache-dir
        '''
      }
    }

    stage('Run (App)') {
      steps {
        sh '''
          set -euxo pipefail
          . venv/bin/activate
          # Adjust entry point if different; add args as needed
          if [ -f app.py ]; then
            python app.py
          else
            echo "app.py not found. Listing files for debugging:"; ls -la
            exit 2
          fi
        '''
      }
    }

    stage('Run (Tests) - optional') {
      when { expression { return fileExists('tests') || fileExists('pytest.ini') } }
      steps {
        sh '''
          set -euxo pipefail
          . venv/bin/activate
          pip install pytest pytest-html
          pytest -q --maxfail=1 --disable-warnings \
                 --junitxml=reports/pytest-junit.xml \
                 --html=reports/pytest-report.html || true
        '''
      }
    }
  }

  post {
    always {
      archiveArtifacts artifacts: 'reports/**/*, **/*.log', allowEmptyArchive: true
      junit testResults: 'reports/pytest-junit.xml', allowEmptyResults: true
    }
    success { echo '✅ Build completed successfully.' }
    failure { echo '❌ Build failed. Check the failed stage above.' }
  }
}
``
