import os
import re
import selectors
import subprocess
import time

import pytest

SAFETY_TIMEOUT = 10.0

EXPECTED_TESTS = [
    "uart",
    "memory",
    "statemachine",
    "systick",
    "hardfault",
]


def validate_transcript(transcript):
    lines = [line.strip() for line in transcript.splitlines()]

    # Check boot and completion markers.
    assert lines.count("BOOT") == 1, "BOOT marker missing or duplicated"
    assert lines.count("DONE") == 1, "DONE marker missing or duplicated"

    # Accept either PASS or FAIL, but require exactly the five
    # expected test markers in the correct order.
    markers = re.findall(
        r"TEST:([A-Za-z0-9_]+):(PASS|FAIL)",
        transcript
    )

    received_names = [name for name, status in markers]

    assert received_names == EXPECTED_TESTS, (
        f"Unexpected test markers.\\n"
        f"Expected: {EXPECTED_TESTS}\\n"
        f"Received: {received_names}"
    )

    # Verify execution ordering.
    boot_position = lines.index("BOOT")
    done_position = lines.index("DONE")

    marker_positions = [
        next(
            i for i, line in enumerate(lines)
            if re.fullmatch(
                rf"TEST:{name}:(PASS|FAIL)",
                line
            )
        )
        for name in EXPECTED_TESTS
    ]

    assert boot_position < marker_positions[0], (
        "BOOT must occur before test markers"
    )
    assert marker_positions == sorted(marker_positions), (
        "Test markers are out of order"
    )
    assert marker_positions[-1] < done_position, (
        "All test markers must occur before DONE"
    )

    return True


def run_qemu():
    cmd = [
        "qemu-system-arm",
        "-machine", "lm3s6965evb",
        "-kernel", "fw.elf",
        "-display", "none",
        "-serial", "stdio",
        "-monitor", "none"
    ]

    process = subprocess.Popen(
        cmd,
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
                raise RuntimeError(
                    "QEMU safety timeout: firmware did not reach DONE.\n"
                    + output.decode(errors="replace")
                )

            events = selector.select(timeout=remaining)

            if not events:
                raise RuntimeError(
                    "QEMU safety timeout: firmware did not reach DONE.\n"
                    + output.decode(errors="replace")
                )

            chunk = os.read(process.stdout.fileno(), 4096)

            if not chunk:
                raise RuntimeError(
                    "QEMU exited before DONE.\n"
                    + output.decode(errors="replace")
                )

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

    transcript = output.decode(errors="replace")

    validate_transcript(transcript)

    print(f"\nQEMU reached DONE in {elapsed:.6f} seconds")
    print("Independent host-side transcript validation: PASSED")

    return transcript


@pytest.fixture(scope="module")
def output():
    return run_qemu()


@pytest.mark.parametrize("test_name", EXPECTED_TESTS)
def test_firmware(output, test_name):
    assert f"TEST:{test_name}:PASS" in output
