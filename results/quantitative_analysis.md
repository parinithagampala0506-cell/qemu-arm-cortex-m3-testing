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

| Defect | Test category | Outcome |
|---|---|---|
| Memory initialization defect | Memory | Detected |
| Incorrect state transition | State machine | Detected |
| SysTick interrupt disabled | SysTick | Detected |
| Excessively long SysTick reload | SysTick | Detected |
| HardFault trigger omitted | HardFault | Detected |
| Incorrect UART integer divisor | UART | Detected |

Successfully detected seeded defects: 6
Total successful seeded defect experiments: 6
Observed detection rate: 100%

The observed detection rate applies only to the six
successfully detected seeded defects. It is not a measure
of detection performance for all possible embedded
software defects.

Two additional injection attempts were unsuccessful:
the UART-control-register disable attempt and BUG 7,
which initialized the SysTick counter to one. Neither
was included in the successful detection count.

## 3. Interpretation

The repeatability experiment demonstrates consistent
UART output across 20 repeated QEMU executions.
The variation in execution time indicates that
host-side execution duration is not constant.

The seeded defect experiments demonstrate that the
implemented functional checks detected six specific
faults affecting memory initialization, state transitions,
SysTick configuration, HardFault triggering, and UART
configuration.

The host-side transcript validator checks marker
presence, ordering, uniqueness, and completion. It does
not independently verify the internal correctness of
every peripheral operation.

## 4. Experimental Limitations

1. The experiments use QEMU emulation rather than
   physical ARM Cortex-M hardware.
2. The measured execution times depend on the host
   environment and are not hardware timing guarantees.
3. Only six successfully detected seeded defects are
   included in the detection-rate calculation.
4. The tested defect set is limited and does not
   represent every possible embedded software fault.
5. UART validation checks configuration register values;
   it does not independently measure physical UART
   baud-rate accuracy.
