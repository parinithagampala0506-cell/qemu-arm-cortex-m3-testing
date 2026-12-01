# Hardware-Independent Functional Testing of ARM Embedded Software Using QEMU

**Author:** G. Parinitha

## 1. Project Overview

This research investigates hardware-independent functional testing of ARM Cortex-M3 embedded software using QEMU.

The QEMU `lm3s6965evb` virtual platform is used to execute bare-metal firmware without requiring a physical development board. The project evaluates firmware functionality, repeatability of execution, and detection of deliberately introduced software defects.

## 2. Research Objectives

1. Evaluate functional testing of ARM Cortex-M3 firmware without physical hardware.
2. Examine the repeatability of firmware execution across independent runs.
3. Evaluate the detection of deliberately introduced firmware defects.
4. Implement host-side validation of firmware UART test transcripts.

## 3. Experimental Environment

| Component | Configuration |
|---|---|
| Host environment | Ubuntu on Windows WSL |
| Emulator | QEMU 10.2.1 |
| Virtual platform | lm3s6965evb |
| Processor architecture | ARM Cortex-M3 |
| Compiler | ARM GCC 14.2.1 |
| Programming language | C |
| Test framework | pytest 9.0.2 |
| Host scripting | Python 3.14.4 |

## 4. System Architecture

The project uses a bare-metal ARM firmware application compiled with the ARM cross-compiler. The generated firmware ELF file is executed by QEMU using the `lm3s6965evb` virtual platform.

The firmware reports functional test outcomes through UART markers. A Python-based host test framework captures the UART output and checks the expected markers, their order, uniqueness, and completion status.

The testing workflow is:

1. Compile the firmware using ARM GCC.
2. Generate the firmware ELF file.
3. Execute the firmware in QEMU.
4. Capture UART output on the host.
5. Validate the test transcript.
6. Record test and repeatability results.

## 5. Firmware Functional Tests

Five functional areas are evaluated:

| Test | Purpose |
|---|---|
| UART | Checks UART configuration register values |
| Memory | Checks memory initialization and stored values |
| State machine | Checks expected state transitions |
| SysTick | Checks timer interrupt behaviour |
| HardFault | Checks the firmware HardFault handling path |

The firmware reports results using markers such as:

- `BOOT`
- `TEST:uart:PASS`
- `TEST:memory:PASS`
- `TEST:statemachine:PASS`
- `TEST:systick:PASS`
- `TEST:hardfault:PASS`
- `DONE`

## 6. Host-Side Transcript Validation

The Python test framework validates the UART transcript produced by QEMU.

The validator checks:

- Presence of exactly one BOOT marker.
- Presence of exactly one DONE marker.
- Presence of all expected test markers.
- Correct marker order.
- Absence of duplicate test markers.
- Rejection of FAIL markers and incomplete transcripts.

The validator also has unit tests using valid and deliberately malformed transcripts.

**Important:** Host-side validation verifies the reported transcript. It does not independently prove the internal correctness of every peripheral operation.

## 7. Experimental Results

### 7.1 Baseline Functional Testing

The baseline firmware was built using `BUG=0` and executed in QEMU.

| Measurement | Result |
|---|---:|
| Firmware functional tests | 5 |
| Passed | 5 |
| Failed | 0 |
| QEMU launch-to-DONE time | 0.054993 seconds |
| Host-side validator tests | 7 passed |
| Combined pytest suite | 12 passed |

The combined pytest result includes firmware tests and host-side transcript-validator tests. The recorded combined test-suite duration was 0.15 seconds.

### 7.2 Repeatability Experiment

Twenty independent QEMU executions were performed.

| Metric | Measured value |
|---|---:|
| Total executions | 20 |
| Runs reaching DONE | 20 |
| Identical normalized UART output | Yes |
| Unique UART output hashes | 1 |
| Minimum host-side execution time | 0.040777647 s |
| Maximum host-side execution time | 0.070942195 s |
| Mean host-side execution time | 0.051721287 s |
| Median host-side execution time | 0.051700107 s |
| Sample standard deviation | 0.009367819 s |
| Coefficient of variation | 18.11% |
| 95% confidence interval for mean | 0.047337063–0.056105510 s |

All 20 runs produced identical normalized UART output and reached the DONE marker.

