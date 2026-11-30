# Experimental Results

## 1. Baseline Functional Testing

Platform: QEMU lm3s6965evb
Processor: ARM Cortex-M3
Test framework: pytest

| Test | Result |
|---|---|
| UART | PASS |
| Memory | PASS |
| State machine | PASS |
| SysTick | PASS |
| HardFault | PASS |

Total tests: 5
Passed: 5
Failed: 0
Execution time: 3.03 seconds

## 2. Repeatability Experiment

Number of runs: 20
Runs reaching DONE: 20
Identical normalized UART output: True

Minimum host execution time: 0.039961 seconds
Maximum host execution time: 0.067237 seconds
Average host execution time: 0.051390 seconds
Standard deviation: 0.007967 seconds

Note: These are host-side execution times, not
Cortex-M cycle-accurate timing measurements.

## 3. Seeded Defect Detection

| Defect | Detection test | Result |
|---|---|---|
| BUG 1: Memory initialization defect | Memory | Detected |
| BUG 2: State transition defect | State machine | Detected |
| BUG 3: SysTick interrupt defect | SysTick | Detected |
| BUG 4: SysTick reload defect | SysTick | Detected |
| BUG 5: Missing HardFault trigger | HardFault | Detected |

Total seeded defects: 5
Detected defects: 5
Detection rate: 100%

The detection rate applies only to the five seeded defects
evaluated in this experiment.
