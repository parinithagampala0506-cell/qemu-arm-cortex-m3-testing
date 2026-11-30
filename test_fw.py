import subprocess
import pytest

def run_qemu():
    cmd = [
        "qemu-system-arm",
        "-machine", "lm3s6965evb",
        "-kernel", "fw.elf",
        "-display", "none",
        "-serial", "stdio",
        "-monitor", "none"
    ]

    p = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    try:
        output, _ = p.communicate(timeout=3)
    except subprocess.TimeoutExpired:
        p.kill()
        output, _ = p.communicate()

    if "DONE" not in output:
        raise RuntimeError("Firmware did not reach DONE:\n" + output)

    return output

@pytest.fixture(scope="module")
def output():
    return run_qemu()

@pytest.mark.parametrize("test_name", [
    "uart",
    "memory",
    "statemachine",
    "systick",
    "hardfault"
])
def test_firmware(output, test_name):
    assert f"TEST:{test_name}:PASS" in output
