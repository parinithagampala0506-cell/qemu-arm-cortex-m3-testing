# Hardware-Independent Functional Testing of ARM Cortex-M3 Embedded Software Using QEMU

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
- Rejection of malformed, incomplete, duplicated, or out-of-order transcripts.
- Acceptance of structurally valid transcripts containing either PASS or FAIL markers.

The validator also has unit tests using valid and deliberately malformed transcripts.

**Important:** Host-side validation verifies the reported transcript. It does not independently prove the internal correctness of every peripheral operation.

## 7. Experimental Results

### 7.1 Baseline Functional Testing

The baseline firmware was rebuilt using `BUG=0` and executed in QEMU on 2026-12-02.

| Measurement | Result |
|---|---:|
| Firmware functional tests | 5 |
| Passed | 5 |
| Failed | 0 |
| QEMU launch-to-DONE time | 0.065094 seconds |
| Host-side validator tests | 7 passed |
| Combined pytest suite | 12 passed in 0.12 seconds |

The earlier combined pytest run included five firmware tests and seven host-side transcript-validator tests. In a later fresh verification on 2026-12-02, the five firmware tests passed separately (0.10 seconds), and the seven validator tests passed separately (0.04 seconds).

### 7.2 Repeatability Experiment

Twenty independent QEMU executions were performed.

| Metric | Measured value |
|---|---:|
| Total executions | 20 |
| Runs reaching DONE | 20 |
| Identical normalized UART output | Yes |
| Unique UART output hashes | 1 |
| Minimum host-side execution time | 0.042208 s |
| Maximum host-side execution time | 0.096528 s |
| Mean host-side execution time | 0.054167 s |
| Median host-side execution time | 0.051684 s |
| Sample standard deviation | 0.011419 s |
| Coefficient of variation | 21.08% |
| 95% confidence interval for mean | 0.048822–0.059511 s |

All 20 runs produced identical normalized UART output and reached the DONE marker.

These measurements represent host-side QEMU launch-to-completion time. They are not Cortex-M3 cycle-accurate timing measurements or physical hardware performance measurements.

### 7.3 Seeded Defect Detection

The current firmware source contains five seeded defect configurations.

| Configuration | Injected defect | Intended test |
|---|---|---|
| BUG=1 | Memory initialization defect | Memory |
| BUG=2 | Incorrect state transition | State machine |
| BUG=3 | SysTick interrupt disabled | SysTick |
| BUG=4 | Excessively long SysTick reload | SysTick |
| BUG=5 | HardFault trigger omitted | HardFault |

Historical terminal captures for these five defects were produced
using the v1.0.0 experimental setup. They remain historical evidence
and are not attributed to the v1.0.1 tag.

A new controlled experiment was run on 2026-12-02 using the current
working-tree firmware and updated pytest harness. All five seeded
defects produced their expected FAIL markers, and the corresponding
firmware tests failed while unaffected firmware tests passed.
The observed result was 5 detected defects out of 5 tested
configurations (100% for this specific seeded-defect set).
See `results/seeded_defect_pytest_results.md` for the individual
results and experimental qualifications.

Two additional injection experiments were conducted:
- UART-disable experiment: setting UART_CTL to zero caused the
  firmware register check to report TEST:uart:FAIL, although QEMU
  continued to display serial output.
- BUG=7 initialized the SysTick counter to one but did not cause
  the SysTick test to fail.

The UART-disable investigation is separate from the five seeded
defects. BUG=7 was unsuccessful and is excluded from the 5/5 result.
See results/uart_disable_investigation.md.

The new controlled experiment belongs to the current working-tree
research state; it does not retroactively change the historical
v1.0.0 or v1.0.1 releases.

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
| `results/seeded_defect_pytest_results.md` | 2026-12-02 seeded-defect pytest results |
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

The baseline firmware passed all five implemented functional checks. Twenty independent executions produced identical normalized UART output. The 2026-12-02 working-tree experiment detected all five tested seeded defects. Historical release captures remain separately identified and are not retroactively attributed to v1.0.1.

The results provide experimental evidence for the usefulness of QEMU in this specific hardware-independent firmware testing workflow, subject to the stated limitations.

## 12. Project Links

- **GitHub Repository:** https://github.com/parinithagampala0506-cell/qemu-arm-cortex-m3-testing
- **Zenodo Archive:** https://doi.org/10.5281/zenodo.24692755

The source code, experiment records, and documentation are available in the GitHub repository. The archived research project is available through Zenodo.
