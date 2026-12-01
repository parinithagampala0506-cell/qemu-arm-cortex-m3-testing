# Seeded Defect Detection Results

Platform: QEMU lm3s6965evb
Processor: ARM Cortex-M3
Build configurations: BUG=1 through BUG=6

| Configuration | Seeded defect | Expected failing test | Actual result |
|---|---|---|---|
| BUG=1 | Memory initialization defect | Memory | Detected |
| BUG=2 | Incorrect state transition | State machine | Detected |
| BUG=3 | SysTick interrupt disabled | SysTick | Detected |
| BUG=4 | Excessively long SysTick reload | SysTick | Detected |
| BUG=5 | HardFault trigger omitted | HardFault | Detected |
| BUG=6 | Incorrect UART integer baud-rate divisor | UART | Detected |

Each successful defect experiment produced one failing target test
and four passing tests.

Total seeded defects evaluated: 6
Detected seeded defects: 6
Detection rate: 6/6 = 100%

Additional unsuccessful injection attempts:

1. An attempt to disable UART using the UART control register
   did not produce an observable failure in QEMU.
2. BUG=7 initialized the SysTick counter to one but did not
   cause the SysTick test to fail.

Both unsuccessful attempts were excluded from the
successful defect-detection count.

This result is limited to the six successfully detected
seeded defects evaluated in this experiment.
