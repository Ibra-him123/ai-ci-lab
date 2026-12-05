import os
import subprocess
import sys
import joblib
import pandas as pd

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]


def diff_features(base):
    out = subprocess.run(
        ["git", "diff", "--numstat", f"{base}...HEAD"],
        capture_output=True, text=True, check=True
    ).stdout

    files_changed = 0
    lines_changed = 0
    deps_updated = 0

    for line in out.strip().splitlines():
        if not line:
            continue
        parts = line.split("\t")
        files_changed += 1
        added = int(parts[0]) if parts[0] != "-" else 0
        deleted = int(parts[1]) if parts[1] != "-" else 0
        lines_changed += added + deleted
        if parts[2] == "requirements.txt":
            deps_updated += added

    commit_count = int(subprocess.run(
        ["git", "rev-list", "--count", "HEAD"],
        capture_output=True, text=True, check=True
    ).stdout.strip())

    return {
        "files_changed": files_changed,
        "lines_changed": lines_changed,
        "deps_updated": deps_updated,
        "test_duration_trend": 0.15,
        "author_recent_commits": min(commit_count, 25),
    }


feats = diff_features(sys.argv[1] if len(sys.argv) > 1 else "origin/main")
model = joblib.load("ml/model.joblib")
X = pd.DataFrame([feats])[FEATURES]
prob = model.predict_proba(X)[0][1]

if prob < 0.30:
    level = "LOW"
elif prob < 0.60:
    level = "MEDIUM"
else:
    level = "HIGH"

if hasattr(model, "coef_"):
    impacts = {feat: model.coef_[0][i] * feats[feat] for i, feat in enumerate(FEATURES)}
else:
    impacts = {feat: model.feature_importances_[i] * feats[feat] for i, feat in enumerate(FEATURES)}
top_reasons = sorted(impacts.items(), key=lambda x: x[1], reverse=True)[:2]

summary = f"Build risk: {level} ({prob:.2f})\n"
reasons_txt = "\n".join([f"- {k}: {feats[k]}" for k, _ in top_reasons])
print(summary + reasons_txt)

with open("risk_level.txt", "w") as f:
    f.write(level + "\n")

with open("risk_comment.md", "w") as f:
    f.write(f"### AI Build Risk Report\n**{summary.strip()}**\n\n**Top Contributing Factors:**\n{reasons_txt}\n")

github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with open(github_output, "a") as f:
        f.write(f"level={level}\n")
