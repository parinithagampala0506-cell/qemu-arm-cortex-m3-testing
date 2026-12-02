import csv
import hashlib
import os
import selectors
import statistics
import subprocess
import time

RUNS = 20
SAFETY_TIMEOUT = 10.0

EXPECTED_MARKERS = [
    b"TEST:uart:PASS",
    b"TEST:memory:PASS",
    b"TEST:statemachine:PASS",
    b"TEST:systick:PASS",
    b"TEST:hardfault:PASS",
]

times = []
transcripts = []

def run_qemu():
    process = subprocess.Popen(
        [
            "qemu-system-arm",
            "-icount", "shift=0,align=off,sleep=off",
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
    output = b""
    start = time.perf_counter()
    deadline = start + SAFETY_TIMEOUT

    try:
        selector.register(process.stdout, selectors.EVENT_READ)

        while b"DONE" not in output:
            remaining = deadline - time.perf_counter()

            if remaining <= 0:
                raise RuntimeError("QEMU safety timeout")

            events = selector.select(timeout=remaining)

            if not events:
                raise RuntimeError("QEMU safety timeout")

            chunk = os.read(process.stdout.fileno(), 4096)

            if not chunk:
                raise RuntimeError("QEMU exited before DONE")

            output += chunk

        elapsed = time.perf_counter() - start

    finally:
        selector.close()

        if process.poll() is None:
            process.terminate()

        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()

        process.stdout.close()

    transcript = output.split(b"DONE", 1)[0] + b"DONE"
    transcript = transcript.replace(b"\r\n", b"\n")

    if b":FAIL" in transcript:
        raise RuntimeError("Firmware reported a FAIL marker")

    for marker in EXPECTED_MARKERS:
        if marker not in transcript:
            raise RuntimeError(
                f"Missing expected marker: {marker.decode()}"
            )

    return elapsed, transcript


print("Starting QEMU -icount repeatability experiment...")
print(f"Total runs: {RUNS}\n")

for run in range(1, RUNS + 1):
    elapsed, transcript = run_qemu()

    times.append(elapsed)
    transcripts.append(transcript)

    print(f"Run {run}: DONE in {elapsed:.6f} seconds")

identical = all(t == transcripts[0] for t in transcripts)

mean_time = statistics.mean(times)
median_time = statistics.median(times)
std_dev = statistics.stdev(times)
minimum = min(times)
maximum = max(times)

# 95% confidence interval using Student's t distribution,
# with 19 degrees of freedom for 20 measurements.
t_critical = 2.093024
margin = t_critical * std_dev / (RUNS ** 0.5)

cv = (std_dev / mean_time) * 100 if mean_time else 0

os.makedirs("results", exist_ok=True)

with open("results/repeatability_icount.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["run", "elapsed_seconds", "uart_sha256"])

    for index, (elapsed, transcript) in enumerate(
        zip(times, transcripts), start=1
    ):
        digest = hashlib.sha256(transcript).hexdigest()
        writer.writerow([index, f"{elapsed:.9f}", digest])

print("\n========== REPEATABILITY RESULTS ==========")
print("Total runs:", RUNS)
print("All runs reached DONE: True")
print("All five PASS markers present in every run: True")
print("Identical UART output:", identical)
print("Minimum time:", f"{minimum:.6f}", "seconds")
print("Maximum time:", f"{maximum:.6f}", "seconds")
print("Mean time:", f"{mean_time:.6f}", "seconds")
print("Median time:", f"{median_time:.6f}", "seconds")
print("Sample standard deviation:", f"{std_dev:.6f}", "seconds")
print("Coefficient of variation:", f"{cv:.2f}%")
print(
    "95% confidence interval for mean:",
    f"{mean_time - margin:.6f} to {mean_time + margin:.6f}",
    "seconds"
)
print("\nCSV saved: results/repeatability_icount.csv")
