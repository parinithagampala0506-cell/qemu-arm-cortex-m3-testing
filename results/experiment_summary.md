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

Host-side transcript validator:
Valid transcript test: PASS
Malformed transcript rejection tests: 6/6 PASS

Combined pytest suite: 12 passed in 0.26 seconds
Note: Combined suite time includes host-side validator tests.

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

## 3. Seeded Defect Detection

The current firmware source contains five seeded defect configurations:

| Defect | Intended detection test |
|---|---|
| BUG 1: Memory initialization defect | Memory |
| BUG 2: Incorrect state transition | State machine |
| BUG 3: SysTick interrupt disabled | SysTick |
| BUG 4: Excessively long SysTick reload | SysTick |
| BUG 5: HardFault trigger omitted | HardFault |

The five historical defect captures were produced using the v1.0.0
experimental setup. They were not rerun using the current v1.0.1
test harness. Consequently, this summary does not claim a
v1.0.1 defect-detection rate.

Two additional injection attempts were unsuccessful:
- UART control-register disable attempt.
- BUG 7: SysTick counter initialized to one.

The UART-disable behaviour requires a controlled rerun before
a conclusion about QEMU's UART model can be made.
