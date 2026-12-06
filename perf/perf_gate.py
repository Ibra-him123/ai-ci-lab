import json
import os
import sys

p95_thresh = float(os.environ.get("P95_THRESHOLD", 1.10))
p99_thresh = float(os.environ.get("P99_THRESHOLD", 1.25))
mem_thresh = float(os.environ.get("MEM_THRESHOLD", 1.10))

with open("perf/baseline.json") as f:
    base = json.load(f)
with open("perf/current.json") as f:
    curr = json.load(f)

failed = False
if curr.get("p95_ms", 0) > base.get("p95_ms", 0) * p95_thresh:
    print(f"FAIL p95: {curr['p95_ms']}ms > {base['p95_ms'] * p95_thresh:.4f}ms")
    failed = True
if "p99_ms" in base and curr.get("p99_ms", 0) > base["p99_ms"] * p99_thresh:
    print(f"FAIL p99: {curr['p99_ms']}ms > {base['p99_ms'] * p99_thresh:.4f}ms")
    failed = True
if "peak_mem_kb" in base and curr.get("peak_mem_kb", 0) > base["peak_mem_kb"] * mem_thresh:
    print(f"FAIL Memory: {curr['peak_mem_kb']}KB > {base['peak_mem_kb'] * mem_thresh:.2f}KB")
    failed = True

if failed:
    sys.exit(1)

print(f"Performance OK: {curr}")
