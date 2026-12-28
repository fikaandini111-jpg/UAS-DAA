import time
import tracemalloc


def measure(function, *args, **kwargs):
    """Mengukur waktu dan peak memory fungsi; mengembalikan hasil dan metrik."""
    tracemalloc.start()
    start = time.perf_counter()
    result = function(*args, **kwargs)
    elapsed_ms = (time.perf_counter() - start) * 1000
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, {
        "time_ms": elapsed_ms,
        "memory_mb": peak / (1024 * 1024),
    }


def print_metric(name, metrics):
    print(f"{name}: {metrics['time_ms']:.3f} ms | peak {metrics['memory_mb']:.3f} MB")
