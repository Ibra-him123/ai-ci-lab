import json
import sys
import time
from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(20000)]

for _ in range(20):
    parse_orders(SAMPLE)

times = []
for _ in range(150):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    end = time.perf_counter()
    times.append((end - start) * 1000)

times.sort()
p95 = times[int(0.95 * 150) - 1]

with open(sys.argv[1], "w") as f:
    json.dump({"p95_ms": round(p95, 4)}, f)