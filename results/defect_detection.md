# Seeded Defect Detection Results

Platform: QEMU lm3s6965evb
Processor: ARM Cortex-M3

## Defect configurations

| Configuration | Seeded defect | Intended test |
|---|---|---|
| BUG=1 | Memory initialization defect | Memory |
| BUG=2 | Incorrect state transition | State machine |
| BUG=3 | SysTick interrupt disabled | SysTick |
| BUG=4 | Excessively long SysTick reload | SysTick |
| BUG=5 | HardFault trigger omitted | HardFault |

## Historical experimental provenance

The five historical defect captures were produced using the v1.0.0
experimental setup. They were not rerun using the v1.0.1 test harness.
Those historical captures are not used as evidence for the new
working-tree experiment documented below.

## Controlled working-tree experiment — 2026-12-02

The five defect configurations were rebuilt and executed using the
updated pytest harness in the current working tree.

| Configuration | Expected failing test | Observed result |
|---|---|---|
| BUG=1 | memory | 4 passed, 1 failed |
| BUG=2 | statemachine | 4 passed, 1 failed |
| BUG=3 | systick | 4 passed, 1 failed |
| BUG=4 | systick | 4 passed, 1 failed |
| BUG=5 | hardfault | 4 passed, 1 failed |

Each configuration produced the expected FAIL marker in its UART
transcript. The corresponding functional test failed, while the
other four firmware functional tests passed. Host-side transcript
validation accepted the structurally valid transcript.

**Observed seeded-defect detection: 5/5 (100%)** for these five
specific injected defects under the tested configuration.

This is a result for this limited seeded-defect set. It is not a
general mutation score and does not establish that all possible
firmware defects can be detected.

The baseline configuration BUG=0 passed all five firmware tests
in a fresh run (5 passed in 0.10 seconds). The seven host-side
validator tests also passed in a separate run (7 passed in 0.04
seconds). These results were obtained in separate test runs, not
one combined 12-test run.

## Additional injection experiments

1. A controlled UART-disable experiment set UART_CTL to zero.
   The firmware reported TEST:uart:FAIL, while the other four
   functional tests passed. QEMU continued to display serial output
   despite the disabled UART control configuration. This shows that
   visible serial output alone does not establish correct UART
   configuration. See results/uart_disable_investigation.md.
2. BUG=7 initialized the SysTick counter to one but did not cause
   the earlier SysTick test to fail.

The UART-disable investigation is separate from the five seeded defects.
BUG=7 was unsuccessful and is excluded from the 5/5 result.

## Version and provenance note

The 2026-12-02 controlled experiment was performed in the current
working tree. It does not retroactively modify the v1.0.0 or v1.0.1
tags, releases, or Zenodo records.
