# Quantitative Experimental Analysis

## 1. Repeatability Analysis

The firmware was executed independently 20 times using
QEMU on the lm3s6965evb ARM Cortex-M3 emulation platform.

| Metric | Measured value |
|---|---:|
| Number of runs | 20 |
| Minimum execution time | 0.042208 s |
| Maximum execution time | 0.096528 s |
| Mean execution time | 0.054167 s |
| Median execution time | 0.051684 s |
| Sample standard deviation | 0.011419 s |
| Coefficient of variation | 21.08% |
| 95% confidence interval | 0.048822–0.059511 s |
| Unique UART output hashes | 1 |
| Identical UART output | Yes |

All 20 runs reached the DONE marker and produced
identical normalized UART output.

The execution-time measurements represent host-side QEMU
launch-to-completion time. They do not represent
cycle-accurate Cortex-M3 execution time or physical
hardware performance.

## 2. Seeded Defect Detection Analysis

The current firmware source contains five seeded defect configurations:

| Defect | Test category |
|---|---|
| Memory initialization defect | Memory |
| Incorrect state transition | State machine |
| SysTick interrupt disabled | SysTick |
| Excessively long SysTick reload | SysTick |
| HardFault trigger omitted | HardFault |

The five historical defect captures were produced using the v1.0.0
experimental setup. They were not rerun using the current v1.0.1
test harness. Therefore, no v1.0.1 detection rate is calculated
from those historical captures.

Two additional injection attempts were unsuccessful: the
UART-control-register disable attempt and BUG 7, which initialized
the SysTick counter to one. The UART-disable behaviour requires
a controlled rerun before its cause can be established.

## 3. Interpretation

The repeatability experiment demonstrates consistent
UART output across 20 repeated QEMU executions.
The variation in execution time indicates that
host-side execution duration is not constant.

The current firmware contains five seeded defect configurations.
Historical captures for these defects belong to the v1.0.0
experimental setup and were not rerun using the current v1.0.1
test harness. They are therefore not presented as a detection-rate
result for v1.0.1.

The host-side transcript validator checks marker
presence, ordering, uniqueness, and completion. It does
not independently verify the internal correctness of
every peripheral operation.

## 4. Experimental Limitations

1. The experiments use QEMU emulation rather than
   physical ARM Cortex-M hardware.
2. The measured execution times depend on the host
   environment and are not hardware timing guarantees.
3. No v1.0.1 seeded-defect detection rate is reported because
   the historical captures were not rerun using the current
   test harness.
4. The tested defect set is limited and does not
   represent every possible embedded software fault.
5. UART validation checks configuration register values;
   it does not independently measure physical UART
   baud-rate accuracy.
