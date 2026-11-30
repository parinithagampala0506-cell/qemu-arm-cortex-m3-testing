import subprocess
import selectors
import time
import os
import statistics

RUNS = 20
results = []
times = []

for run in range(1, RUNS + 1):
    process = subprocess.Popen(
        [
            "qemu-system-arm",
            "-machine", "lm3s6965evb",
            "-kernel", "fw.elf",
            "-display", "none",
            "-serial", "stdio",
            "-monitor", "none"
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT
    )

    selector = selectors.DefaultSelector()
    selector.register(process.stdout, selectors.EVENT_READ)

    output = b""
    start = time.perf_counter()

    try:
        while b"DONE" not in output:
            events = selector.select(timeout=2)

            if not events:
                raise RuntimeError("QEMU timed out")

            chunk = os.read(process.stdout.fileno(), 4096)

            if not chunk:
                raise RuntimeError("QEMU exited before DONE")

            output += chunk

        elapsed = time.perf_counter() - start

    finally:
        selector.close()
        process.terminate()
        process.wait()
        process.stdout.close()

    transcript = output.split(b"DONE", 1)[0] + b"DONE"
    transcript = transcript.replace(b"\r\n", b"\n")
    results.append(transcript)
    times.append(elapsed)

    print(f"Run {run}: DONE in {elapsed:.6f} seconds")

identical = all(result == results[0] for result in results)

print("\n========== REPEATABILITY RESULTS ==========")
print("Total runs:", RUNS)
print("Identical UART output:", identical)
print("Minimum time:", round(min(times), 6), "seconds")
print("Maximum time:", round(max(times), 6), "seconds")
print("Average time:", round(statistics.mean(times), 6), "seconds")
print("Standard deviation:", round(statistics.stdev(times), 6), "seconds")
