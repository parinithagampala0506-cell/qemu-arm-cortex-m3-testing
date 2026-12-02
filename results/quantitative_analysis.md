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

A new controlled experiment was performed on 2026-12-02 using
the current working-tree firmware and updated pytest harness.

| Configuration | Defect | Expected failing test | Observed result |
|---|---|---|---|
| BUG=1 | Memory initialization defect | memory | 4 passed, 1 failed |
| BUG=2 | Incorrect state transition | statemachine | 4 passed, 1 failed |
| BUG=3 | SysTick interrupt disabled | systick | 4 passed, 1 failed |
| BUG=4 | Excessively long SysTick reload | systick | 4 passed, 1 failed |
| BUG=5 | HardFault trigger omitted | hardfault | 4 passed, 1 failed |

Five seeded defects were tested, and all five produced their
expected FAIL marker and corresponding failing functional test.

Observed seeded-defect detection rate: 5/5 (100%).

This percentage applies only to the five specific seeded defects
tested in this experiment. It is not a general mutation score and
does not demonstrate detection of every possible firmware defect.

The baseline BUG=0 configuration passed all five firmware tests
in a fresh run (5 passed in 0.10 seconds). Seven host-side validator
tests passed in a separate run (7 passed in 0.04 seconds). These
were separate test runs, not one combined 12-test run.

## 3. Historical Results and Version Provenance

The five historical defect captures were produced using the
v1.0.0 experimental setup and were not rerun using the v1.0.1
test harness. The 2026-12-02 experiment is a new working-tree
experiment. It does not retroactively alter the v1.0.0 or v1.0.1
tags, releases, or Zenodo records.

The UART-disable investigation set UART_CTL to zero and produced
TEST:uart:FAIL, although QEMU continued to display serial output.
This experiment is separate from the five seeded defects. BUG=7,
which initialized the SysTick counter to one, was unsuccessful and
is excluded from the 5/5 result. See
results/uart_disable_investigation.md.

## 4. Interpretation and Limitations

The repeatability experiment demonstrates consistent UART output
across 20 repeated QEMU executions. Host-side execution duration
varied across those runs.

The seeded-defect experiment demonstrates detection of the five
specific injected defects under the tested firmware, QEMU platform,
compiler settings, and test suite. It should not be generalized
beyond those conditions.

The host-side transcript validator checks marker presence,
ordering, uniqueness, and completion. It does not independently
verify the internal correctness of every peripheral operation.

1. The experiments use QEMU emulation rather than physical ARM
   Cortex-M hardware.
2. The measured execution times depend on the host environment and
   are not hardware timing guarantees.
3. The tested defect set is limited and does not represent every
   possible embedded software fault.
4. UART validation checks configuration register values; it does
   not independently measure physical UART baud-rate accuracy.