These measurements represent host-side QEMU launch-to-completion time. They are not Cortex-M3 cycle-accurate timing measurements or physical hardware performance measurements.

### 7.3 Seeded Defect Detection

Six successfully detected seeded defects were evaluated.

| Configuration | Injected defect | Detecting test | Outcome |
|---|---|---|---|
| BUG=1 | Memory initialization defect | Memory | Detected |
| BUG=2 | Incorrect state transition | State machine | Detected |
| BUG=3 | SysTick interrupt disabled | SysTick | Detected |
| BUG=4 | Excessively long SysTick reload | SysTick | Detected |
| BUG=5 | HardFault trigger omitted | HardFault | Detected |
| BUG=6 | Incorrect UART integer divisor | UART | Detected |

- Successfully detected seeded defects: 6
- Total successful seeded defect experiments: 6
- Observed detection rate: 6/6 (100%)

Each successful defect experiment produced one failing target test while the other four functional tests passed.

Two additional injection attempts were unsuccessful and excluded from the detection calculation:
- An attempt to disable UART through the UART control register.
- BUG=7, which initialized the SysTick counter to one but did not cause the test to fail.

The observed detection rate applies only to the six successfully detected seeded defects. It does not represent detection performance for all possible embedded software defects.

## 8. Build and Run Instructions

### Install dependencies

```bash
sudo apt update
sudo apt install qemu-system-arm gcc-arm-none-eabi make python3 python3-pytest
```

### Navigate to the project

```bash
cd ~/qemu-cm3
```

### Build baseline firmware

```bash
make clean
make BUG=0
```

### Run firmware and validator tests

```bash
pytest -v -s test_fw.py test_validator.py
```

### Run the repeatability experiment

```bash
python3 repeat.py
```

### Run a seeded defect configuration

For example, to build BUG=1:

```bash
make clean
make BUG=1
```

Restore the baseline before normal testing:

```bash
make clean
make BUG=0
```

Always clean before changing the BUG configuration so that the firmware is rebuilt with the intended compile-time setting.

## 9. Project Structure

| File or directory | Description |
|---|---|
| `main.c` | Bare-metal firmware and functional checks |
| `startup.c` | Startup and exception handling |
| `link.ld` | Firmware linker script |
| `Makefile` | Firmware build configuration |
| `test_fw.py` | QEMU execution and firmware transcript tests |
| `test_validator.py` | Host-side transcript validator unit tests |
| `repeat.py` | Repeatability experiment script |
| `results/defect_detection.md` | Seeded defect experiment results |
| `results/experiment_summary.md` | Experimental summary |
| `results/quantitative_analysis.md` | Quantitative analysis |
| `results/repeatability_runs_v2.csv` | Individual repeatability run records |
| `docs/qemu-results.pdf` | Project results document |

## 10. Experimental Limitations

1. The experiments use QEMU emulation rather than physical ARM Cortex-M hardware.
2. No cycle-accurate timing evaluation was performed.
3. Host-side execution times depend on the host environment and do not represent microcontroller execution times.
4. UART validation checks configuration register values; it does not independently measure physical UART baud-rate accuracy.
5. Real electrical, power, and vendor-specific peripheral behaviour was not validated.
6. The seeded defect set is limited and does not represent every possible embedded software fault.
7. Host-side transcript validation checks reported markers, their ordering, uniqueness, and completion; it does not independently verify all internal firmware operations.

Results apply to the evaluated firmware and the QEMU `lm3s6965evb` virtual platform. They should not be generalized automatically to other Cortex-M cores, boards, or peripherals.

## 11. Conclusion

The experiments demonstrate a QEMU-based approach for functional testing of bare-metal ARM Cortex-M3 firmware without physical development hardware.

The baseline firmware passed all five implemented functional checks. Twenty independent executions produced identical normalized UART output. The implemented tests detected six successfully evaluated seeded defects.

The results provide experimental evidence for the usefulness of QEMU in this specific hardware-independent firmware testing workflow, subject to the stated limitations.

## 12. Project Links

- **GitHub Repository:** https://github.com/parinithagampala0506-cell/qemu-arm-cortex-m3-testing
- **Zenodo Archive:** https://doi.org/10.5281/zenodo.24692422

The source code, experiment records, and documentation are available in the GitHub repository. The archived research project is available through Zenodo.
