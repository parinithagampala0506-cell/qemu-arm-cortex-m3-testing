# Experimental Results

## 1. Baseline Functional Testing

Platform: QEMU lm3s6965evb
Processor: ARM Cortex-M3
Compiler: ARM GCC 14.2.1
Test framework: pytest 9.0.2

| Test | Result |
|---|---|
| UART | PASS |
| Memory | PASS |
| State machine | PASS |
| SysTick | PASS |
| HardFault | PASS |

Firmware functional tests: 5
Passed: 5
Failed: 0

Host-side transcript validator: 7 tests passed
Earlier combined baseline pytest suite: 12 passed in 0.12 seconds
Later fresh verification on 2026-12-02: firmware tests 5 passed in 0.10 seconds; validator tests 7 passed in 0.04 seconds (separate runs).
QEMU launch-to-DONE time recorded in the earlier baseline run: 0.065094 seconds

## 2. Repeatability Experiment

Number of runs: 20
Runs reaching DONE: 20
All five PASS markers present in every run: True
Identical normalized UART output: True

Minimum host execution time: 0.042208 seconds
Maximum host execution time: 0.096528 seconds
Mean host execution time: 0.054167 seconds
Median host execution time: 0.051684 seconds
Sample standard deviation: 0.011419 seconds
Coefficient of variation: 21.08%

95% confidence interval for mean:
0.048822 to 0.059511 seconds

Note: These are host-side QEMU launch-to-DONE times,
not Cortex-M cycle-accurate timing measurements.

## 3. Seeded Defect Detection — 2026-12-02

A controlled experiment was conducted using the current working-tree
firmware and updated pytest harness.

| Configuration | Defect | Observed firmware test result |
|---|---|---|
| BUG=1 | Memory initialization defect | 4 passed, 1 failed (memory) |
| BUG=2 | Incorrect state transition | 4 passed, 1 failed (statemachine) |
| BUG=3 | SysTick interrupt disabled | 4 passed, 1 failed (systick) |
| BUG=4 | Excessively long SysTick reload | 4 passed, 1 failed (systick) |
| BUG=5 | HardFault trigger omitted | 4 passed, 1 failed (hardfault) |

Seeded defects tested: 5
Seeded defects detected: 5
Observed detection rate for this seeded-defect set: 100% (5/5)

Each defect generated the expected FAIL marker. The corresponding
functional test failed, while the four unaffected firmware tests
passed. The host-side transcript validator accepted each
structurally valid transcript.

The baseline BUG=0 run passed all five firmware tests (5 passed
in 0.10 seconds). The seven host-side validator tests passed in a
separate run (7 passed in 0.04 seconds). These were separate runs,
not one combined 12-test run.

The five historical defect captures from v1.0.0 remain separate.
The new experiment was performed in the current working tree and
does not retroactively change historical v1.0.0 or v1.0.1 releases.

The UART-disable investigation set UART_CTL to zero and produced
TEST:uart:FAIL, although QEMU continued to display serial output.
It is separate from the five seeded defects. BUG=7, which initialized
the SysTick counter to one, was unsuccessful and is excluded from
the 5/5 result. See `uart_disable_investigation.md`.

See `seeded_defect_pytest_results.md` for the detailed run records
and individual QEMU execution times.
