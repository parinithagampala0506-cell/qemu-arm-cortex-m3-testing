# Hardware-Independent Functional Testing of ARM Cortex-M Embedded Software Using QEMU

## Project Overview

This research investigates hardware-independent functional testing of ARM Cortex-M3 embedded firmware using QEMU.

The QEMU lm3s6965evb virtual platform is used to execute bare-metal firmware without requiring a physical development board.

## Research Objectives

1. Test ARM Cortex-M3 firmware without physical hardware.
2. Evaluate repeatability of firmware execution.
3. Detect deliberately introduced software defects.

## Experimental Environment

- Host: Ubuntu on Windows WSL
- Emulator: QEMU ARM
- Virtual platform: lm3s6965evb
- Architecture: ARM Cortex-M3
- Compiler: arm-none-eabi-gcc
- Language: C
- Testing framework: Python pytest

## Functional Tests

Five functional areas were evaluated:

1. UART output
2. Memory initialization
3. State-machine transition
4. SysTick interrupt and timer configuration
5. HardFault handling

## Experimental Results

### Baseline Testing

- Total tests: 5
- Passed: 5
- Failed: 0
- Pytest duration: 3.03 seconds

### Repeatability Testing

- Total executions: 20
- Identical normalized UART output: True
- Minimum host-side time: 0.039961 seconds
- Maximum host-side time: 0.067237 seconds
- Average host-side time: 0.051390 seconds
- Standard deviation: 0.007967 seconds

### Seeded Defect Detection

Five deliberately introduced defects were tested.

| Defect | Description | Detected by |
|---|---|---|
| BUG 1 | Memory initialization defect | Memory test |
| BUG 2 | Incorrect state transition | State-machine test |
| BUG 3 | SysTick interrupt disabled | SysTick test |
| BUG 4 | Incorrect SysTick reload value | SysTick test |
| BUG 5 | HardFault instruction skipped | HardFault test |

Detection rate: 5/5 (100%) for the five evaluated defects.

## Build and Run

Install dependencies:

    sudo apt update
    sudo apt install qemu-system-arm gcc-arm-none-eabi make python3 python3-pytest

Build baseline firmware:

    make -B BUG=0

Run functional tests:

    pytest -v

Run repeatability experiment:

    python3 repeat.py

## Project Files

- main.c
- startup.c
- link.ld
- Makefile
- test_fw.py
- repeat.py
- results/

## Limitations

- No physical hardware validation was performed.
- No cycle-accurate timing evaluation was performed.
- Host-side execution times are not microcontroller execution times.
- Real electrical, power, and vendor-specific peripheral behaviour was not validated.

Results apply to the evaluated firmware and the QEMU lm3s6965evb virtual platform, and are not generalized to other Cortex-M cores, boards or peripherals.

## Conclusion

The experiments demonstrate functional firmware testing in QEMU, repeatable normalized UART output across 20 executions, and detection of all five evaluated seeded defects.

## Project Links

- **GitHub Repository:** https://github.com/parinithagampala0506-cell/qemu-arm-cortex-m3-testing
- **Zenodo Archive:** https://doi.org/10.5281/zenodo.24692422

The source code and project documentation are available on GitHub.
The archived research project is available through Zenodo.
