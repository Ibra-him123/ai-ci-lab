import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600

df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": rng.normal(0.0, 1.5, n),
    "author_recent_commits": rng.integers(1, 25, n),
})

score = (
    0.04 * df["files_changed"]
    + 0.0015 * df["lines_changed"]
    + 0.25 * df["deps_updated"]
    + 0.35 * df["test_duration_trend"]
    + 0.05 * df["author_recent_commits"]
    - 3.8
    + rng.normal(0, 0.5, n)
)
probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)
df.to_csv("ml/build_history.csv", index=False)

tests = {
    "test_parse_orders": 0.0,
    "test_order_total": 0.0,
    "test_network_sync": 0.35,
    "test_cache_expiry": 0.40,
    "test_db_timeout": 0.30,
}

rows = []
for test_name, fail_prob in tests.items():
    for run in range(1, 21):
        res = "fail" if rng.random() < fail_prob else "pass"
        rows.append({"test": test_name, "run": run, "result": res})

pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)
