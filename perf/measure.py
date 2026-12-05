import json
import sys
import time
import tracemalloc
from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(20000)]

for _ in range(20):
    parse_orders(SAMPLE)

tracemalloc.start()
times = []
for _ in range(150):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    end = time.perf_counter()
    times.append((end - start) * 1000)

_, peak_mem = tracemalloc.get_traced_memory()
tracemalloc.stop()

times.sort()
p95 = times[int(0.95 * 150) - 1]
p99 = times[int(0.99 * 150) - 1]

with open(sys.argv[1], "w") as f:
    json.dump({
        "p95_ms": round(p95, 4),
        "p99_ms": round(p99, 4),
        "peak_mem_kb": round(peak_mem / 1024, 2),
    }, f)
