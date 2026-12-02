# Mutation Testing Campaign

Date: 2026-12-02

## Objective

Evaluate whether the QEMU-based ARM Cortex-M3 firmware test suite detects
controlled changes to firmware behavior, configuration, and test reporting.

## Environment

- Emulator: QEMU 10.2.1
- Machine: lm3s6965evb
- Architecture: ARM Cortex-M3
- Compiler: arm-none-eabi-gcc 14.2.1
- Optimization: -O0, except where stated
- Test framework: pytest 9.0.2
- Baseline: 12 passed

## Mutation results

| ID | Mutation | Observed result | Classification |
|---|---|---|---|
| M1 | Removed volatile from memory array | 12 passed | Survived |
| M2 | Replaced SysTick vector with Default_Handler | Safety timeout; no DONE | Detected |
| M3 | Inserted infinite loop before DONE output | Safety timeout; no DONE | Detected; multi-site edit |
| M4 | Changed UART IBRD from 6 to 7 | UART test failed | Detected |
| M5 | Changed UART FBRD from 33 to 34 | UART test failed | Detected |
| M6 | Changed UART LCRH from 0x60 to 0x40 | UART test failed | Detected |
| M7 | Changed state transition from 1 to 3 | State-machine test failed | Detected |
| M8 | Changed state-machine expected state from 2 to 3 | State-machine test failed | Detected |
| M9 | Reduced memory initialization loop from 4 entries to 3 | Memory test failed | Detected |
| M10 | Changed expected memory value from i+1 to i+2 | Memory test failed | Detected |
| M11 | Changed SysTick threshold from ticks >= 2 to ticks >= 3 | SysTick test failed | Detected |
| M12 | Removed volatile from SysTick ticks and tested with -O2 | 12 passed | Survived; combined source/build change |
| M13 | Replaced undefined instruction with NOP | HardFault test failed | Detected |
| M14 | Replaced HardFault vector with Default_Handler | Safety timeout; no DONE | Detected |
| M15 | Replaced reset vector with Default_Handler | Safety timeout; no BOOT or DONE | Detected |
| M16 | Changed memory initialization from i+1 to i+10 | Memory test failed | Detected |
| M17 | Changed initial state from 0 to 1; next statement overwrote it | 12 passed | Equivalent mutation |
| M18 | Changed SysTick reload from 12000-1 to 10000-1 | 12 passed | Survived |
| M19 | Weakened UART validation mask to ignore UART enable bit | 12 passed | Survived; test-oracle mutation |
| M20 | Changed HardFault PASS transcript to FAIL | HardFault test failed | Detected; reporting mutation |

## Summary

- Experiments executed: 20
- Detected experiments: 15
- Survived experiments: 5
- Raw experimental detection proportion: 15/20 = 75.00%
- Firmware-related mutations (excluding M19 and M20): 18
- Detected firmware-related mutations: 14
- Non-equivalent firmware-related mutations: 17
- Detection among non-equivalent firmware-related mutations: 14/17 = 82.35%

M17 is equivalent because the changed initial value is overwritten before
it can affect the state-machine behavior.

## Interpretation and limitations

The 75.00% value is the raw observed detection proportion across all
20 experiments, including test-oracle and reporting changes. It is not
a conventional firmware-only mutation score.

Excluding M19 (test-oracle change) and M20 (reporting-text change),
14 of 18 firmware-related mutations were detected. M17 is equivalent
because its changed value is overwritten. Excluding M17 gives
14/17 = 82.35% detection among non-equivalent firmware-related
mutations. M12 also combines a source change with an optimization
change and is therefore a confounded experiment.

Neither proportion is a general measure of QEMU reliability or a claim
about all embedded firmware defects.

The campaign includes different mutation categories. M3 changed more
than one DONE-output location. M12 combined a source change with an
optimization-level change. M19 changed the UART test oracle, and M20
changed a test transcript marker. These cases are reported transparently
and should not be interpreted as 20 independent, single-site firmware
logic mutations.

A safety timeout was counted as detection when the mutated firmware
failed to reach DONE within the configured timeout. Five pytest setup
errors caused by one mutant timeout represent one detected mutant,
not five separate detections.

The surviving mutations indicate areas where the current tests did not
distinguish the mutated version from the baseline. In particular, the
SysTick reload-period mutation survived, and the UART validation
mutation showed that the enable bit was not required by the weakened
oracle.

All results are from QEMU emulation. They do not establish equivalence
with physical hardware behavior.
