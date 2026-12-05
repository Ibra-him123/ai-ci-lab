import pandas as pd

df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])
df["fail"] = (df["result"] == "fail").astype(int)

results = []
for test, group in df.groupby("test"):
    flips = (group["fail"].diff().fillna(0) != 0).sum()
    flip_rate = flips / (len(group) - 1)
    results.append((test, flip_rate))

results.sort(key=lambda x: x[1], reverse=True)

quarantine = []
for test, rate in results:
    print(f"{test}: flip rate = {rate:.2f}")
    if rate >= 0.20:
        quarantine.append(test)

with open("quarantine.txt", "w") as f:
    for test in quarantine:
        f.write(test + "\n")
