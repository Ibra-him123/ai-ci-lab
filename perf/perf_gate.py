import json
import sys

with open("perf/baseline.json") as f:
    baseline = json.load(f)["p95_ms"]

with open("perf/current.json") as f:
    current = json.load(f)["p95_ms"]

if current > baseline * 1.10:
    print(f"Performance FAILED: current p95 ({current}ms) is >10% worse than baseline ({baseline}ms)")
    sys.exit(1)

print(f"Performance OK (baseline: {baseline}ms, current: {current}ms)")
