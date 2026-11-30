# Seeded Defect Detection Results

Platform: QEMU lm3s6965evb
Processor: ARM Cortex-M3
Build configurations: BUG=1 through BUG=5

| Configuration | Seeded defect | Expected failing test | Actual result |
|---|---|---|---|
| BUG=1 | Memory initialization defect | Memory | Detected |
| BUG=2 | Incorrect state transition | State machine | Detected |
| BUG=3 | SysTick interrupt disabled | SysTick | Detected |
| BUG=4 | Excessively long SysTick reload | SysTick | Detected |
| BUG=5 | HardFault trigger omitted | HardFault | Detected |

Each experiment produced one failing target test and four passing tests.

Total seeded defects: 5
Detected seeded defects: 5
Detection rate: 5/5 = 100%

This result is limited to the five seeded defects evaluated.
