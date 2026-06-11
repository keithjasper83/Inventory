import time
import uuid

def with_import_inside(n):
    start = time.perf_counter()
    for _ in range(n):
        import uuid
        x = uuid.uuid4()
    return time.perf_counter() - start

def with_import_outside(n):
    start = time.perf_counter()
    for _ in range(n):
        x = uuid.uuid4()
    return time.perf_counter() - start

n = 1000000
time_inside = with_import_inside(n)
time_outside = with_import_outside(n)

print(f"Time with import inside: {time_inside:.4f}s")
print(f"Time with import outside: {time_outside:.4f}s")
print(f"Improvement: {((time_inside - time_outside) / time_inside) * 100:.2f}%")
