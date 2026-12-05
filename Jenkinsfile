pipeline {
  agent any
  environment {
    P95_THRESHOLD = '1.15'
    P99_THRESHOLD = '1.25'
    MEM_THRESHOLD = '1.15'
  }
  stages {
    stage('Install') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install -r requirements.txt
        '''
      }
    }
    stage('Risk Score') {
      steps {
        sh '''
          . .venv/bin/activate
          git fetch origin +refs/heads/main:refs/remotes/origin/main
          python ml/generate_history.py
          python ml/train.py
          python ml/predict_risk.py origin/main
          python ml/flaky.py
        '''
        script {
          env.RISK = readFile('risk_level.txt').trim()
        }
      }
    }
    stage('Checks') {
      parallel {
        stage('Lint') {
          steps {
            sh '''
              . .venv/bin/activate
              flake8 app tests --max-line-length 100
            '''
          }
        }
        stage('Tests') {
          steps {
            sh '''
              . .venv/bin/activate
              if [ "$RISK" = "LOW" ]; then
                python -m pytest tests -m core -v
              else
                python -m pytest tests -v
              fi
            '''
          }
        }
      }
    }
    stage('Performance Gate') {
      when {
        expression { env.CHANGE_ID != null }
      }
      steps {
        sh '''
          . .venv/bin/activate
          git checkout origin/main -- app
          python -m perf.measure perf/baseline.json
          git checkout HEAD -- app
          python -m perf.measure perf/current.json
          python perf/perf_gate.py
        '''
      }
    }
  }
  post {
    always {
      archiveArtifacts artifacts: 'risk_comment.md, quarantine.txt', allowEmptyArchive: true
    }
    failure {
      sh '''
        cat risk_comment.md || true
        cat quarantine.txt || true
      '''
    }
  }
}
