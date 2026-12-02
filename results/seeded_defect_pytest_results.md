# Seeded Defect Detection — Pytest Experiment Results

**Experiment date:** 2026-12-02  
**Target:** ARM Cortex-M3  
**Emulator:** QEMU lm3s6965evb  
**Compiler optimization:** -O0  
**Test framework:** pytest 9.0.2  
**Defect configurations:** BUG1–BUG5

## 1. Experimental results

| Build | Injected defect | Expected failing test | Observed result | QEMU time (seconds) |
|---|---|---|---|---:|
| BUG=0 | No injected defect | None | 5 passed | 0.065094 |
| BUG=1 | Memory initialization loop | memory | 4 passed, 1 failed | 0.090909 |
| BUG=2 | State-machine transition | statemachine | 4 passed, 1 failed | 0.051899 |
| BUG=3 | SysTick interrupt configuration | systick | 4 passed, 1 failed | 0.108273 |
| BUG=4 | SysTick reload value | systick | 4 passed, 1 failed | 0.105856 |
| BUG=5 | HardFault test path | hardfault | 4 passed, 1 failed | 0.055730 |

QEMU times are individual observed execution times, not a controlled performance comparison.

## 2. Detection summary

- Baseline firmware: all five functional tests passed.
- Seeded defects tested: 5.
- Seeded defects detected: 5.
- Seeded-defect detection rate: 100% (5/5).
- Each defect produced the expected FAIL marker in the UART transcript.
- Unaffected functional tests passed in each defect configuration.
- Independent host-side transcript validation passed for all six configurations.

## 3. Important interpretation

The five seeded defects were detected by their corresponding functional checks in the tested QEMU configuration.

This result applies only to these five injected defects and the tested firmware, emulator, compiler settings, and test suite. It is not a general mutation score or proof that all possible defects can be detected.

The baseline run also included seven host-side transcript-validator tests, producing 12 passed tests in total.

The defect runs executed the five firmware tests individually. Their expected one-test failures indicate successful defect detection, not test infrastructure failure.

## 4. Reproducibility

For the baseline configuration, run:

    make clean
    make BUG=0
    pytest -v -s test_fw.py test_validator.py

For each seeded defect, replace BUG=0 with BUG=1 through BUG=5 and run:

    make clean
    make BUG=N
    pytest -v -s test_fw.py
