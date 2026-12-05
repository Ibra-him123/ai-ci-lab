# Build Failure Model Evaluation

| Feature Set | Model | Precision | Recall | False Alarm Rate |
| :--- | :--- | :---: | :---: | :---: |
| **3 Features** (Baseline) | Logistic Regression | 0.688 | 0.314 | 0.043 |
| **3 Features** (Baseline) | Random Forest | 0.560 | 0.400 | 0.096 |
| **5 Features** (+ `test_duration_trend`, `author_recent_commits`) | Logistic Regression | 0.786 | 0.564 | 0.054 |
| **5 Features** (+ `test_duration_trend`, `author_recent_commits`) | Random Forest | 0.743 | 0.667 | 0.081 |

**Selected Model:** The 5-feature classifier was saved because adding `test_duration_trend` and `author_recent_commits` substantially increased recall on failing builds while keeping the false alarm rate low.
