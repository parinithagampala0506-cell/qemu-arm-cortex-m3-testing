# Seeded Defect Detection Results

Platform: QEMU lm3s6965evb
Processor: ARM Cortex-M3

## Current firmware defect configurations

The current firmware source contains BUG=1 through BUG=5.

| Configuration | Seeded defect | Intended test |
|---|---|---|
| BUG=1 | Memory initialization defect | Memory |
| BUG=2 | Incorrect state transition | State machine |
| BUG=3 | SysTick interrupt disabled | SysTick |
| BUG=4 | Excessively long SysTick reload | SysTick |
| BUG=5 | HardFault trigger omitted | HardFault |

## Experimental provenance

The five historical defect captures were produced using the v1.0.0
experimental setup. They were not rerun using the current v1.0.1
test harness. The current repository therefore does not report a
v1.0.1 defect-detection rate based on those historical captures.

The current test harness validates the complete expected transcript
during fixture setup. A defect transcript can therefore cause
fixture setup to fail rather than produce the historical
one-failed/four-passed test outcome.

## Additional unsuccessful injection attempts

1. An attempt to disable UART using the UART control register did
   not produce an observable failure in the earlier QEMU experiment.
   This behaviour requires a controlled rerun before its cause can
   be established.
2. BUG=7 initialized the SysTick counter to one but did not cause
   the earlier SysTick test to fail.

These unsuccessful attempts are not counted as detected defects.
No detection-rate claim is made for the current v1.0.1 harness.
